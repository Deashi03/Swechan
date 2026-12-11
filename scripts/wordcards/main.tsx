/**
 * 1.4.3: test page for the word card (only served by the dev server, never built). `npm run e2e:wordcards`
 * opens it in phone sizes and checks that no part of any word card scrolls. `window.__wordcards.ids` lists the
 * senses to check: the 60 with the most content (forms, several senses, a comparison, explanations, long
 * examples) plus every 100th of the rest, so that ordinary words are covered too.
 */
import { createRoot } from 'react-dom/client';
import { getContent } from '../../src/content/repository';
import { inflectionForms } from '../../src/content/morphology';
import { DictionarySheetProvider } from '../../src/ui/dictionary/DictionarySheet';
import { SessionFrame } from '../../src/ui/session/SessionFrame';
import { WordIntro } from '../../src/ui/exercises/WordIntro';
import '../../src/ui/styles/global.css';
import '../../src/ui/styles/session.css';

async function main() {
  const repo = getContent();
  await repo.ensureAll();
  const weight = (id: string) => {
    const ref = repo.getSense(id)!;
    const { entry, sense } = ref;
    let w = sense.defSv.length + sense.examples.slice(0, 2).reduce((n, x) => n + x.sv.length + x.ja.length, 0);
    if (sense.explanation) w += sense.explanation.sv.length + sense.explanation.ja.length;
    if (sense.usageNote) w += sense.usageNote.sv.length + sense.usageNote.ja.length;
    w += inflectionForms(sense.inflection ?? entry.inflection).length * 20 + (entry.senses.length - 1) * 80 + entry.lemma.length * 10;
    if (repo.comparisonsForSense(id).length) w += 400;
    return w;
  };
  const all = repo.entries.flatMap((e) => e.senses.map((s) => s.id)).map((id) => ({ id, w: weight(id) })).sort((a, b) => b.w - a.w);
  const ids = [...all.slice(0, 60), ...all.slice(60).filter((_, i) => i % 100 === 0)].map((x) => x.id);
  const root = createRoot(document.getElementById('root')!);
  const show = (id: string, compact: boolean) => root.render(
    <DictionarySheetProvider>
      <SessionFrame key={`${id}|${compact}`} onExit={() => {}} progress={0.3} stepKey={id}>
        <WordIntro senseId={id} compact={compact} onNext={() => { (window as never as { __done: string }).__done = id; }} onKnown={() => {}} />
      </SessionFrame>
    </DictionarySheetProvider>,
  );
  Object.assign(window, { __wordcards: { ids, show } });
}
void main();
