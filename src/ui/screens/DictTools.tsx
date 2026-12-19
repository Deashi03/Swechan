/**
 * 1.18.8 (produktägarens val 6 ur planen "ordboken, startsidan och Uraras meny": "Verktyg i stället för slump").
 * The dictionary's four tools, each a small page of its own reached from the dictionary's start:
 *  - Böjning: write any form ("sprang") and see the base word and its whole inflection,
 *  - Jämför ord: two words side by side (word class, meaning, forms) and the written comparison when there is one,
 *  - en eller ett: write a noun and see its gender large, with the definite and plural forms,
 *  - Fraser: every phrase in the dictionary, filtered by what you write.
 * They read only the lexicon that is already in memory (lemma, word class, inflection, the Japanese gloss), so
 * they load nothing new and cost nothing at start.
 */
import { useMemo, useState } from 'react';
import { getContent, type LexEntry } from '../../content/repository';
import type { Inflection } from '../../content/schema';
import type { DictionaryHit } from '../../dictionary/searchIndex';
import { posSv } from '../../learning/exercises/generate';
import { goBack, href, navigate, type DictTool } from '../app/router';
import { Icon } from '../components/Icon';
import { InflectionTable } from '../components/InflectionTable';
import { Ja } from '../components/Ja';
import { PageHeader } from '../components/PageHeader';
import { ComparisonView } from '../dictionary/ComparisonView';
import { useQuickSearch } from '../dictionary/useQuickSearch';

export const TOOL_INFO: Record<DictTool, { title: string; sub: string; icon: string; mark?: string }> = {
  inflect: { title: 'Böjning', sub: 'Skriv en form, få grundordet', icon: 'pencil', mark: 'Aa' },
  compare: { title: 'Jämför ord', sub: 'Två ord sida vid sida', icon: 'review', mark: '⇄' },
  gender: { title: 'en eller ett', sub: 'Slå upp ett substantivs genus', icon: 'book', mark: 'en' },
  phrases: { title: 'Fraser', sub: 'Uttryck och fasta fraser', icon: 'book', mark: '”' },
};

/** The entries of the hits, each once, in the order found. Exported for tests. */
export function hitEntries(hits: DictionaryHit[], keep: (e: LexEntry) => boolean = () => true): { entry: LexEntry; hit: DictionaryHit }[] {
  const repo = getContent();
  const seen = new Set<string>();
  const out: { entry: LexEntry; hit: DictionaryHit }[] = [];
  for (const h of hits) {
    if (seen.has(h.entryId)) continue;
    seen.add(h.entryId);
    const e = repo.getLexEntry(h.entryId);
    if (e && keep(e)) out.push({ entry: e, hit: h });
  }
  return out;
}

/** The gloss of the sense a hit matched, or of the first sense. */
function glossOf(entry: LexEntry, hit?: DictionaryHit): string {
  return (hit?.senseId && entry.senses.find((s) => s.id === hit.senseId)?.ja) || entry.senses[0]?.ja || '';
}

/** The noun forms said in one line: "en bil – bilen – bilar – bilarna". Exported for tests. */
export function nounLine(inf: Extract<Inflection, { kind: 'noun' }>): string {
  return [`${inf.gender} ${inf.indefSg}`, inf.defSg, inf.indefPl, inf.defPl].filter(Boolean).join(' – ');
}

function SearchBox({ value, onChange, placeholder, label, autoFocus }: { value: string; onChange: (v: string) => void; placeholder: string; label: string; autoFocus?: boolean }) {
  return (
    <div className="dict-search">
      <span className="dict-search-icon" aria-hidden><Icon name="search" size={20} /></span>
      <input className="input search dict-search-input" type="search" enterKeyHint="search" placeholder={placeholder} value={value} onChange={(e) => onChange(e.target.value)} aria-label={label} autoCapitalize="off" autoCorrect="off" spellCheck={false} autoFocus={autoFocus} />
      {value && <button type="button" className="dict-search-clear" aria-label="Töm sökrutan" onClick={() => onChange('')}><Icon name="close" size={16} /></button>}
    </div>
  );
}

const open = (entryId: string) => navigate({ name: 'dictionary', entryId });

/**
 * 1.18.9 (produktägaren: efter ett ordkort i Jämför ord var det andra ordet borta): what each tool holds is kept
 * while the app is open, so going back from a word card finds the tool as it was.
 */
const kept: { inflect: string; gender: string; phrases: string; a: string | null; b: string | null } = { inflect: '', gender: '', phrases: '', a: null, b: null };
function useKept<K extends 'inflect' | 'gender' | 'phrases'>(k: K): [string, (v: string) => void] {
  const [v, setV] = useState(kept[k]);
  return [v, (n: string) => { kept[k] = n; setV(n); }];
}
function useKeptEntry(k: 'a' | 'b'): [LexEntry | null, (e: LexEntry | null) => void] {
  const [v, setV] = useState<LexEntry | null>(() => (kept[k] ? getContent().getLexEntry(kept[k]!) ?? null : null));
  return [v, (e: LexEntry | null) => { kept[k] = e?.id ?? null; setV(e); }];
}

function EntryRow({ entry, hit, right }: { entry: LexEntry; hit?: DictionaryHit; right?: React.ReactNode }) {
  return (
    <li>
      <a className="list-item" href={href({ name: 'dictionary', entryId: entry.id })}>
        <span className="grow">
          <strong lang="sv">{entry.lemma}</strong> <span className="xsmall muted">{posSv(entry.pos)}</span>
          {hit?.kind === 'form' && <span className="xsmall faint"> ← {hit.matchedKey}</span>}
          <br /><Ja text={glossOf(entry, hit)} className="small ja-gloss" />
        </span>
        {right ?? <Icon name="chevron" size={18} />}
      </a>
    </li>
  );
}

function InflectTool() {
  const [q, setQ] = useKept('inflect');
  const hits = useQuickSearch(q, 30);
  const found = hitEntries(hits, (e) => !!e.inflection && e.inflection.kind !== 'none');
  const first = found[0];
  return (
    <>
      <p className="small muted" style={{ margin: 0 }}>Skriv en böjd form, till exempel <em>sprang</em>, <em>husen</em> eller <em>större</em>, så visas grundordet och alla former.</p>
      <SearchBox value={q} onChange={setQ} placeholder="En form, t.ex. sprang" label="Form att slå upp" autoFocus={!q} />
      {q.trim() && !found.length && !hits.pending && <p className="muted small">Inget ord med böjning hittades.</p>}
      {first && (
        <section className="card tool-result" aria-label={`Böjning av ${first.entry.lemma}`}>
          <div className="row between">
            <span><strong lang="sv" style={{ fontSize: '1.3rem' }}>{first.entry.lemma}</strong> <span className="xsmall muted">{posSv(first.entry.pos)}</span><br /><Ja text={glossOf(first.entry, first.hit)} className="small ja-gloss" /></span>
            <button type="button" className="btn ghost small" onClick={() => open(first.entry.id)}>Öppna</button>
          </div>
          <InflectionTable key={first.entry.id} inflection={first.entry.inflection!} notes={false} />
        </section>
      )}
      {found.length > 1 && (
        <>
          <div className="section-title">Fler ord</div>
          <ul className="list card" style={{ padding: '0 16px' }}>{found.slice(1, 8).map(({ entry, hit }) => <EntryRow key={entry.id} entry={entry} hit={hit} />)}</ul>
        </>
      )}
    </>
  );
}

function GenderTool() {
  const [q, setQ] = useKept('gender');
  const hits = useQuickSearch(q, 30);
  const nouns = hitEntries(hits, (e) => e.inflection?.kind === 'noun').slice(0, 8);
  return (
    <>
      <p className="small muted" style={{ margin: 0 }}>Skriv ett substantiv på svenska eller japanska. Du ser om det heter <strong>en</strong> eller <strong>ett</strong>, och hur det böjs.</p>
      <SearchBox value={q} onChange={setQ} placeholder="Ett substantiv, t.ex. hus eller 猫" label="Substantiv" autoFocus={!q} />
      {q.trim() && !nouns.length && !hits.pending && <p className="muted small">Inget substantiv hittades.</p>}
      <ul className="stack-sm" style={{ listStyle: 'none', margin: 0, padding: 0 }} aria-label="Genus">
        {nouns.map(({ entry, hit }) => {
          const inf = entry.inflection as Extract<Inflection, { kind: 'noun' }>;
          return (
            <li key={entry.id}>
              <a className="card tool-result" href={href({ name: 'dictionary', entryId: entry.id })} style={{ textDecoration: 'none', color: 'inherit' }}>
                <span className="gender-big" lang="sv"><span className="gender-word">{inf.gender}</span>{inf.indefSg}</span>
                <span className="small" lang="sv">{nounLine(inf)}</span>
                <Ja text={glossOf(entry, hit)} className="small ja-gloss" />
              </a>
            </li>
          );
        })}
      </ul>
    </>
  );
}

function formsOf(inf: Inflection | undefined): string {
  if (!inf) return '';
  if (inf.kind === 'noun') return nounLine(inf);
  if (inf.kind === 'verb') return [inf.infinitive, inf.present, inf.past, inf.supine].join(' – ');
  if (inf.kind === 'adjective') return [inf.common, inf.neuter, inf.plural, inf.comparative, inf.superlative].filter(Boolean).join(' – ');
  return '';
}

function Picker({ label, value, onPick }: { label: string; value: LexEntry | null; onPick: (e: LexEntry | null) => void }) {
  const [q, setQ] = useState('');
  const hits = useQuickSearch(q, 20);
  const found = hitEntries(hits).slice(0, 5);
  if (value) {
    return (
      <div className="card compare-col">
        <span className="xsmall muted">{label}</span>
        <strong lang="sv" style={{ fontSize: '1.2rem' }}>{value.lemma}</strong>
        <span className="xsmall muted">{posSv(value.pos)}</span>
        <Ja text={value.senses[0]?.ja ?? ''} className="small ja-gloss" />
        {formsOf(value.inflection) && <span className="xsmall" lang="sv">{formsOf(value.inflection)}</span>}
        <span className="row" style={{ gap: 6 }}>
          <button type="button" className="btn ghost small" onClick={() => open(value.id)}>Öppna</button>
          <button type="button" className="btn ghost small" onClick={() => { onPick(null); setQ(''); }}>Byt</button>
        </span>
      </div>
    );
  }
  return (
    <div className="compare-pick">
      <input className="input search" type="search" placeholder={label} value={q} onChange={(e) => setQ(e.target.value)} aria-label={label} autoCapitalize="off" autoCorrect="off" spellCheck={false} />
      {found.length > 0 && (
        <ul className="list card" style={{ padding: '0 10px' }}>
          {found.map(({ entry }) => (
            <li key={entry.id}><button type="button" className="list-item" onClick={() => onPick(entry)}><span className="grow"><strong lang="sv">{entry.lemma}</strong><br /><Ja text={entry.senses[0]?.ja ?? ''} className="xsmall ja-gloss" /></span></button></li>
          ))}
        </ul>
      )}
    </div>
  );
}

function CompareTool() {
  const repo = getContent();
  const [a, setA] = useKeptEntry('a');
  const [b, setB] = useKeptEntry('b');
  // A written comparison that holds a sense of each word, when there is one.
  const cmp = useMemo(() => {
    if (!a || !b) return undefined;
    const bs = new Set(b.senses.map((s) => s.id));
    for (const s of a.senses) {
      const hit = repo.comparisonsForSense(s.id).find((c) => c.items.some((it) => bs.has(it.senseId)));
      if (hit) return hit;
    }
    return undefined;
  }, [a, b, repo]);
  return (
    <>
      <p className="small muted" style={{ margin: 0 }}>Välj två ord som liknar varandra, till exempel <em>arg</em> och <em>irriterad</em>, och se dem bredvid varandra.</p>
      <div className="compare-grid">
        <Picker label="Första ordet" value={a} onPick={setA} />
        <Picker label="Andra ordet" value={b} onPick={setB} />
      </div>
      {cmp && <ComparisonView cmp={cmp} onOpenSense={(sid) => { const r = repo.getLex(sid); if (r) open(r.entry.id); }} />}
      {a && b && !cmp && <p className="xsmall muted" style={{ margin: 0 }}>Det finns ingen skriven jämförelse av just de här två orden. Öppna orden för fler exempel.</p>}
    </>
  );
}

/** Phrases shown at a time. */
const PHRASE_PAGE = 60;
function PhrasesTool() {
  const repo = getContent();
  const [q, setQ] = useKept('phrases');
  const [shown, setShown] = useState(PHRASE_PAGE);
  const all = useMemo(() => repo.lexicon.filter((e) => e.pos === 'phrase').sort((x, y) => x.lemma.localeCompare(y.lemma, 'sv')), [repo]);
  const needle = q.trim().toLowerCase();
  const list = needle ? all.filter((e) => e.lemma.toLowerCase().includes(needle) || e.senses.some((s) => s.ja.includes(q.trim()))) : all;
  return (
    <>
      <p className="small muted" style={{ margin: 0 }}>{all.length.toLocaleString('sv-SE')} uttryck och fasta fraser. Skriv ett ord, till exempel <em>hand</em>, för att se fraserna med det.</p>
      <SearchBox value={q} onChange={(v) => { setQ(v); setShown(PHRASE_PAGE); }} placeholder="Ett ord i frasen" label="Sök bland fraserna" />
      <div className="section-title">{list.length.toLocaleString('sv-SE')} fraser</div>
      {list.length > 0 && <ul className="list card" style={{ padding: '0 16px' }}>{list.slice(0, shown).map((e) => <EntryRow key={e.id} entry={e} />)}</ul>}
      {shown < list.length && <button className="btn secondary block" onClick={() => setShown((n) => n + PHRASE_PAGE)}>Visa fler ({list.length - shown} kvar)</button>}
    </>
  );
}

/** For tests: forget what the tools hold. */
export function resetDictTools(): void { Object.assign(kept, { inflect: '', gender: '', phrases: '', a: null, b: null }); }

export function DictToolScreen({ tool }: { tool: DictTool }) {
  const info = TOOL_INFO[tool];
  return (
    <div className="stack">
      <PageHeader title={info.title} onBack={() => goBack({ name: 'dictionary' })} backLabel="Tillbaka till ordboken" />
      {tool === 'inflect' && <InflectTool />}
      {tool === 'gender' && <GenderTool />}
      {tool === 'compare' && <CompareTool />}
      {tool === 'phrases' && <PhrasesTool />}
    </div>
  );
}
