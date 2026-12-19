/**
 * Word introduction in step 1 – one part at a time (1.0, etapp 5; beslutat 2 december).
 * The picture and the word stay at the top; the part below is replaced with Nästa, dots show how
 * many parts are left, and the button sits in the frame's foot. At most five parts:
 *   1. betydelse (Swedish definition, Japanese definition for concept words),
 *   2. exempel (the first two example sentences, read aloud when the part appears),
 *   3. förklaring (explanation and usage note, if the word has them),
 *   4. mer om ordet (forms, other senses, grammar notes and comparisons, if any).
 * For words well below the learner's level, meaning and examples share one part.
 * The word is read aloud when it appears, and the examples when their part appears – always in the
 * same task as the tap that led there, because iPhone only speaks in response to a tap.
 * "Jag kan redan det här ordet" sits in a pull-out menu at the edge, not next to Nästa (japanska appen 0.15).
 *
 * 1.4.3 (produktägarens önskemål 11 december): never scroll. From the second part on the head shrinks to one
 * row (small picture beside the word); "Mer om ordet" is split into its own parts (Böjning, Andra betydelser,
 * Jämför med); "Fel uttal?" moved to the edge menu. Every part is made of blocks, and after a part is laid out
 * it is measured: if the frame would scroll, the last block moves to a page of its own (`useFitPage`).
 */
import { spokenLemma } from '../../content/genus';
import { InflectionTable } from '../components/InflectionTable';
import { useEffect, useLayoutEffect, useMemo, useRef, useState, type ReactNode } from 'react';
import { getContent } from '../../content/repository';
import { inflectionForms } from '../../content/morphology';
import { getSpeech } from '../../audio/speech';
import { fx } from '../../feedback/fx';
import { posSv } from '../../learning/exercises/generate';
import { useSettings } from '../app/hooks';
import { Ja } from '../components/Ja';
import { PronunciationDialog } from '../components/Pronunciation';
import { useSpeechReady } from '../session/useSpeechReady';
import { usePronunciation } from '../../audio/pronunciation';
import { reduced } from '../../feedback/fx';
import { SpeakButton } from '../components/SpeakButton';
import { ComparisonHead, ComparisonItem } from '../dictionary/ComparisonView';
import { SvText } from '../components/SvText';
import { linksFrom, wordCount, type SenseLinks } from '../../dictionary/segmentText';
import { otherSenseBlocks } from './OtherSenses';
import { PhotoCredit, WordImage } from '../components/WordImage';
import { imageFor } from '../../content/images';
import { fitWord } from '../components/fitWord';
import { compoundParts } from '../../content/compounds';
import { CompoundLine } from '../dictionary/EntryView';
import { useDictionarySheet } from '../dictionary/DictionarySheet';
import { EdgeDrawer, type DrawerItem } from '../session/EdgeDrawer';
import { ReportSheet } from '../components/ReportSheet';
import { FrameFoot } from '../session/SessionFrame';
import { getNoListen } from '../session/listening';
import { useEnterToContinue } from './AnswerBox';

/** One unit of a part that is never split; `speak` is read aloud when the block is shown. */
type Block = { key: string; node: ReactNode; speak?: string[] };
type Part = { key: string; label: string; blocks: Block[] };

/** The frame scrolls: the content is taller than the space between head and button. */
export const overflows = (el: HTMLElement | null) => !!el && el.scrollHeight > el.clientHeight + 1;

/**
 * How many blocks, from `offset`, fit on the screen. Starts with all, and after each layout (before the
 * browser paints) takes one away while the frame would scroll. A single block always stays, even if it is
 * too tall: then the head shrinks (`onTooTall`, true if it did), and after that the text, in up to three steps.
 */
function useFitPage(total: number, offset: number, resetKey: string, body: () => HTMLElement | null, onTooTall: () => boolean) {
  const [fit, setFit] = useState({ cut: total - offset, shrink: 0 });
  const key = `${resetKey}|${offset}|${total}`;
  const last = useRef(key);
  let { cut, shrink } = fit;
  if (last.current !== key) {
    last.current = key;
    cut = total - offset;
    shrink = 0;
    if (fit.cut !== cut || fit.shrink !== 0) setFit({ cut, shrink });
  }
  // Pictures, fonts and furigana can change the height after the first layout: check again when they do.
  // A late font can also make the page shorter than when a block was moved away: if the free space is now as
  // large as that block was, it is tried once more (once per page, so nothing can flicker back and forth).
  const [, setTick] = useState(0);
  const moved = useRef({ key, height: 0, retried: false });
  if (moved.current.key !== key) moved.current = { key, height: 0, retried: false };
  useEffect(() => {
    const el = body();
    if (!el || typeof ResizeObserver === 'undefined') return;
    // 1.20.4: the observer's first report only repeats what the layout effect below has just measured. Acting on
    // it laid the page out and rendered it once more after every tap on Nästa, before the new part was drawn.
    let first = true;
    const ro = new ResizeObserver(() => {
      // 1.20.5: unless the page scrolls. A picture or a speaker button that arrives between the layout effect and
      // this first report has already made the page taller, and nothing else reports it (found by e2e:wordcards
      // when the card stopped being rendered a second time for the settings).
      if (first) { first = false; if (overflows(el)) setTick((t) => t + 1); return; }
      if (overflows(el)) { setTick((t) => t + 1); return; }
      const m = moved.current;
      if (!m.height || m.retried) return;
      const content = [...el.children].reduce((h, c) => h + (c as HTMLElement).offsetHeight, 0);
      if (el.clientHeight - content < m.height) return;
      m.retried = true;
      setFit((f) => (f.cut >= total - offset ? f : { cut: f.cut + 1, shrink: 0 }));
    });
    for (const c of el.children) ro.observe(c);
    ro.observe(el);
    return () => ro.disconnect();
  }, [key]); // eslint-disable-line react-hooks/exhaustive-deps
  useLayoutEffect(() => {
    const el = body();
    if (!overflows(el)) return;
    if (cut > 1) {
      const blocks = el!.querySelectorAll<HTMLElement>('.intro-block');
      moved.current.height = blocks[blocks.length - 1]?.offsetHeight ?? 0;
      setFit({ cut: cut - 1, shrink: 0 });
    }
    // One block that is still too tall: first the small head, then up to three steps of smaller text.
    else if (!onTooTall() && shrink < SHRINK.length - 1) setFit({ cut, shrink: shrink + 1 });
  });
  return { count: Math.max(1, Math.min(cut, total - offset)), zoom: SHRINK[shrink]! };
}

/** The zoom steps for a single block that does not fit (`zoom` scales text and tables alike). */
const SHRINK = [1, 0.9, 0.8, 0.72, 0.66];

/**
 * 1.5 (produktägarens önskemål 11 december, 1.4.4 punkt 1): Swedish and Japanese are always on the same page.
 * A long text is cut at sentence boundaries into pairs (Swedish sentences with their Japanese counterparts),
 * so each page still holds both languages. A text with a single sentence in either language stays whole and
 * shrinks instead. Exported for tests.
 */
export const PAIR_SPLIT_CHARS = 420;
const plain = (ja: string) => ja.replace(/\{([^|}]+)\|[^}]+\}/g, '$1');
export function sentencePairs(sv: string, ja: string): { sv: string; ja: string }[] {
  if (sv.length + plain(ja).length * 1.6 <= PAIR_SPLIT_CHARS) return [{ sv, ja }];
  const svS = sv.match(/[^.!?]+[.!?]+["”»)]*\s*|[^.!?]+$/g)?.map((x) => x.trim()).filter(Boolean) ?? [sv];
  const jaS = ja.match(/[^。！？]+[。！？]+[」』）]*|[^。！？]+$/g)?.map((x) => x.trim()).filter(Boolean) ?? [ja];
  if (svS.length < 2 || jaS.length < 2) return [{ sv, ja }];
  // Cut where the Swedish length is closest to the middle. With as many sentences in both languages the
  // Japanese is cut after the same sentence; otherwise at the same share of its length, which keeps each
  // half on the same topic (both texts explain the word in the same order).
  const cutAt = (parts: string[], share: number) => {
    const total = parts.reduce((n, x) => n + x.length, 0);
    let acc = 0, cut = 1, best = Infinity;
    for (let i = 1; i < parts.length; i++) {
      acc += parts[i - 1]!.length;
      if (Math.abs(total * share - acc) < best) { best = Math.abs(total * share - acc); cut = i; }
    }
    return { cut, share: acc && total ? parts.slice(0, cut).reduce((n, x) => n + x.length, 0) / total : share };
  };
  const svCut = cutAt(svS, 0.5);
  const jaCut = svS.length === jaS.length ? svCut.cut : cutAt(jaS, svCut.share).cut;
  return [
    { sv: svS.slice(0, svCut.cut).join(' '), ja: jaS.slice(0, jaCut).join('') },
    { sv: svS.slice(svCut.cut).join(' '), ja: jaS.slice(jaCut).join('') },
  ];
}

export function WordIntro({ senseId, compact, onNext, onKnown, onExclude }: { senseId: string; compact: boolean; onNext: () => void; onKnown?: () => void; onExclude?: () => void }) {
  const repo = getContent();
  const ref = repo.getSense(senseId);
  const settings = useSettings();
  const [step, setStep] = useState(0);
  const [offset, setOffset] = useState(0);
  // 0 = big picture, 1 = smaller picture (small phones), 2 = one row. Raised when the first part does not fit.
  const [headLevel, setHeadLevel] = useState(0);
  const [sayOpen, setSayOpen] = useState(false);
  const [reportOpen, setReportOpen] = useState(false);
  const speechReady = useSpeechReady();
  const custom = usePronunciation(ref?.entry.lemma ?? '');
  const dict = useDictionarySheet();
  // 1.5 (P8): the parts of a compound word, as links to the dictionary.
  const compound = ref ? compoundParts(ref.entry, getContent().lexicon) : null;
  const root = useRef<HTMLDivElement>(null);

  const parts = useMemo<Part[]>(() => {
    if (!ref) return [];
    const { entry, sense } = ref;
    const forms = inflectionForms(sense.inflection ?? entry.inflection);
    const cmp = repo.comparisonsForSense(senseId)[0];
    const examples = sense.examples.slice(0, 2);
    const meaning: Block = {
      key: 'def',
      node: (
        <div className="stack-sm">
          <p style={{ margin: 0 }}><SvText text={sense.defSv} exclude={[entry.id]} links={sense.senseLinks?.def} /></p>
          {/* 1.5: the Japanese definition is always shown under the Swedish one. */}
          <Ja text={sense.defJa} as="p" className="ja-word" />
        </div>
      ),
    };
    const exampleBlocks: Block[] = examples.map((x, i) => ({
      key: `ex${i}`,
      speak: [x.sv],
      node: (
        <div className="intro-example">
          <div className="row"><span className="grow"><SvText text={x.sv} exclude={[entry.id]} links={sense.senseLinks?.[`ex${i}`]} /></span><SpeakButton text={x.sv} label="Lyssna på meningen" /></div>
          <Ja text={x.ja} as="div" className="ja-word ja-example" />
        </div>
      ),
    }));
    const out: Part[] = [];
    if (compact) out.push({ key: 'meaning', label: 'Betydelse och exempel', blocks: [meaning, ...exampleBlocks] });
    else {
      out.push({ key: 'meaning', label: 'Betydelse', blocks: [meaning] });
      if (exampleBlocks.length) out.push({ key: 'examples', label: 'Exempel', blocks: exampleBlocks });
    }
    // 1.5: one block per text with the Swedish on top and the Japanese right under it, so the page break can
    // never separate them (1.4.3 had them as separate blocks). Long texts become sentence pairs.
    const pairBlocks = (key: string, tint: string, text: { sv: string; ja: string }, links: SenseLinks | undefined, head?: ReactNode): Block[] => {
      const pairs = sentencePairs(text.sv, text.ja);
      // 1.17 del 4: the notes count words from the start of the whole text, so the second half starts later.
      const offsets = pairs.map((_, i) => pairs.slice(0, i).reduce((n, p) => n + wordCount(p.sv), 0));
      return pairs.map((pair, i) => ({
        key: `${key}-${i}`,
        node: (
          <div className={`card ${tint} small stack-sm lang-pair`} style={{ boxShadow: 'none' }} data-testid={`word-${key}`}>
            {head && <div className="xsmall muted" style={{ fontWeight: 800 }}>{head}{pairs.length > 1 ? ` (${i + 1}/${pairs.length})` : ''}</div>}
            <div lang="sv"><SvText text={pair.sv} exclude={[entry.id]} links={linksFrom(links, offsets[i]!)} /></div>
            <Ja text={pair.ja} as="div" className="ja-word" />
          </div>
        ),
      }));
    };
    const explanation: Block[] = [];
    if (sense.explanation) explanation.push(...pairBlocks('explanation', 'tint-primary', sense.explanation, sense.senseLinks?.expl, <>Förklaring · <Ja text="{詳|くわ}しい{説明|せつめい}" /></>));
    if (sense.usageNote) explanation.push(...pairBlocks('usage', 'tint-warning', sense.usageNote, sense.senseLinks?.use));
    if (explanation.length) out.push({ key: 'explanation', label: 'Förklaring', blocks: explanation });
    // 1.4.3: what used to be one long "Mer om ordet" is three parts of its own.
    if (forms.length > 1) out.push({ key: 'forms', label: 'Böjning', blocks: [{ key: 'forms', node: <InflectionTable inflection={sense.inflection ?? entry.inflection} senseId={senseId} /> }] });
    if (entry.senses.length > 1) out.push({ key: 'senses', label: 'Andra betydelser', blocks: otherSenseBlocks(entry, senseId) });
    // 1.14: the summary and each compared word are blocks of their own, so a long comparison (four words, as
    // cmp.arg) moves on to a second page instead of making the card scroll.
    if (cmp) out.push({ key: 'compare', label: 'Jämför med', blocks: [
      { key: 'compare', node: <div className="stack-sm" data-testid="word-compare"><ComparisonHead cmp={cmp} /></div> },
      ...cmp.items.map((it) => ({ key: `compare-${it.senseId}`, node: <div className="compare-item"><ComparisonItem item={it} highlight={senseId} /></div> })),
    ] });
    return out;
  }, [ref, repo, senseId, compact]);

  const part = parts[step];
  const smallHead = step > 0 || offset > 0 || headLevel >= 2;
  const body = () => root.current?.closest<HTMLElement>('.frame-body') ?? null;
  const { count, zoom } = useFitPage(part?.blocks.length ?? 0, offset, `${senseId}|${step}|${smallHead}|${headLevel}`, body, () => {
    if (smallHead) return false;
    setHeadLevel(headLevel + 1);
    return true;
  });
  const shown = part?.blocks.slice(offset, offset + count) ?? [];
  const morePages = !!part && offset + count < part.blocks.length;
  const last = step >= parts.length - 1 && !morePages;

  const speakBlocks = (blocks: Block[], withWord: boolean) => {
    if (getNoListen() || !ref) return;
    const texts = [...(withWord ? [spokenLemma(ref.entry)] : []), ...blocks.flatMap((b) => b.speak ?? [])];
    if (texts.length) getSpeech().speakAll(texts, { rate: settings.ttsRate, gapMs: 1500 });
  };

  // The word is read when it appears (the tap that showed the card is still the current task). The first part's
  // examples are read too; if they end up on a page of their own they are simply read once more there.
  useLayoutEffect(() => { speakBlocks(parts[0]?.blocks ?? [], true); return () => getSpeech().stop(); }, [senseId]); // eslint-disable-line react-hooks/exhaustive-deps

  const next = () => {
    if (last) { getSpeech().stop(); onNext(); return; }
    fx.reveal();
    if (morePages) {
      setOffset(offset + count);
      speakBlocks(part!.blocks.slice(offset + count), false);
      return;
    }
    setStep(step + 1);
    setOffset(0);
    speakBlocks(parts[step + 1]?.blocks ?? [], false);
  };
  useEnterToContinue(next);

  if (!ref) return <><p className="muted">Ordet kunde inte visas.</p><FrameFoot><button className="btn block" onClick={onNext}>Fortsätt</button></FrameFoot></>;
  const { entry, sense } = ref;
  const infl = entry.inflection;
  const hasImage = !!imageFor(senseId);
  const drawer: DrawerItem[] = [
    ...(onKnown ? [{ key: 'known', title: 'Jag kan redan det här ordet', note: 'Hoppar över övningarna för ordet. Det repeteras som vanligt. Går att ångra.', icon: 'check' as const, tone: 'good' as const, onSelect: onKnown }] : []),
    ...(onExclude ? [{ key: 'exclude', title: 'Studera inte det här ordet', note: 'Ordet hoppas över och kommer inte i repetitionen. Ångra under Inställningar.', icon: 'hide' as const, onSelect: onExclude }] : []),
    ...(speechReady ? [{ key: 'say', title: custom ? 'Eget uttal' : 'Fel uttal?', note: `Rätta hur ”${entry.lemma}” läses upp.`, icon: 'speaker' as const, onSelect: () => setSayOpen(true) }] : []),
    { key: 'report', title: 'Rapportera fel', note: 'Fel översättning, läsning, exempel eller bild.', icon: 'flag' as const, onSelect: () => setReportOpen(true) },
  ];
  return (
    <div className={`intro${smallHead ? ' small-head' : ''}${smallHead && !reduced() ? ' shrink' : ''}`} ref={root}>
      <div className="intro-head">
      <div className="intro-top">
        <span className="intro-tag">Nytt ord · <Ja text="{新|あたら}しい{言葉|ことば}" className="xsmall" /></span>
        {parts.length > 1 && (
          <span className="intro-dots" aria-label={`Del ${step + 1} av ${parts.length}`}>
            {parts.map((p, i) => <i key={p.key} className={i <= step ? 'on' : ''} />)}
          </span>
        )}
      </div>
      <div className="intro-card">
        {hasImage && !smallHead && <div className="intro-picture"><WordImage senseId={senseId} size={headLevel ? 120 : 200} label={entry.lemma} mode="intro" /><PhotoCredit senseId={senseId} /></div>}
        <div className="row">
          {hasImage && smallHead && <div className="intro-thumb"><WordImage senseId={senseId} size={64} label={entry.lemma} mode="still" /></div>}
          <div className="grow fit-box">
            <div className="prompt-word fit-word" lang="sv" {...fitWord(entry.lemma)}>{infl.kind === 'noun' && <span className="muted" style={{ fontWeight: 400 }}>{infl.gender} </span>}{entry.lemma}</div>
            {smallHead
              ? <Ja text={sense.ja} className="prompt-ja small-ja" as="div" />
              : <div className="small muted">{posSv(entry.pos)}{infl.kind === 'verb' && infl.particle ? ' · partikelverb' : ''}</div>}
          </div>
          <SpeakButton text={spokenLemma(entry)} />
        </div>
        {!smallHead && <Ja text={sense.ja} className="prompt-ja" as="div" />}
        {!smallHead && entry.senses.length > 1 && sense.labelSv && <div className="xsmall muted">Betydelse {entry.senses.findIndex((x) => x.id === senseId) + 1} av {entry.senses.length}: {sense.labelSv}</div>}
        {compound && <CompoundLine parts={compound} onOpen={(entryId) => dict.open({ entryId })} />}
      </div>
      </div>
      {part && (
        <section className="intro-part card" key={`${part.key}|${offset}`} aria-label={part.label} style={zoom < 1 ? { zoom } : undefined}>
          <div className="xsmall muted intro-part-label">{part.label}</div>
          <div className="stack-sm">
            {shown.map((b) => <div key={b.key} className="intro-block">{b.node}</div>)}
          </div>
        </section>
      )}
      <FrameFoot>
        <button className="btn block" onClick={next}>{last ? 'Öva på ordet' : 'Nästa'}</button>
      </FrameFoot>
      {drawer.length > 0 && <EdgeDrawer label="Fler val för ordet" items={drawer} />}
      {sayOpen && <PronunciationDialog word={entry.lemma} onClose={() => setSayOpen(false)} />}
      {reportOpen && <ReportSheet senseId={senseId} word={entry.lemma} onClose={() => setReportOpen(false)} />}
    </div>
  );
}
