import { Avatar } from '../avatar/Avatar';
import { fmt } from '../../lib/format';
import { useLiveQuery } from 'dexie-react-hooks';
import { useEffect, useLayoutEffect, useState } from 'react';
import { getContent } from '../../content/repository';
import type { LexEntry } from '../../content/repository';
import { warmDictionaryIndex } from '../../dictionary/dictionaryService';
import { useQuickSearch } from '../dictionary/useQuickSearch';
import { getDb } from '../../storage/db';
import { goBack, href, navigate } from '../app/router';
import { Ja } from '../components/Ja';
import { EntryView } from '../dictionary/EntryView';
import { SearchResults } from '../dictionary/SearchResults';
import { EntryGate } from '../app/useSenses';
import { PageHeader } from '../components/PageHeader';
import { clearRecentLookups, getRecentLookups } from '../../learning/recentLookups';
import { Icon } from '../components/Icon';
import { SelectionBar } from '../dictionary/SelectionBar';
import { startSelecting, toggleSelected, useSelection } from '../dictionary/selection';
import { addToWanted, ensureWantedList, getWordPractice, sortLists, WANTED_LIST_NAME } from '../../modules/wordPractice';
import { getMissingText, missingCount, takeArrivedWords } from '../../learning/missingWords';
import { SensePickSheet } from '../dictionary/SenseSheet';
import { toast } from '../components/Toast';
import { wordOfTheDay } from '../../daily/wordOfTheDay';
import { useSettings, useToday } from '../app/hooks';
import { useTabActive, useTabVisit } from '../app/tabActive';
import { imageFor } from '../../content/images';
import { DICT_TOOLS } from '../app/router';
import { TOOL_INFO } from './DictTools';
import { practise } from './MyLists';
import { WordImage } from '../components/WordImage';
import { getSpeech } from '../../audio/speech';

/** 1.17 (del 3): the round mark of a word row while words are chosen. */
export function PickMark({ on }: { on: boolean }) {
  return <span className={`pick-mark${on ? ' on' : ''}`} aria-hidden>{on && <Icon name="check" size={14} />}</span>;
}

/** 1.17 (del 3): an unfinished "Öva på valda ord" can be continued from the dictionary and Mina listor. */
export function ContinuePractice() {
  const wp = useLiveQuery(() => getWordPractice(), [], null);
  if (!wp) return null;
  const n = wp.phase === 'learn' ? wp.learnIds.length : wp.reviewIds.length;
  return (
    <a className="card row continue-practice" href={href({ name: 'wordPractice' })} style={{ gap: 12, textDecoration: 'none', color: 'inherit' }}>
      <span className="icon-circle" aria-hidden><Icon name="review" size={18} /></span>
      <span className="grow"><strong>Fortsätt öva</strong><br /><span className="xsmall muted">{wp.phase === 'learn' ? `${n} nya ord att lära in` : `${n} ord att repetera`}</span></span>
      <Icon name="chevron" size={18} />
    </a>
  );
}

/** Rows shown at a time in the word list (1.2: never all 19 000 words at once). */
export const LIST_PAGE = 60;
/** 1.19: the words of the A–Ö list lie in cards of this many rows (about 2 500 px each). */
const CARD_ROWS = 30;
const LETTERS = 'abcdefghijklmnopqrstuvwxyzåäö#'.split('');

/** 1.5 (Q10): the words looked up most recently, as one tap each. */
function RecentLookups() {
  const repo = getContent();
  const ids = useLiveQuery(() => getRecentLookups(), [], []);
  const entries = ids.map((id) => repo.getLexEntry(id)).filter((e): e is LexEntry => !!e);
  if (!entries.length) return null;
  return (
    <section className="stack-sm">
      <div className="row between">
        <div className="section-title" style={{ margin: 0 }}>Senast uppslagna</div>
        <button className="btn ghost small" onClick={() => void clearRecentLookups()}>Rensa</button>
      </div>
      <div className="recent-chips">
        {entries.map((e) => <a key={e.id} className="chip" href={href({ name: 'dictionary', entryId: e.id })} lang="sv">{e.lemma}</a>)}
      </div>
    </section>
  );
}

/** 1.2: the search, the letter and the scroll position survive opening a word and going back. */
const remembered = { q: '', letter: 'a', shown: LIST_PAGE, scrollY: 0, browse: false };

/** 1.18 (U10), 1.18.2: today's word on the dictionary's start, with its picture and a button that says it. */
function TodaysWord() {
  const today = useToday();
  const settings = useSettings();
  const repo = getContent();
  const w = today && repo.lexiconReady ? wordOfTheDay(today) : undefined;
  if (!w) return null;
  return (
    <div className="card row dict-today">
      <a className="row grow" href={href({ name: 'dictionary', entryId: w.entry.id })} style={{ gap: 12, textDecoration: 'none', color: 'inherit', minWidth: 0 }}>
        {imageFor(w.sense.id) ? <WordImage senseId={w.sense.id} size={56} label={w.entry.lemma} /> : <span className="icon-circle big" aria-hidden><Icon name="sparkle" size={22} /></span>}
        <span className="grow"><span className="xsmall dict-kicker">Dagens ord</span><br /><strong lang="sv" className="dict-today-word">{w.entry.lemma}</strong><br /><Ja text={w.sense.ja} className="small ja-gloss" /></span>
      </a>
      <button type="button" className="btn ghost small icon-only" aria-label={`Lyssna: ${w.entry.lemma}`} onClick={() => getSpeech().speak(w.entry.lemma, { rate: settings.ttsRate })}><Icon name="speaker" size={20} /></button>
    </div>
  );
}

/** 1.18.2: tips that Urara gives on the dictionary's start, one per visit. */
const TIPS = [
  'Du kan söka på japanska också, till exempel 猫.',
  'Skriv en böjd form, som ”sprang”, så hittar jag ”springa”.',
  'Kana fungerar: prova ねこ.',
  'Tryck på högtalaren i en ordpost för att höra ordet.',
  'Spara ord du vill komma ihåg. De hamnar under Sparade ord.',
  'Med ”Välj ord” kan du öva på precis de ord du vill.',
  'Tryck på plus vid en sökträff, så lär du dig ordet direkt.',
  'Hittar du inte ett ord? Skriv upp det under Ord som saknas.',
];

/** 1.18.8 (produktägarens val 6): four tools instead of chance – each opens a page that looks things up for real. */
function DictToolsGrid() {
  return (
    <section className="stack-sm" aria-labelledby="dict-tools-title">
      <h2 id="dict-tools-title" className="section-title" style={{ margin: 0 }}>Verktyg</h2>
      <div className="dict-tools">
        {DICT_TOOLS.map((t) => (
          <a key={t} className="dict-tool" href={href({ name: 'dictionary', tool: t })}>
            <span className="icon-circle" aria-hidden>{TOOL_INFO[t].mark}</span>
            <strong>{TOOL_INFO[t].title}</strong>
            <span className="xsmall muted">{TOOL_INFO[t].sub}</span>
          </a>
        ))}
      </div>
    </section>
  );
}

/**
 * 1.18.8 (produktägaren: listorna man sätter ihop ur ordboken ska synas tydligare i ordboken): Mina listor as a part
 * of the dictionary's start – Sparade ord, every list with its own Öva, and Ny lista, which starts choosing words.
 */
function DictLists({ savedCount }: { savedCount: number }) {
  const lists = useLiveQuery(async () => sortLists(await getDb().wordLists.toArray()), [], []);
  const missing = useLiveQuery(async () => missingCount(await getMissingText()), [], 0);
  useEffect(() => { ensureWantedList().catch(() => undefined); }, []);
  return (
    <section className="stack-sm dict-lists" aria-labelledby="dict-lists-title">
      <div className="row between">
        <h2 id="dict-lists-title" className="section-title" style={{ margin: 0 }}>Mina listor</h2>
        {lists.length > 0 && <a className="btn ghost small" href={href({ name: 'lists' })}>Alla</a>}
      </div>
      <ul className="list card" style={{ padding: '0 12px' }}>
        <li>
          <a className="list-item" href={href({ name: 'dictionary', tab: 'saved' })}>
            <span className="icon-circle" aria-hidden><Icon name="star" size={18} /></span>
            <span className="grow"><strong>Sparade ord</strong><br /><span className="xsmall muted">{savedCount ? `${savedCount} ord` : 'Tryck på ”Spara ord” i en ordpost'}</span></span>
            <Icon name="chevron" size={18} />
          </a>
        </li>
        {lists.slice(0, 5).map((l) => (
          <li key={l.id} className="row" style={{ gap: 8 }}>
            <a className="list-item grow" href={href({ name: 'list', id: l.id })}>
              <span className="icon-circle" aria-hidden><Icon name="bookmark" size={18} /></span>
              <span className="grow"><strong>{l.name}</strong><br /><span className="xsmall muted">{l.senseIds.length} ord</span></span>
            </a>
            <button className="btn small" disabled={!l.senseIds.length} onClick={() => void practise(l.senseIds, l.id)} aria-label={`Öva på ${l.name}`}>Öva</button>
          </li>
        ))}
        <li>
          <a className="list-item" href={href({ name: 'dictionary', tab: 'missing' })}>
            <span className="icon-circle" aria-hidden><Icon name="pencil" size={18} /></span>
            <span className="grow"><strong>Ord som saknas</strong><br /><span className="xsmall muted">{missing ? `${missing} ord uppskrivna` : 'Skriv upp ord som inte finns i ordboken'}</span></span>
            <Icon name="chevron" size={18} />
          </a>
        </li>
        <li>
          <button type="button" className="list-item" aria-label="Ny lista: välj ord och spara dem som en lista" onClick={() => { startSelecting(); window.scrollTo({ top: 0 }); }}>
            <span className="icon-circle" aria-hidden><Icon name="plus" size={18} /></span>
            <span className="grow" style={{ textAlign: 'left' }}><strong>Ny lista</strong><br /><span className="xsmall muted">Välj ord och spara dem som en lista att öva på</span></span>
          </button>
        </li>
      </ul>
    </section>
  );
}

function UraraTip() {
  const [i] = useState(() => Math.floor(Math.random() * TIPS.length));
  const tab = useTabVisit();
  return (
    <div className="row dict-tip">
      <Avatar key={tab.visit} name="urara-tanker" size={56} play={tab.active} label="Urara" />
      <p className="dict-tip-bubble small">{TIPS[i]}</p>
    </div>
  );
}

function WordList() {
  const repo = getContent();
  const sel = useSelection();
  const groups = repo.byLetter();
  const [letter, setLetter] = useState(remembered.letter);
  const [shown, setShown] = useState(remembered.shown);
  // 1.21 (förslag 4): a word with several meanings asks which of them to choose.
  const [pick, setPick] = useState<LexEntry | null>(null);
  const words: LexEntry[] = groups.get(letter) ?? [];
  useEffect(() => { remembered.letter = letter; remembered.shown = shown; }, [letter, shown]);
  return (
    <section className="stack-sm">
      <div className="letter-row" role="tablist" aria-label="Bokstav">
        {LETTERS.filter((l) => groups.has(l)).map((l) => (
          <button key={l} role="tab" aria-selected={l === letter} className={`letter-btn${l === letter ? ' on' : ''}`} onClick={() => { setLetter(l); setShown(LIST_PAGE); }}>{l.toUpperCase()}</button>
        ))}
      </div>
      <div className="section-title">{letter === '#' ? 'Övriga' : letter.toUpperCase()} · {fmt(words.length)} av {fmt(repo.lexicon.length)} ord</div>
      {/* 1.19: one card per CARD_ROWS words, so no painted surface is taller than 4 000 px (ARCHITECTURE.md, beslut 61). */}
      {Array.from({ length: Math.ceil(Math.min(shown, words.length) / CARD_ROWS) }, (_, c) => (
      <ul key={c} className="list card word-list" style={{ padding: '0 16px' }} aria-label={c === 0 ? 'Orden A–Ö' : `Orden A–Ö, del ${c + 1}`}>
        {words.slice(c * CARD_ROWS, Math.min(shown, (c + 1) * CARD_ROWS)).map((e) => {
          const label = <span className="grow word-row"><strong lang="sv">{e.lemma}</strong><Ja text={e.senses[0]!.ja} className="small ja-gloss" /></span>;
          if (!sel.active) return <li key={e.id}><a className="list-item" href={href({ name: 'dictionary', entryId: e.id })}>{label}</a></li>;
          const on = e.senses.some((s) => sel.ids.includes(s.id));
          return <li key={e.id}><button type="button" className="list-item" aria-pressed={on} onClick={() => (e.senses.length > 1 ? setPick(e) : toggleSelected(e.senses[0]!.id))}><PickMark on={on} />{label}</button></li>;
        })}
      </ul>
      ))}
      {shown < words.length && <button className="btn secondary block" onClick={() => setShown((n) => n + LIST_PAGE)}>Visa fler ({words.length - shown} kvar)</button>}
      {pick && <SensePickSheet entry={pick} onClose={() => setPick(null)} />}
    </section>
  );
}

export function DictionaryScreen({ entryId, tab }: { entryId?: string; tab?: 'saved' }) {
  const repo = getContent();
  const [q, setQuery] = useState(remembered.q);
  const setQ = (v: string) => { remembered.q = v; setQuery(v); };
  const [browse, setBrowse] = useState(remembered.browse);
  const isList = !entryId && tab !== 'saved';
  const hits = useQuickSearch(q, 40);
  useEffect(() => { warmDictionaryIndex(); }, []);
  // Restore the scroll position of the list after coming back from a word.
  const active = useTabActive();
  useLayoutEffect(() => {
    // 1.18.3: the kept dictionary tab keeps its own scroll position; this is for the list behind a word.
    if (!isList || !active) return;
    window.scrollTo(0, remembered.scrollY);
    return () => { remembered.scrollY = window.scrollY; };
  }, [isList, active]);
  const saved = useLiveQuery(() => getDb().savedWords.orderBy('savedAt').reverse().toArray(), [], []);
  const sel = useSelection();
  // 1.21 (förslag 5): words that were sent as missing and are in the dictionary now go to the standing list.
  useEffect(() => {
    if (!repo.lexiconReady) return;
    void takeArrivedWords(repo).then(async (found) => {
      if (!found.length) return;
      await addToWanted(found.map((f) => f.senseId));
      toast(found.length === 1 ? `”${found[0]!.word}” finns nu i ordboken och ligger i ${WANTED_LIST_NAME}` : `${found.length} ord du saknade finns nu i ordboken och ligger i ${WANTED_LIST_NAME}`);
    }).catch(() => undefined);
  }, [repo, repo.lexiconReady]);
  if (entryId && repo.getLexEntry(entryId)) {
    return (
      <div className={`stack${sel.active ? ' selecting' : ''}`}>
        <PageHeader title="Ordbok" onBack={() => goBack({ name: 'dictionary' })} />
        <EntryGate entryId={entryId}>
          {(entry) => <EntryView entry={entry} onOpenSense={(senseId) => navigate({ name: 'dictionary', entryId: repo.getLex(senseId)!.entry.id })} />}
        </EntryGate>
        <SelectionBar />
      </div>
    );
  }
  return (
    <div className={`stack${sel.active ? ' selecting' : ''}`}>
      {/* 1.18.4: the search is the page. The title shares its row with two small buttons, Sparade ord and
          Välj ord, and the search box below is large and stays at the top while the page scrolls. */}
      <div className="row dict-head">
        {/* 1.18.9 (produktägaren): Sparade ord has a back button, like the dictionary's other pages. */}
        {tab === 'saved' && <button type="button" className="icon-btn" onClick={() => goBack({ name: 'dictionary' })} aria-label="Tillbaka till ordboken"><Icon name="back" /></button>}
        <h1 className="grow" style={{ margin: 0 }}>{tab === 'saved' ? 'Sparade ord' : 'Ordbok'}</h1>
        <nav className="row dict-head-tools" role="tablist" aria-label="Ordboken">
          {tab === 'saved'
            ? <a role="tab" aria-selected={false} className="dict-head-btn" href={href({ name: 'dictionary' })}><Icon name="search" size={18} /> Sök</a>
            : <a role="tab" aria-selected={false} className="dict-head-btn" href={href({ name: 'dictionary', tab: 'saved' })} aria-label={`Sparade ord (${saved.length})`}><Icon name="star" size={18} /><span className="dict-head-label">Sparade</span><span className="dict-head-count">· {saved.length}</span></a>}
          {!sel.active && <button type="button" className="dict-head-btn" onClick={() => startSelecting()} aria-label="Välj ord"><Icon name="check" size={18} /> Välj</button>}
        </nav>
      </div>
      {sel.active ? <p className="small muted" style={{ margin: 0 }}>{sel.listId ? 'Lägg till eller ta bort ord i listan. ' : ''}Tryck på orden du vill öva på. Sök, byt bokstav eller öppna Sparade ord – valet finns kvar.</p> : <ContinuePractice />}
      {tab === 'saved' ? (
        saved.length === 0 ? <div className="empty-state"><Avatar name="urara-tanker" size={112} label="Urara tänker" /><p className="muted small">Inga sparade ord ännu. Tryck på ”Spara ord” i en ordpost.</p></div> : (
          <ul className="list card" style={{ padding: '0 16px' }}>
            {saved.map((w) => {
              const ref = repo.getLex(w.senseId);
              if (!ref) return null;
              return (
                <li key={w.senseId}>
                  {sel.active ? (
                    <button type="button" className="list-item" aria-pressed={sel.ids.includes(w.senseId)} onClick={() => toggleSelected(w.senseId)}>
                      <PickMark on={sel.ids.includes(w.senseId)} />
                      <span className="grow"><strong lang="sv">{ref.entry.lemma}</strong> <Ja text={ref.sense.ja} className="small ja-gloss" /></span>
                    </button>
                  ) : (
                    <a className="list-item" href={href({ name: 'dictionary', entryId: ref.entry.id })}>
                      <span className="grow"><strong lang="sv">{ref.entry.lemma}</strong> <Ja text={ref.sense.ja} className="small ja-gloss" /></span>
                      {w.queuedForLearning && !w.learnedAt && <span className="badge">i kön</span>}
                      {w.learnedAt && <span className="badge">i repetition</span>}
                    </a>
                  )}
                </li>
              );
            })}
          </ul>
        )
      ) : (
        <>
          <div className="dict-search">
            <span className="dict-search-icon" aria-hidden><Icon name="search" size={20} /></span>
            <input className="input search dict-search-input" type="search" enterKeyHint="search" placeholder="Svenska, japanska eller kana" value={q} onChange={(e) => setQ(e.target.value)} aria-label="Sök i ordboken" autoCapitalize="off" autoCorrect="off" spellCheck={false} />
            {q && <button type="button" className="dict-search-clear" aria-label="Töm sökrutan" onClick={() => setQ('')}><Icon name="close" size={16} /></button>}
          </div>
          {q.trim() ? <SearchResults hits={hits} onOpen={(id) => navigate({ name: 'dictionary', entryId: id })} selected={sel.active ? sel.ids : undefined} onToggle={toggleSelected} query={q} /> : (
            // 1.18 (U10): the dictionary opens on the search. The A–Ö list is one tap away, and remembered.
            <>
              <RecentLookups />
              <TodaysWord />
              {!sel.active && <DictToolsGrid />}
              {!sel.active && <DictLists savedCount={saved.length} />}
              {browse || sel.active ? <WordList /> : (
                <>
                  <button className="btn secondary block" onClick={() => { remembered.browse = true; setBrowse(true); }}>Bläddra A–Ö · {fmt(repo.lexicon.length)} ord</button>
                  <UraraTip />
                </>
              )}
            </>
          )}
        </>
      )}
      <SelectionBar />
    </div>
  );
}
