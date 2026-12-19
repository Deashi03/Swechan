/**
 * Böjningsvyn (1.1). The word's forms at a glance instead of the general grammar notes that used
 * to be shown with every word: nouns as a 2×2 grid (singular/plural × indefinite/definite) with the
 * gender, verbs and adjectives as one row of forms. The ending is coloured so that the pattern shows.
 * Every form can be tapped to hear it. The general notes are still there behind "Om böjningen", for
 * whoever wants them, but never shown by themselves.
 */
import { useEffect, useLayoutEffect, useRef, type ReactNode } from 'react';
import { fx, reduced } from '../../feedback/fx';
import { getSpeech } from '../../audio/speech';
import { getContent } from '../../content/repository';
import { inflectionForms, type FormInfo } from '../../content/morphology';
import type { Inflection } from '../../content/schema';
import { useSettings } from '../app/hooks';
import { Ja } from './Ja';

/** Splits a form into the part shared with the base form and the ending ("bok|en", "spring|er"). */
export function splitEnding(form: string, base: string): [string, string] {
  let i = 0;
  const a = form.toLowerCase();
  const b = base.toLowerCase();
  while (i < a.length && i < b.length && a[i] === b[i]) i++;
  // An ending is only coloured when the form starts with most of the base form; strong verbs (springa → sprang)
  // and irregular plurals (bok → böcker) are shown whole.
  if (i === 0 || i < b.length - 1 || i === form.length) return [form, ''];
  return [form.slice(0, i), form.slice(i)];
}

function Form({ form, base, say }: { form: string; base: string; say?: string }) {
  const s = useSettings();
  const [stem, end] = splitEnding(form, base);
  return (
    <button type="button" className="infl-form" lang="sv" onClick={() => getSpeech().speak(say ?? form, { rate: s.ttsRate })} aria-label={`Lyssna: ${say ?? form}`}>
      {stem}{end && <span className="infl-end">{end}</span>}
    </button>
  );
}

function Cell({ f, base, say }: { f: FormInfo | undefined; base: string; say?: string }): ReactNode {
  if (!f) return <div className="infl-cell empty" aria-hidden>–</div>;
  return (
    <div className="infl-cell">
      <Form form={f.form} base={base} say={say} />
    </div>
  );
}

export function InflectionTable({ inflection, senseId, notes = true }: { inflection: Inflection; senseId?: string; notes?: boolean }) {
  // 1.18 (del 2, A6 + L7): the stems stand still and the endings glide into place in colour, one box at a time,
  // each with a wooden click a step higher. Once per table shown; under reduced motion they are simply there.
  const root = useRef<HTMLDivElement>(null);
  useEffect(() => {
    const ends = [...(root.current?.querySelectorAll<HTMLElement>('.infl-end') ?? [])];
    if (!ends.length || reduced()) return;
    const timers = ends.map((el, i) => {
      el.style.setProperty('--n', String(i));
      el.classList.add('glide-in');
      return setTimeout(() => fx.click(i * 2), 250 + i * 180 + 200);
    });
    return () => timers.forEach(clearTimeout);
  }, [senseId]);
  // 1.19.1: the forms are shown at full size and only made smaller when a form really does not fit its box. Before,
  // the size was guessed from the number of letters, and a long word stayed tiny even where there was room.
  // Measured before the table is shown and again when the width changes (rotation, text size, the font arriving).
  useLayoutEffect(() => {
    const el = root.current;
    const table = el?.querySelector<HTMLElement>('[role="table"]');
    if (!el || !table) return;
    const fit = () => {
      const forms = [...table.querySelectorAll<HTMLElement>('.infl-form')];
      const over = () => forms.some((f) => f.scrollWidth > f.clientWidth + 0.5 || (f.parentElement && f.parentElement.scrollWidth > f.parentElement.clientWidth + 0.5));
      const shrink = (floor: number) => {
        let scale = 1;
        table.style.removeProperty('--infl-fit');
        while (over() && scale > floor) { scale = Math.round((scale - 0.03) * 100) / 100; table.style.setProperty('--infl-fit', String(scale)); }
        return !over();
      };
      // First at a size that is still easy to read; if that is not enough (a narrow phone, a long word), the row
      // names move above their forms so the forms get the whole width, and only then smaller.
      delete table.dataset.stack;
      // A row of forms (verbs, adjectives, phrases) keeps its columns longer than the noun grid does: one column
      // for five forms makes the word card too tall for a small phone.
      if (shrink(table.classList.contains('infl-line') ? 0.62 : 0.88)) return;
      table.dataset.stack = '1';
      shrink(0.54);
    };
    fit();
    // 1.19.2: measured again only when the width has changed. The observer also reports the table's own height
    // changes (and once when it starts), and each report measured every form again while a tap waited.
    let width = el.clientWidth;
    const ro = typeof ResizeObserver !== 'undefined' ? new ResizeObserver(() => { const w = el.clientWidth; if (w === width) return; width = w; fit(); }) : null;
    ro?.observe(el);
    let live = true;
    document.fonts?.ready?.then(() => { if (live) fit(); });
    return () => { live = false; ro?.disconnect(); };
  }, [inflection]);
  const forms = inflectionForms(inflection);
  if (forms.length < 2 && inflection.kind !== 'adjective') return null;
  const by = (k: string) => forms.find((f) => f.key === k);
  const variants = 'variants' in inflection && inflection.variants ? Object.values(inflection.variants).flat() : [];
  const grammar = notes && senseId ? getContent().grammarNotesFor(senseId) : [];
  // 1.5 (U1): every cell keeps its form on one line (the article with the noun); the whole table steps down
  // together instead of breaking a form, so the columns stay equal (the measuring above).
  let body: ReactNode;
  if (inflection.kind === 'noun') {
    const base = inflection.indefSg;
    body = (
      <div className="infl-noun" role="table" aria-label="Böjning">
        <div className="infl-head" role="row">
          <span className={`infl-gender ${inflection.gender}`} role="columnheader">{inflection.gender}-ord</span>
          <span role="columnheader">obestämd<Ja text="{未知形|みちけい}" className="infl-ja" as="div" /></span>
          <span role="columnheader">bestämd<Ja text="{限定形|げんていけい}" className="infl-ja" as="div" /></span>
        </div>
        <div className="infl-row" role="row">
          <span className="infl-rowhead" role="rowheader">singular<Ja text="{単数|たんすう}" className="infl-ja" as="div" /></span>
          <div className="infl-cell">
            <span className="infl-art">{inflection.gender} </span>
            <Form form={inflection.indefSg} base={base} say={`${inflection.gender} ${inflection.indefSg}`} />
          </div>
          <Cell f={by('defSg')} base={base} />
        </div>
        {inflection.indefPl !== null && (
          <div className="infl-row" role="row">
            <span className="infl-rowhead" role="rowheader">plural<Ja text="{複数|ふくすう}" className="infl-ja" as="div" /></span>
            <Cell f={by('indefPl')} base={base} />
            <Cell f={by('defPl')} base={base} />
          </div>
        )}
        {inflection.indefPl === null && <div className="infl-note xsmall muted">Ingen plural <Ja text="（{複数形|ふくすうけい}なし）" /></div>}
      </div>
    );
  } else {
    const base = inflection.kind === 'verb' ? inflection.infinitive.replace(/a$/, '') : inflection.kind === 'adjective' ? inflection.common : '';
    const list = inflection.kind === 'verb' ? forms.filter((f) => f.key !== 'pastParticiple') : forms;
    body = (
      <div className="infl-line" role="table" aria-label="Böjning" style={{ gridTemplateColumns: `repeat(${list.length <= 3 ? list.length : 2}, minmax(0, 1fr))` }}>
        {list.map((f) => (
          <div key={f.key} className="infl-item" role="row">
            <span className="infl-label" role="rowheader">{f.labelSv}<Ja text={f.labelJa} className="infl-ja" as="div" /></span>
            <span role="cell">
              {f.key === 'supine' && <span className="infl-art">har </span>}
              <Form form={f.form} base={base} say={f.key === 'supine' ? `har ${f.form}` : undefined} />
            </span>
          </div>
        ))}
      </div>
    );
  }
  return (
    <div className="infl-view stack-sm" ref={root}>
      {body}
      {variants.length > 0 && <div className="xsmall muted" lang="sv">Även: {variants.join(', ')}</div>}
      {grammar.length > 0 && (
        <details className="infl-more">
          <summary className="xsmall">Om böjningen <Ja text="（{文法|ぶんぽう}の{説明|せつめい}）" /></summary>
          <div className="stack-sm">
            {grammar.map((n) => (
              <div key={n.id} className="small">
                <Ja text={n.titleJa} as="div" className="ja-gloss" />
                <Ja text={n.bodyJa} as="p" className="ja-word" />
              </div>
            ))}
          </div>
        </details>
      )}
    </div>
  );
}
