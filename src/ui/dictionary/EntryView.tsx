import { spokenLemma } from '../../content/genus';
import { InflectionTable } from '../components/InflectionTable';
import { useLiveQuery } from 'dexie-react-hooks';
import { fitWord } from '../components/fitWord';
import { getContent } from '../../content/repository';
import { inflectionForms } from '../../content/morphology';
import type { VocabularyEntry } from '../../content/schema';
import { posSv } from '../../learning/exercises/generate';
import { knowledgeLevel } from '../../learning/knowledge';
import { toggleSaved } from '../../modules/savedWords';
import { excludeWord, getExcluded, includeWord } from '../../learning/excluded';
import { addRecentLookup } from '../../learning/recentLookups';
import { compoundParts } from '../../content/compounds';
import { ReportSheet } from '../components/ReportSheet';
import { useEffect, useState } from 'react';
import { getDb } from '../../storage/db';
import { getSettings } from '../../storage/settings';
import { devToolsOn } from '../../dev/devSwitch';
import { askConfirm } from '../components/Confirm';
import { describeCard } from '../../dev/devTools';
import { href } from '../app/router';
import { Icon } from '../components/Icon';
import { Ja } from '../components/Ja';
import { SpeakButton } from '../components/SpeakButton';
import { PronunciationButton } from '../components/Pronunciation';
import { toast } from '../components/Toast';
import { ComparisonView } from './ComparisonView';
import { SvText } from '../components/SvText';
import { PhotoCredit, WordImage } from '../components/WordImage';
import { imageFor } from '../../content/images';
import { toggleSelected, useSelection } from './selection';
import { addToWanted, WANTED_LIST_NAME } from '../../modules/wordPractice';
import { learnNow } from './SenseSheet';
import { fx } from '../../feedback/fx';
import { getWordNote, NOTE_MAX, setWordNote } from '../../learning/wordNotes';
import { SelfRecord } from '../components/SelfRecord';

export const LEVEL_SV = { introduced: 'Introducerat', understood: 'Förstått', active: 'Aktivt behärskat', consolidated: 'Långsiktigt befäst' } as const;
const REGISTER_SV: Record<string, string> = { informal: 'vardagligt', formal: 'formellt', technical: 'fackspråk', historical: 'historiskt', literary: 'litterärt' };
const REL_SV: Record<string, string> = { synonym: 'synonym', near: 'närliggande', antonym: 'motsats', related: 'relaterat' };

function SenseStatus({ senseId, word, inSheet }: { senseId: string; word: string; inSheet?: boolean }) {
  const [reporting, setReporting] = useState(false);
  const [noting, setNoting] = useState(false);
  const sel = useSelection();
  const data = useLiveQuery(async () => {
    const db = getDb();
    const [cards, events, saved, excluded, note] = await Promise.all([
      db.cards.where('senseId').equals(senseId).toArray(),
      db.reviewEvents.where('senseId').equals(senseId).toArray(),
      db.savedWords.get(senseId),
      getExcluded(),
      getWordNote(senseId),
    ]);
    return { note, level: knowledgeLevel(cards, events), inPool: cards.length > 0, saved, excluded: excluded.some((w) => w.senseId === senseId), card: cards[0], timeZone: (await getSettings()).timeZone };
  }, [senseId]);
  if (!data) return null;
  // 1.17 (del 3): while words are chosen in the dictionary, each sense can be chosen on its own.
  const picked = sel.active && sel.ids.includes(senseId);
  // 1.5 (Q8): taking a word out of the review is a real loss (the word may be forgotten), so it asks first.
  const remove = async () => {
    if (!(await askConfirm(`Ta bort ”${word}” ur repetitionen? Du repeterar inte ordet längre och kan glömma det. Du kan ångra under Inställningar.`, { confirmLabel: 'Ta bort', danger: true }))) return;
    await excludeWord(senseId);
    toast('Borttaget ur repetitionen');
  };
  return (
    <>
    {data.note && !noting && (
      <button type="button" className="word-note card tint-accent small" onClick={() => setNoting(true)} aria-label={`Din anteckning: ${data.note.text}. Ändra`}>
        <span className="xsmall muted" style={{ fontWeight: 800 }}>Din anteckning</span>
        <span style={{ whiteSpace: 'pre-wrap' }}>{data.note.text}</span>
      </button>
    )}
    {noting && <NoteEditor initial={data.note?.text ?? ''} onDone={async (text) => { await setWordNote(senseId, text); setNoting(false); if (text.trim() !== (data.note?.text ?? '')) toast(text.trim() ? 'Anteckningen sparades' : 'Anteckningen togs bort'); }} />}
    <div className="row wrap" style={{ gap: 8 }}>
      {sel.active && (
        <button className={`btn small${picked ? '' : ' secondary'}`} aria-pressed={picked} onClick={() => toggleSelected(senseId)}>
          <Icon name="check" size={16} /> {picked ? 'Vald' : 'Välj den här betydelsen'}
        </button>
      )}
      {data.level && <span className="chip done">{LEVEL_SV[data.level]}</span>}
      <button className="btn secondary small" aria-pressed={!!data.saved} onClick={async () => { /* 1.20.4: the sound comes with the tap, not after the word has been written to the database */ if (data.saved) fx.unsave(); else fx.save(); const on = await toggleSaved(senseId); toast(on ? 'Ordet sparades' : 'Borttaget från sparade ord'); }}>
        <Icon name="bookmark" size={16} /> {data.saved ? 'Sparat' : 'Spara ord'}
      </button>
      {data.excluded ? (
        <>
          <span className="badge">Studeras inte</span>
          <button className="btn secondary small" onClick={async () => { await includeWord(senseId); toast('Ordet studeras igen'); }}>Studera igen</button>
        </>
      ) : (
        <>
          {/* 1.21 (förslag 1): one tap learns this meaning now. In the sheet over a text or an exercise the word is
              only put in the list, so that the learner is not taken away from what she is doing. */}
          {!data.inPool && !sel.active && (inSheet ? (
            <button className="btn small" onClick={async () => { const n = await addToWanted([senseId]); toast(n ? `”${word}” finns nu i ${WANTED_LIST_NAME}` : `”${word}” finns redan i ${WANTED_LIST_NAME}`); }}>
              <Icon name="plus" size={16} /> Lägg till i {WANTED_LIST_NAME}
            </button>
          ) : (
            <button className="btn small" onClick={() => void learnNow([senseId])}>
              <Icon name="plus" size={16} /> Lär dig ordet nu
            </button>
          ))}
          {!data.inPool && data.saved?.queuedForLearning && <span className="badge">I kön för inlärning</span>}
          {data.inPool && <button className="btn ghost small" onClick={() => void remove()}><Icon name="hide" size={16} /> Ta bort ur repetitionen</button>}
        </>
      )}
      {!noting && <button className="btn ghost small" onClick={() => setNoting(true)}><Icon name="pencil" size={16} /> {data.note ? 'Ändra anteckning' : 'Anteckning'}</button>}
      <button className="btn ghost small" onClick={() => setReporting(true)}><Icon name="flag" size={16} /> Rapportera fel</button>
      {reporting && <ReportSheet senseId={senseId} word={word} onClose={() => setReporting(false)} />}
      {devToolsOn() && data.card && <div className="xsmall muted" style={{ flexBasis: '100%' }} data-testid="dev-card">Utvecklare: {describeCard(data.card, data.timeZone)}</div>}
    </div>
    </>
  );
}

/** 1.18 (P8): the learner's own note on the word. An empty note is removed. */
function NoteEditor({ initial, onDone }: { initial: string; onDone: (text: string) => void }) {
  const [text, setText] = useState(initial);
  return (
    <div className="stack-sm">
      <textarea className="input note-input" value={text} maxLength={NOTE_MAX} rows={3} autoFocus aria-label="Din anteckning om ordet"
        placeholder="Till exempel: en minnesregel, en mening du hört eller var du såg ordet." onChange={(e) => setText(e.target.value)} />
      <div className="row" style={{ gap: 8 }}>
        <button className="btn small" onClick={() => onDone(text)}>Spara anteckningen</button>
        <button className="btn ghost small" onClick={() => onDone(initial)}>Avbryt</button>
        {initial && <button className="btn ghost small" style={{ marginLeft: 'auto' }} onClick={() => onDone('')}>Ta bort</button>}
      </div>
    </div>
  );
}

/** 1.5 (P8): "kökssoffa = kök + soffa", each part a link to its own entry. */
export function CompoundLine({ parts, onOpen }: { parts: { text: string; entryId: string; lemma: string }[]; onOpen: (entryId: string) => void }) {
  return (
    <p className="compound small" data-testid="compound-parts">
      <span className="muted">Sammansatt av </span>
      {parts.map((p, i) => (
        <span key={i}>{i > 0 && <span className="muted"> + </span>}<button type="button" className="compound-part" onClick={() => onOpen(p.entryId)} title={p.lemma}>{p.text}</button></span>
      ))}
    </p>
  );
}

export function EntryView({ entry, focusSenseId, onOpenSense, inSheet }: { entry: VocabularyEntry; focusSenseId?: string; onOpenSense: (senseId: string) => void; /** 1.21: shown in the sheet over a text or an exercise. */ inSheet?: boolean }) {
  const repo = getContent();
  // 1.17 del 4: a noted word opens its sense, any other word the headword's first sense.
  const openLinked = (id: string, senseId?: string) => onOpenSense(senseId ?? repo.getLexEntry(id)!.senses[0]!.id);
  const forms = inflectionForms(entry.inflection);
  const infl = entry.inflection;
  const parts = compoundParts(entry, repo.lexicon);
  useEffect(() => { void addRecentLookup(entry.id); }, [entry.id]);
  // 1.18.3 (system 5): the word, its picture and its first meaning are drawn first; the other meanings and the
  // inflection follow right after, in a render that may be interrupted, so the page opens without a freeze.
  const [full, setFull] = useState(false);
  useEffect(() => {
    setFull(false);
    // After the first part has been painted (one frame), not as a transition: a transition could wait for
    // other background work, such as a tab being built ahead.
    let t = 0;
    const f = requestAnimationFrame(() => { t = window.setTimeout(() => setFull(true), 0); });
    return () => { cancelAnimationFrame(f); clearTimeout(t); };
  }, [entry.id]);
  return (
    <article className="stack" lang="sv">
      <header>
        <div className="row">
          <h1 className="grow fit-box" style={{ marginBottom: 0 }}><span className="fit-word" style={{ display: 'block', ...fitWord(entry.lemma).style }}>
            {infl.kind === 'noun' && <span className="muted" style={{ fontWeight: 400 }}>{infl.gender} </span>}
            {entry.lemma}
          </span></h1>
          <SpeakButton text={spokenLemma(entry)} />
        </div>
        <div className="row wrap small muted" style={{ gap: 6 }}>
          <span>{posSv(entry.pos)}</span>
          {infl.kind === 'verb' && infl.particle && <span className="badge">partikelverb</span>}
          {infl.kind === 'noun' && infl.indefPl === null && <span className="badge">ingen plural</span>}
          <span className="badge">nivå {entry.level}</span>
          <PronunciationButton word={entry.lemma} />
        </div>
        <SelfRecord text={spokenLemma(entry)} />
        {parts && <CompoundLine parts={parts} onOpen={(id) => onOpenSense(repo.getLexEntry(id)!.senses[0]!.id)} />}
        {entry.pronunciationNote && <p className="small muted" style={{ marginTop: 6 }}>Uttal: {entry.pronunciationNote}</p>}
      </header>

      {entry.senses.length > 1 && (
        <nav className="card small" aria-label="Betydelser">
          <strong>{entry.senses.length} betydelser:</strong>{' '}
          {entry.senses.map((s, i) => <span key={s.id}>{i > 0 && ' · '}{i + 1}. {s.labelSv ?? <Ja text={s.ja} />}</span>)}
        </nav>
      )}
      {entry.senses.map((s, i) => {
        if (i > 0 && !full) return <section key={s.id} className="card entry-later" aria-busy="true" />;
        const comparisons = repo.comparisonsForSense(s.id);
        return (
          <section key={s.id} className="card stack-sm" style={focusSenseId === s.id && entry.senses.length > 1 ? { borderColor: 'var(--c-primary-soft)', borderWidth: 2 } : undefined}>
            {/* 1.17 (del 3, punkt 11): the picture or animation of the sense, as in the word introduction. The first
                (or the opened) sense plays its animation once; the others show the still frame. */}
            {imageFor(s.id) && (
              <div className="entry-picture" data-testid="entry-picture">
                <WordImage senseId={s.id} size={entry.senses.length > 1 ? 140 : 168} label={entry.lemma} mode={(focusSenseId ?? entry.senses[0]!.id) === s.id ? 'intro' : 'still'} />
                <PhotoCredit senseId={s.id} />
              </div>
            )}
            <div className="row">
              {entry.senses.length > 1 && <span className="sense-num current">{i + 1}</span>}
              <div className="grow">
                {s.labelSv && entry.senses.length > 1 && <div className="small muted">{s.labelSv}</div>}
                <Ja text={s.ja} className="prompt-ja" />
              </div>
              {s.register !== 'neutral' && <span className="badge">{REGISTER_SV[s.register]}</span>}
              {s.level && s.level !== entry.level && <span className="badge">nivå {s.level}</span>}
            </div>
            {s.inflection && (
              // Kvalitetsplanen A6: this sense inflects differently from the headword (ett damm / en damm).
              <p className="small muted">Böjning i den här betydelsen: {s.inflection.kind === 'noun' && `${s.inflection.gender} `}{inflectionForms(s.inflection).map((f) => f.form).join(', ')}{s.inflection.kind === 'noun' && s.inflection.indefPl === null ? ' (ingen plural)' : ''}</p>
            )}
            <p><SvText text={s.defSv} exclude={[entry.id]} links={s.senseLinks?.def} onOpen={openLinked} /></p>
            <Ja text={s.defJa} as="p" className="ja-word" />
            {s.explanation && (
              <div className="card tint-primary stack-sm small" style={{ boxShadow: 'none' }}>
                <div className="xsmall muted" style={{ fontWeight: 800 }}>Förklaring · <Ja text="{詳|くわ}しい{説明|せつめい}" /></div>
                <div><SvText text={s.explanation.sv} exclude={[entry.id]} links={s.senseLinks?.expl} onOpen={openLinked} /></div>
                <Ja text={s.explanation.ja} as="div" className="ja-word" />
              </div>
            )}
            {s.examples.map((ex, k) => (
              <div key={k} className="stack-sm" style={{ borderLeft: '3px solid var(--c-primary-tint)', paddingLeft: 10 }}>
                <div className="row"><span className="grow"><SvText text={ex.sv} exclude={[entry.id]} links={s.senseLinks?.[`ex${k}`]} onOpen={openLinked} /></span><SpeakButton text={ex.sv} label="Lyssna på meningen" /></div>
                <Ja text={ex.ja} as="div" className="ja-word ja-example" />
              </div>
            ))}
            {s.collocations && s.collocations.length > 0 && (
              <div className="small"><span className="muted">Vanliga kombinationer: </span>{s.collocations.join(' · ')}</div>
            )}
            {s.usageNote && (
              <div className="card tint-warning stack-sm small" style={{ boxShadow: 'none' }}>
                <div>{s.usageNote.sv}</div>
                <Ja text={s.usageNote.ja} as="div" className="ja-word" />
              </div>
            )}
            {s.synonyms && s.synonyms.length > 0 && (
              <div className="stack-sm">
                <div className="small muted">Närliggande ord</div>
                {s.synonyms.map((r) => {
                  const other = repo.getLex(r.senseId);
                  if (!other) return null;
                  return (
                    <div key={r.senseId} className="small">
                      <button className="btn ghost small" style={{ paddingLeft: 0 }} onClick={() => onOpenSense(r.senseId)}>{other.entry.lemma}</button>
                      <span className="badge">{REL_SV[r.relation]}</span> <Ja text={other.sense.ja} className="ja-gloss" />
                      {r.noteSv && <div>{r.noteSv}</div>}
                      {r.noteJa && <Ja text={r.noteJa} as="div" className="ja-word" />}
                    </div>
                  );
                })}
              </div>
            )}
            {comparisons.map((c) => <ComparisonView key={c.id} cmp={c} onOpenSense={onOpenSense} highlight={s.id} />)}
            <SenseStatus senseId={s.id} word={entry.lemma} inSheet={inSheet} />
            {repo.modulesForSense(s.id).length > 0 && (
              <div className="small muted">Moduler: {repo.modulesForSense(s.id).map((m, k) => <span key={m.id}>{k > 0 && ', '}<a href={href({ name: 'module', id: m.id })}>{m.titleSv}</a></span>)}</div>
            )}
          </section>
        );
      })}

      {forms.length > 0 && full && (
        <section className="card">
          <h3>Böjning</h3>
          <InflectionTable inflection={infl} senseId={entry.senses[0]?.id} />
        </section>
      )}
      <p className="xsmall faint">Innehållsstatus: {entry.senses.every((s) => s.quality.status === 'reviewed') ? 'granskat' : 'AI-utkast, ej mänskligt granskat ännu'}</p>
    </article>
  );
}
