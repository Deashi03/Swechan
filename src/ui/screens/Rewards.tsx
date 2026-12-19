/**
 * 1.11 (etapp 8): chests, trophies and the chapters (docs/TRACKS_PLAN.md, skiss 6).
 *
 * - RewardScreen (#/reward): the rewards that are due, one at a time. A chest after every ten completed modules,
 *   with Urara cheering, three figures (modules, new words, days in a row), a new Urara moment for the home screen
 *   and the optional "Prata om kapitlets ord". A trophy when a course is finished. Recorded when shown.
 * - ChaptersScreen (#/chapters): the chapter the learner is in, the chapters and trophies so far.
 * - ChapterTalk (#/chapters/<n>/talk): the conversation prompt built from the chapter's words. Never counts for
 *   anything: not the module, the chapter, the day or the streak.
 */
import { PageSkeleton } from '../components/Skeleton';
import { useLiveQuery } from 'dexie-react-hooks';
import { useEffect, useMemo, useRef, useState } from 'react';
import { getContent } from '../../content/repository';
import type { Module } from '../../content/schema';
import { buildChapterPrompt } from '../../conversation/promptBuilder';
import { chatGptProvider } from '../../conversation/provider';
import { recommendedModule } from '../../modules/moduleService';
import { CHAPTER_SIZE, CHEST_MOMENTS, chapterState, chapterModules, completedInOrder, type PendingReward } from '../../rewards/chapters';
import { getPendingRewards, markChapterTalk, openReward } from '../../rewards/rewards';
import { getDb, getMeta } from '../../storage/db';
import type { PlacementResult, RewardRecord } from '../../storage/types';
import { useTrackPath } from '../app/hooks';
import { goBack, href, navigate } from '../app/router';
import { useHop } from './Courses';
import { showStigarNext } from './Explore';
import { stigRouteFor } from '../home/stigar';
import { Avatar } from '../avatar/Avatar';
import { Icon } from '../components/Icon';
import { Ja } from '../components/Ja';
import { PageHeader } from '../components/PageHeader';
import { ProgressBar } from '../components/Progress';
import { toast } from '../components/Toast';
import { fx } from '../../feedback/fx';
import { getChapterTests, SKILL_SV } from '../../rewards/chapterTest';
import { dueTests, getSubjectTests, type SubjectTests } from '../../rewards/subjectTestState';
import { chapterTitleSv, type ChapterIndex } from '../../content/chapters';

const fmt = (n: number) => n.toLocaleString('sv-SE');
const NUM_SV = ['inga', 'ett', 'två', 'tre', 'fyra', 'fem', 'sex', 'sju', 'åtta', 'nio', 'tio'];
const num = (n: number) => (n <= 10 ? NUM_SV[n]! : fmt(n));

/** The chest: a lid that opens (no motion with "Minska rörelse", see global.css). */
function Chest({ open = true }: { open?: boolean }) {
  return (
    <svg className={`chest-art ${open ? 'open' : ''}`} viewBox="0 0 120 100" width={120} height={100} aria-hidden>
      <ellipse cx="60" cy="92" rx="44" ry="6" fill="rgba(0,0,0,0.12)" />
      {open && <ellipse cx="60" cy="44" rx="34" ry="9" fill="#fff3b0" />}
      <rect x="18" y="44" width="84" height="44" rx="8" fill="#d99a2b" stroke="#8a5a12" strokeWidth="3" />
      <rect x="30" y="44" width="10" height="44" fill="#a8701c" />
      <rect x="80" y="44" width="10" height="44" fill="#a8701c" />
      <g className="chest-lid">
        <path d="M18 46 v-10 a18 18 0 0 1 18 -18 h48 a18 18 0 0 1 18 18 v10 z" fill="#e8ac3c" stroke="#8a5a12" strokeWidth="3" />
        <rect x="30" y="18" width="10" height="28" fill="#c2851f" />
        <rect x="80" y="18" width="10" height="28" fill="#c2851f" />
      </g>
      <rect x="52" y="40" width="16" height="16" rx="4" fill="#ffd54a" stroke="#8a5a12" strokeWidth="2.5" />
      <circle cx="60" cy="48" r="2.5" fill="#8a5a12" />
    </svg>
  );
}

function Trophy() {
  return (
    <svg className="trophy-art" viewBox="0 0 120 110" width={120} height={110} aria-hidden>
      <ellipse cx="60" cy="104" rx="34" ry="5" fill="rgba(0,0,0,0.12)" />
      <path d="M36 14h48v26a24 24 0 0 1-48 0z" fill="#f2c14e" stroke="#8a5a12" strokeWidth="3" />
      <path d="M36 22H22a14 14 0 0 0 16 22M84 22h14a14 14 0 0 1-16 22" fill="none" stroke="#8a5a12" strokeWidth="3" />
      <rect x="54" y="62" width="12" height="18" fill="#e0a92e" stroke="#8a5a12" strokeWidth="3" />
      <rect x="38" y="80" width="44" height="18" rx="4" fill="#2a5bd7" stroke="#1d43a8" strokeWidth="3" />
      <path d="M60 26l3.5 7 7.5 1-5.5 5 1.5 7.5L60 43l-7 3.5 1.5-7.5-5.5-5 7.5-1z" fill="#fff6d5" />
    </svg>
  );
}

function Figures({ items }: { items: { n: number; label: string }[] }) {
  return (
    <div className="reward-figures">
      {items.map((x) => <div key={x.label} className="reward-figure"><strong>{fmt(x.n)}</strong><span>{x.label}</span></div>)}
    </div>
  );
}

function TalkLink({ rec }: { rec: RewardRecord }) {
  return (
    <a className="talk-link small" href={href({ name: 'chapterTalk', chapter: rec.number })}>
      <Icon name="chat" size={18} /> Prata om kapitlets ord <span className="faint">{rec.talkDoneAt ? 'gjort' : 'frivilligt'}</span>
    </a>
  );
}

export function RewardScreen() {
  const path = useTrackPath();
  const [queue, setQueue] = useState<PendingReward[] | null>(null);
  const [index, setIndex] = useState(0);
  const [rec, setRec] = useState<RewardRecord | null>(null);
  const next = useLiveQuery(() => recommendedModule(), []);
  const hop = useHop();
  useEffect(() => { if (path && !queue) getPendingRewards(path).then(setQueue, () => setQueue([])); }, [path, queue]);
  const current = queue?.[index];
  const opening = useRef<string | null>(null);
  useEffect(() => {
    if (!current || opening.current === current.id) return;
    opening.current = current.id;
    // 1.18 (L4, L5): the chest creaks open, the trophy has its fanfare.
    setTimeout(() => (current.kind === 'chapter' ? fx.chest() : fx.trophy()), 250);
    openReward(current).then(setRec, () => setRec(null));
  }, [current]);
  // The record can change (the conversation was done): read it live.
  const live = useLiveQuery(() => (rec ? getDb().rewards.get(rec.id) : undefined), [rec?.id]);
  const shown = live ?? rec;

  if (!queue) return <PageSkeleton />;
  if (!current) {
    return (
      <div className="celebrate stack">
        <p className="muted">Inga kistor väntar just nu.</p>
        <button className="btn block" onClick={() => navigate({ name: 'home' }, { replace: true })}>Till startsidan</button>
      </div>
    );
  }
  const more = index < queue.length - 1;
  // 1.18 (del 1, B1): after the last chest, on to the stig of the module just finished (Urara's hop), if any.
  const leave = () => { if (path && hop) { showStigarNext(); navigate(stigRouteFor(path, hop.from), { replace: true }); } else navigate({ name: 'home' }, { replace: true }); };
  const goOn = () => { if (more) { setRec(null); setIndex(index + 1); } else leave(); };

  if (current.kind === 'chapter') {
    const moment = CHEST_MOMENTS.find((m) => m.name === shown?.moment);
    const tracks = path ? new Set(current.moduleIds.map((id) => path.placeOf(id)?.trackId).filter(Boolean)).size : 0;
    return (
      <div className="celebrate stack reward-screen">
        <Avatar name="urara-jubel" size={150} label="Urara jublar" />
        <Chest />
        <h1>Kista {current.number}!</h1>
        <p className="muted" style={{ margin: 0 }}>
          Tio moduler{tracks > 1 ? ` från ${num(tracks)} spår` : ''} på {num(current.days)} {current.days === 1 ? 'dag' : 'dagar'}.
        </p>
        {shown && <Figures items={[{ n: CHAPTER_SIZE, label: 'moduler' }, { n: shown.words, label: 'nya ord' }, { n: shown.streak, label: shown.streak === 1 ? 'dag i rad' : 'dagar i rad' }]} />}
        {shown && (
          <div className="card tint-accent chest-content">
            <div className="xsmall" style={{ fontWeight: 800 }}>I kistan</div>
            {moment ? <><div>En ny stund med Urara på startsidan</div><div className="small muted">{moment.sv}</div></> : <div>Urara firar med dig. Alla hennes stunder är redan upplåsta.</div>}
          </div>
        )}
        {shown && <TalkLink rec={shown} />}
        {shown && <a className="talk-link small" href={href({ name: 'chapterTest', chapter: current.number })}><Icon name="check" size={18} /> Övningsprov: 15 frågor <span className="faint">frivilligt</span></a>}
        <button className="btn block today-go" onClick={goOn}>
          <span className="today-go-main">{more ? 'Vidare' : 'Vidare'}</span>
          {!more && next && <span className="today-go-sub">Nästa: {next.titleSv}</span>}
        </button>
      </div>
    );
  }
  const c = current.course;
  const sys = path?.systems.find((s) => s.id === c.systemId);
  const after = path?.siblingCourses(c).find((x) => x.number === c.number + 1);
  const count = path ? path.modulesOfCourse(c).length : c.to - c.from;
  return (
    <div className="celebrate stack reward-screen">
      <Avatar name="urara-jubel" size={150} label="Urara jublar" />
      <Trophy />
      <h1>{c.titleSv} är klar!</h1>
      <Ja as="p" className="small muted" text={`${c.titleJa}{修了|しゅうりょう}！`} />
      <p className="muted" style={{ margin: 0 }}>Du har gjort alla {fmt(count)} moduler i {c.titleSv} i {sys?.titleSv ?? 'systemet'}. Pokalen står under Prov, kistor och pokaler.</p>
      {shown && <Figures items={[{ n: count, label: 'moduler' }, { n: shown.words, label: 'nya ord' }, { n: shown.streak, label: shown.streak === 1 ? 'dag i rad' : 'dagar i rad' }]} />}
      <button className="btn block today-go" onClick={goOn}>
        <span className="today-go-main">{more ? 'Vidare' : after ? `Vidare till ${after.titleSv}` : 'Till startsidan'}</span>
      </button>
    </div>
  );
}

export function ChaptersScreen() {
  const path = useTrackPath();
  const data = useLiveQuery(async () => ({
    done: completedInOrder(await getDb().moduleProgress.toArray()),
    rewards: await getDb().rewards.toArray(),
    tests: await getChapterTests(),
    subject: await getSubjectTests(),
  }), []);
  const [page, setPage] = useState(0);
  if (!data) return <PageSkeleton />;
  const st = chapterState(data.done.length);
  const chapters = data.rewards.filter((r) => r.kind === 'chapter').sort((a, b) => b.number - a.number);
  const trophies = data.rewards.filter((r) => r.kind === 'course').sort((a, b) => a.openedAt - b.openedAt);
  const inChapter = chapterModules(data.done, st.chapter).map((d) => getContent().getModule(d.moduleId)).filter((m) => !!m);
  const PAGE = 6;
  const pages = Math.max(1, Math.ceil(chapters.length / PAGE));
  const courseTitle = (r: RewardRecord) => (path?.systems.find((s) => s.id === r.systemId)?.courses.find((c) => c.id === r.courseId)?.titleSv) ?? r.courseId;
  return (
    <div className="stack">
      <PageHeader title="Startsidan" onBack={() => goBack({ name: 'home' })} />
      <h1>Prov, kistor och pokaler</h1>
      <section className="card stack-sm" aria-label={`Kista ${st.chapter}`}>
        <div className="row between"><strong>Nästa kista</strong><span className="small muted">{st.done} av {CHAPTER_SIZE} moduler</span></div>
        <ProgressBar value={st.done} max={CHAPTER_SIZE} label={`Kista ${st.chapter}`} />
        <span className="xsmall muted">{st.done === 0 ? 'Räkningen börjar med nästa modul.' : inChapter.map((m) => m!.titleSv).join(' · ')}</span>
        <span className="xsmall muted">Efter tio moduler öppnas en kista.</span>
      </section>
      {path?.chapters && <SubjectTestList index={path.chapters} done={new Set(data.done.map((d) => d.moduleId))} tests={data.subject} />}
      <section className="stack-sm" aria-label="Pokaler">
        <div className="section-title" style={{ marginTop: 0 }}>Pokaler</div>
        {trophies.length ? (
          <ul className="list card" style={{ padding: '0 16px' }}>
            {trophies.map((r) => (
              <li key={r.id} className="list-item">
                <span className="icon-circle trophy-circle" aria-hidden><Icon name="trophy" size={18} /></span>
                <span className="grow"><strong>{courseTitle(r)}</strong><br /><span className="xsmall muted">{fmt(r.words)} nya ord · {new Date(r.openedAt).toLocaleDateString('sv-SE')}</span></span>
              </li>
            ))}
          </ul>
        ) : <p className="small muted" style={{ margin: 0 }}>En pokal för varje kurs du gör klart, till exempel Vardag 1 eller Grundkurs.</p>}
      </section>
      <section className="stack-sm" aria-label="Kistor">
        <div className="section-title" style={{ marginTop: 0 }}>Kistor</div>
        {chapters.length ? (
          <>
            <ul className="list card" style={{ padding: '0 16px' }}>
              {chapters.slice(page * PAGE, (page + 1) * PAGE).map((r) => (
                <li key={r.id} className="list-item chapter-row">
                  <span className="icon-circle chest-circle" aria-hidden><Icon name="chest" size={18} /></span>
                  <span className="grow">
                    <strong>Kista {r.number}</strong><br />
                    <span className="xsmall muted">{r.seeded ? 'Klart före 1.11' : `${fmt(r.words)} nya ord · ${new Date(r.openedAt).toLocaleDateString('sv-SE')}`}</span>
                    {data.tests[r.number] && <><br /><span className="xsmall muted">Prov: {(['understand', 'listen', 'spell', 'inflect'] as const).filter((k) => data.tests[r.number]!.skills[k]).map((k) => `${SKILL_SV[k]} ${data.tests[r.number]!.skills[k]!.right}/${data.tests[r.number]!.skills[k]!.total}`).join(' · ')}</span></>}
                  </span>
                  {/* 1.18 (P10): the chapter test, with the best result per skill. */}
                  <a className="xsmall chapter-test-link" href={href({ name: 'chapterTest', chapter: r.number })} aria-label={data.tests[r.number] ? `Övningsprov ${r.number}: ${data.tests[r.number]!.right} av ${data.tests[r.number]!.total} rätt. Gör om` : `Gör övningsprovet för kista ${r.number}`}>
                    {data.tests[r.number] ? `${data.tests[r.number]!.right}/${data.tests[r.number]!.total}` : 'Prov'}
                  </a>
                  <a className="xsmall" href={href({ name: 'chapterTalk', chapter: r.number })} aria-label={`Prata om orden i kista ${r.number}${r.talkDoneAt ? ', gjort' : ', frivilligt'}`}>
                    <Icon name="chat" size={16} /> {r.talkDoneAt ? 'Gjort' : 'Prata'}
                  </a>
                </li>
              ))}
            </ul>
            {pages > 1 && (
              <div className="row between small">
                <button className="btn ghost small" disabled={page === 0} onClick={() => setPage(page - 1)}>‹ Nyare</button>
                <span className="muted">Sida {page + 1} av {pages}</span>
                <button className="btn ghost small" disabled={page >= pages - 1} onClick={() => setPage(page + 1)}>Äldre ›</button>
              </div>
            )}
          </>
        ) : <p className="small muted" style={{ margin: 0 }}>Den första kistan öppnas efter tio moduler.</p>}
      </section>
    </div>
  );
}

/** Kapitelprov: open and failed tests first, then every test taken, best grade, always retakeable. */
function SubjectTestList({ index, done, tests }: { index: ChapterIndex; done: ReadonlySet<string>; tests: SubjectTests }) {
  const due = dueTests(index, done, tests);
  const taken = Object.keys(tests).map((id) => index.get(id)).filter((c) => !!c && !due.failed.includes(c));
  const rows = [...due.failed, ...due.open, ...taken.sort((a, b) => tests[b!.id]!.last.at - tests[a!.id]!.last.at)].filter((c) => !!c);
  return (
    <section className="stack-sm" aria-label="Kapitelprov">
      <div className="section-title" style={{ marginTop: 0 }}>Kapitelprov</div>
      {rows.length ? (
        <ul className="list card" style={{ padding: '0 16px' }}>
          {rows.map((c) => {
            const rec = tests[c!.id];
            const title = chapterTitleSv(index.titleOf(c!), c!);
            const failed = rec && rec.best.grade === 'F';
            return (
              <li key={c!.id} className="list-item">
                <span className={`grade-badge small${rec ? ` grade-${rec.best.grade}` : ''}`} aria-hidden>{rec ? rec.best.grade : '?'}</span>
                <span className="grow"><strong>{title}</strong><br />
                  <span className="xsmall muted">{rec ? `Bästa: ${rec.best.pct} % · ${rec.attempts} försök${failed ? ' · måste göras om' : ''}` : 'Väntar på dig'}</span>
                </span>
                <a className="xsmall" href={href({ name: 'subjectTest', id: c!.id })} aria-label={rec ? `Gör om ${title}` : `Gör ${title}`}>{rec ? 'Gör om' : 'Gör provet'}</a>
              </li>
            );
          })}
        </ul>
      ) : <p className="small muted" style={{ margin: 0 }}>Efter tio moduler i ett ämne kommer ett kapitelprov. Du kan alltid göra om gamla prov för att höja betyget.</p>}
    </section>
  );
}

export function ChapterTalk({ chapter }: { chapter: number }) {
  const repo = getContent();
  const rec = useLiveQuery(() => getDb().rewards.get(`chapter:${chapter}`), [chapter]);
  const ctx = useLiveQuery(async () => ({
    placement: await getMeta<PlacementResult>('placement'),
    known: (await getDb().cards.orderBy('senseId').uniqueKeys()).length,
  }), []);
  const [bodies, setBodies] = useState<Module[] | null | 'error'>(null);
  const ids = rec?.moduleIds;
  useEffect(() => {
    if (!ids?.length) return;
    let alive = true;
    Promise.all(ids.filter((id) => repo.getModule(id)).map((id) => repo.loadModuleBody(id))).then((b) => alive && setBodies(b), () => alive && setBodies('error'));
    return () => { alive = false; };
  }, [ids, repo]);
  const prompt = useMemo(() => (Array.isArray(bodies) && ctx ? buildChapterPrompt(chapter, bodies, repo, { estimatedLevel: ctx.placement?.estimatedLevel ?? null, knownWordCount: ctx.known }) : ''), [bodies, ctx, chapter, repo]);
  const [copied, setCopied] = useState(false);
  const back = () => navigate({ name: 'chapters' });
  if (rec === undefined) return <PageSkeleton />;
  if (!rec || !rec.moduleIds.length) return <div className="stack"><p>Kistan är inte öppnad än.</p><button className="btn secondary" onClick={back}>Till kistorna</button></div>;
  if (bodies === 'error') return <div className="stack"><p>Modulerna kunde inte laddas just nu.</p><button className="btn secondary" onClick={() => setBodies(null)}>Försök igen</button></div>;
  if (!prompt) return <PageSkeleton />;
  const copy = async () => {
    const r = await chatGptProvider.deliverPrompt(prompt);
    setCopied(r === 'copied');
    toast(r === 'copied' ? 'Samtalsprompten är kopierad' : 'Kunde inte kopiera – markera texten nedan och kopiera manuellt');
  };
  return (
    <div className="stack">
      <div className="session-bar">
        <button className="icon-btn" onClick={back} aria-label="Tillbaka"><Icon name="close" /></button>
        <strong className="grow">Kista {chapter} · Prata om orden</strong>
      </div>
      <div className="card tint-converse stack-sm">
        <h2>Prata om kapitlets ord med ChatGPT</h2>
        <p className="small" style={{ margin: 0 }}>Helt frivilligt: samtalet räknas inte in i något. Prompten tar med några ord från var och en av kapitlets tio moduler och de samtalsämnen som hör till dem.</p>
        <ol className="small" style={{ paddingLeft: 20, margin: 0 }}>
          <li>Tryck på <strong>Kopiera samtalsprompt</strong>.</li>
          <li>Öppna ChatGPT, klistra in prompten och starta röstläget.</li>
          <li>Prata så länge du vill och försök använda orden.</li>
        </ol>
        <Ja as="p" className="small muted" text="この{章|しょう}の{言葉|ことば}で{話|はな}す{練習|れんしゅう}です。{任意|にんい}なので、しなくても{大丈夫|だいじょうぶ}です。" />
      </div>
      <button className="btn block" onClick={copy}><Icon name="copy" size={18} /> {copied ? 'Kopierad – kopiera igen' : 'Kopiera samtalsprompt'}</button>
      <a className="btn secondary block" href={chatGptProvider.externalUrl} target="_blank" rel="noopener noreferrer"><Icon name="external" size={18} /> Öppna ChatGPT</a>
      <details>
        <summary>Visa prompten</summary>
        <pre className="card small" style={{ whiteSpace: 'pre-wrap', userSelect: 'text', fontFamily: 'inherit' }}>{prompt}</pre>
      </details>
      <hr />
      {rec.talkDoneAt
        ? <button className="btn ghost block" onClick={() => void markChapterTalk(chapter, false)}><Icon name="check" size={16} /> Samtalet är gjort – ångra</button>
        : <button className="btn accent block" onClick={async () => { await markChapterTalk(chapter); toast('Bra jobbat!'); back(); }}>Jag har pratat om orden</button>}
    </div>
  );
}
