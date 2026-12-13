/**
 * Content quality validator (developer tool).
 * Run with `npm run validate:content`. Returns human-readable issues; an
 * empty list means the content passes all automatic checks. Automatic checks
 * do NOT replace human review of translations and facts.
 */
import { checkFurigana } from './furigana';
import { entryOccursIn } from './morphology';
import { allWordImages, imageFor } from './images';
import { allPlannedVisuals, plannedVisual, textWordProblem } from './visualPlan';
import type { ContentRepository } from './repository';
import { needsExplanation } from './schema';

export type ContentIssue = { where: string; message: string };

/**
 * Product owner's rule (0.29, kvalitetsplanen A5): every module word has a picture, an animation or a
 * symbol. A word whose picture failed two test rounds is not left empty: its plan row gets
 * `status: "manual"` and it waits in the manual track (`npm run audit:content -- --backlog`). The plan is
 * the only place that records this – there are no hard-coded exception lists.
 */
export function visualMissingAllowed(senseId: string): boolean {
  return plannedVisual(senseId)?.status === 'manual';
}

export function validateContent(repo: ContentRepository): ContentIssue[] {
  const issues: ContentIssue[] = [];
  const add = (where: string, message: string) => issues.push({ where, message });
  const ja = (where: string, text: string | undefined) => {
    if (text === undefined) return;
    for (const i of checkFurigana(text)) add(where, i.message);
  };

  // Unique ids
  const seen = new Set<string>();
  const unique = (id: string, where: string) => { if (seen.has(id)) add(where, `Dubblett-ID ${id}`); seen.add(id); };

  for (const e of repo.entries) {
    unique(e.id, e.id);
    const infl = e.inflection;
    if (infl.kind === 'noun' && infl.indefSg !== e.lemma) add(e.id, 'indefSg måste vara lika med uppslagsordet');
    if (infl.kind === 'verb') {
      if (infl.infinitive !== e.lemma) add(e.id, 'infinitive måste vara lika med uppslagsordet');
      if (infl.particle)
        for (const f of [infl.infinitive, infl.present, infl.past, infl.supine, infl.imperative])
          if (!f.endsWith(` ${infl.particle}`)) add(e.id, `Partikelverbsformen "${f}" slutar inte på partikeln`);
    }
    if (infl.kind === 'adjective' && infl.common !== e.lemma) add(e.id, 'common måste vara lika med uppslagsordet');
    if (e.pos !== infl.kind && infl.kind !== 'none') add(e.id, `Ordklass ${e.pos} matchar inte böjningstyp ${infl.kind}`);
    // Kvalitetsplanen A6: display order, sense inventory and per-sense inflection
    const orders = e.senses.map((s) => s.order).filter((o): o is number => o !== undefined);
    if (new Set(orders).size !== orders.length) add(e.id, 'Två betydelser har samma order');
    if (e.senseInventory?.coreSense && !e.senses.some((s) => s.id === e.senseInventory!.coreSense)) add(e.id, `senseInventory.coreSense ${e.senseInventory.coreSense} är inte en betydelse i posten`);
    for (const s of e.senses) if (s.inflection && s.inflection.kind !== 'none' && s.inflection.kind !== e.pos) add(s.id, `Betydelsens böjning (${s.inflection.kind}) matchar inte ordklassen ${e.pos}`);
    for (const s of e.senses) {
      unique(s.id, s.id);
      if (!s.id.startsWith(`s.${e.id.slice(2)}.`)) add(s.id, `Betydelse-ID ska börja med s.${e.id.slice(2)}.`);
      ja(`${s.id}.ja`, s.ja);
      // The Japanese gloss and definition are recall prompts: the Swedish answer must not appear in them (0.5).
      for (const [k, t] of [['ja', s.ja], ['defJa', s.defJa]] as const)
        if (entryOccursIn(t, e)) add(`${s.id}.${k}`, 'Den japanska texten innehåller det svenska ordet (svaret syns i frågan) – flytta konstruktionen till usageNote');
      ja(`${s.id}.defJa`, s.defJa);
      s.examples.forEach((x, i) => ja(`${s.id}.examples[${i}]`, x.ja));
      ja(`${s.id}.usageNote`, s.usageNote?.ja);
      ja(`${s.id}.explanation`, s.explanation?.ja);
      if (s.explanation) {
        if (s.explanation.sv.trim() === s.defSv.trim()) add(`${s.id}.explanation`, 'Förklaringen får inte bara upprepa definitionen');
        if (s.explanation.sv.length < 60) add(`${s.id}.explanation`, 'Förklaringen är för kort – förklara vad ordet betyder i praktiken och när det används');
      }
      for (const r of s.synonyms ?? []) {
        if (!repo.getSense(r.senseId)) add(s.id, `Synonym pekar på okänd betydelse ${r.senseId}`);
        ja(`${s.id}.synonyms`, r.noteJa);
      }
      for (const g of s.grammarNotes ?? []) if (!repo.getGrammarNote(g)) add(s.id, `Okänd grammatiknotering ${g}`);
      // "reviewed" is a human statement: it needs who and when. AI tools never set it.
      if (s.quality.status === 'reviewed' && (!s.quality.reviewer || !s.quality.date)) add(s.id, 'Status reviewed kräver reviewer och date (mänsklig granskning)');
    }
  }

  for (const n of repo.grammarNotes) {
    unique(n.id, n.id);
    ja(n.id, n.titleJa); ja(n.id, n.bodyJa);
    n.examples.forEach((x) => ja(n.id, x.ja));
  }
  for (const c of repo.comparisons) {
    unique(c.id, c.id);
    ja(c.id, c.titleJa); ja(c.id, c.summaryJa);
    for (const it of c.items) {
      if (!repo.getSense(it.senseId)) add(c.id, `Okänd betydelse ${it.senseId}`);
      ja(c.id, it.noteJa);
    }
  }
  for (const c of repo.categories) {
    unique(c.id, c.id);
    ja(c.id, c.nameJa);
    if (c.parentId && !repo.getCategory(c.parentId)) add(c.id, `Okänd förälder ${c.parentId}`);
    if (repo.categoryPath(c.id).length >= 20) add(c.id, 'Kategorihierarkin innehåller en cykel');
  }
  for (const m of repo.modules) {
    unique(m.id, m.id);
    ja(m.id, m.titleJa); ja(m.id, m.descriptionJa);
    // Legacy c.* category or (0.4) a catalog category ID; the catalog placement itself is checked by catalog:validate.
    if (!repo.getCategory(m.categoryId) && !/^R\d{2}(-A\d{2}(-T\d{2})?)?$/.test(m.categoryId)) add(m.id, `Okänd kategori ${m.categoryId}`);
    for (const p of [...m.prerequisites, ...m.related]) if (!repo.getModule(p)) add(m.id, `Okänd modul ${p}`);
    const senseIds = new Set<string>();
    const body = repo.getLoadedModuleBody(m.id);
    if (!body) { add(m.id, 'Lektionskroppen är inte laddad (validera med toolingRepository())'); continue; }
    const fullText = body.reading.paragraphs.join('\n');
    for (const w of m.words) {
      if (senseIds.has(w.senseId)) add(m.id, `Målordet ${w.senseId} förekommer två gånger`);
      senseIds.add(w.senseId);
      const ref = repo.getSense(w.senseId);
      if (!ref) { add(m.id, `Okänd betydelse ${w.senseId}`); continue; }
      if (needsExplanation(ref.entry.level) && !ref.sense.explanation)
        add(m.id, `"${ref.entry.lemma}" (${ref.entry.level}) är svårt för en genomsnittlig elev i årskurs 9 och behöver en förklaring (explanation) på ${w.senseId}`);
      if (!entryOccursIn(fullText, ref.entry)) add(m.id, `Målordet "${ref.entry.lemma}" saknas i lästexten (ingen känd böjningsform hittades)`);
    }
    for (const q of body.reading.questions) {
      if (q.kind === 'choice' && q.correctIndex >= q.options.length) add(`${m.id}.${q.id}`, 'correctIndex utanför alternativen');
      ja(`${m.id}.${q.id}`, q.explanationJa);
    }
  }
  for (const p of repo.placementItems) {
    unique(p.id, p.id);
    ja(p.id, p.promptJa);
    p.options?.forEach((o) => ja(p.id, o));
    if (p.kind === 'meaning' && !(p.options ?? []).includes(p.answers[0]!)) add(p.id, 'Rätt svar saknas bland alternativen');
  }
  // Word images (0.6)
  const imageSeen = new Set<string>();
  for (const img of allWordImages()) {
    const w = `bild ${img.senseId}`;
    if (imageSeen.has(img.senseId)) add(w, 'Betydelsen har flera bilder');
    imageSeen.add(img.senseId);
    if (!repo.getSense(img.senseId)) add(w, 'Okänd betydelse');
    for (const c of img.confusableWith ?? []) if (!repo.getSense(c)) add(w, `confusableWith pekar på okänd betydelse ${c}`);
    if (img.symbol && img.quiz) add(w, 'En symbolbild får inte användas i bildövningar (quiz)');
    if (img.kind === 'animation' && img.quiz && plannedVisual(img.senseId)?.kind === 'symbol') add(w, 'En symbolisk scen (glosa) får inte användas i bildövningar (quiz)');
  }
  // Visual plan (0.12): every module word has a planned kind; every row points at a known sense
  for (const m of repo.modules) for (const wd of m.words) if (!plannedVisual(wd.senseId)) add(`${m.id} › ${wd.senseId}`, 'Visualiseringsplan saknas – kör npm run visuals:plan');
  for (const id of Object.keys(allPlannedVisuals())) if (!repo.getSense(id)) add(`visualiseringsplan ${id}`, 'Okänd betydelse');
  // Every module word has a visualisation (0.29, product owner's rule)
  for (const m of repo.modules) for (const wd of m.words) {
    const p = plannedVisual(wd.senseId);
    if (p?.kind === 'none') add(`${m.id} › ${wd.senseId}`, 'Planen säger "ingen bild" – ett modulord får aldrig sakna visualisering (sätt status "manual" om två omgångar underkänts)');
    if (p?.kind === 'text') {
      const ref = repo.getSense(wd.senseId);
      const why = ref ? textWordProblem(ref.entry.pos, ref.sense) : undefined;
      if (why) add(`${m.id} › ${wd.senseId}`, `Planen säger textord, men ${why}`);
      if (imageFor(wd.senseId)) add(`${m.id} › ${wd.senseId}`, 'Ett textord har ingen bild – ta bort bilden eller ändra planen');
      continue;
    }
    if (imageFor(wd.senseId)) {
      if (p?.status === 'manual') add(`${m.id} › ${wd.senseId}`, 'Ordet har fått en bild – ta bort status "manual" i planen');
      continue;
    }
    if (!visualMissingAllowed(wd.senseId)) add(`${m.id} › ${wd.senseId}`, 'Ordet saknar bild, animation eller symbol – varje modulord ska ha en visualisering (efter två underkända omgångar: status "manual" i planen)');
  }
  for (const [id, p] of Object.entries(allPlannedVisuals())) {
    if (p.status === 'manual' && repo.modulesForSense(id).length === 0) add(`visualiseringsplan ${id}`, 'Status "manual" gäller bara modulord');
  }

  return issues;
}
