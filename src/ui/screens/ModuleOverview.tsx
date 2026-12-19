import { useLiveQuery } from 'dexie-react-hooks';
import { Art } from '../art/LazyArt';
import { useEffect, useState } from 'react';
import type { CatalogIndex } from '../../content/catalog/catalogIndex';
import { getLoadedCatalog, loadCatalog } from '../../content/catalog/loadCatalog';
import { isModuleOffline } from '../../content/offlineModules';

/** Catalog path of a published module (verified link or compatibility placement). */
function placementPath(catalog: CatalogIndex | null, moduleId: string) {
  if (!catalog) return [];
  const link = catalog.mapping.links.find((l) => l.moduleId === moduleId);
  if (link) { const cm = catalog.getModule(link.catalogId); return cm ? catalog.path(cm.catalogCategoryId) : []; }
  const p = catalog.mapping.compatibilityPlacements.find((x) => x.moduleId === moduleId);
  return p ? catalog.path(p.catalogCategoryId) : [];
}
import { getContent } from '../../content/repository';
import type { ModuleMeta as Module } from '../../content/schema';
import { getModuleProgress, isStepUnlocked, learnPartLabel, learnPartWaiting } from '../../modules/moduleService';
import { modulePlace } from '../../content/trackPathRuntime';
import { useToday, useTrackPath } from '../app/hooks';
import { chapterLabelSv } from '../../content/chapters';
import { getDb } from '../../storage/db';
import type { ModuleProgressRecord, StepId } from '../../storage/types';
import { goBack, href, navigate } from '../app/router';
import { Icon } from '../components/Icon';
import { Ja } from '../components/Ja';
import { useDictionarySheet } from '../dictionary/DictionarySheet';
import { PageHeader } from '../components/PageHeader';
import { toast } from '../components/Toast';
import { addToModuleQueue, getModuleQueue, removeFromModuleQueue } from '../../modules/moduleQueue';
import { MixedPanel, useMixedState } from '../home/MixedPanel';
import { OrderPanel, useOrderInfo } from '../home/OrderPanel';

/** 1.6 (etapp 2): two steps; the conversation is an optional link under them. */
const STEPS: { id: StepId; sv: string; ja: string; tint: string; desc: string }[] = [
  { id: 'learn', sv: 'Lär dig orden', ja: '{言葉|ことば}を{覚|おぼ}える', tint: 'tint-module', desc: 'Interaktiva övningar, högst tio nya ord om dagen' },
  { id: 'read', sv: 'Läs en text', ja: '{文章|ぶんしょう}を{読|よ}む', tint: 'tint-read', desc: 'Text + läsförståelse' },
];

export function moduleStatusLabel(p: ModuleProgressRecord | undefined): string {
  if (!p) return 'Ej påbörjad';
  if (p.status === 'completed') return 'Klar';
  const n = (['learn', 'read'] as const).filter((s) => p.steps[s] === 'completed').length;
  return `Pågår · ${n}/2 steg`;
}

export function ModuleCard({ m, progress }: { m: Module; progress?: ModuleProgressRecord }) {
  return (
    <a className="card clickable" href={href({ name: 'module', id: m.id })} style={{ textDecoration: 'none' }}>
      <div className="row" style={{ gap: 'var(--sp-3)', alignItems: 'flex-start' }}>
        <Art id={m.id} size={56} />
        <div className="grow">
          <div className="row between"><strong>{m.titleSv}</strong><span className="badge">{m.level}</span></div>
          <Ja text={m.titleJa} className="small muted" as="div" />
        </div>
      </div>
      <div className="row between xsmall muted" style={{ marginTop: 4 }}>
        <span>{m.words.length} ord</span>
        <span>{moduleStatusLabel(progress)}</span>
      </div>
    </a>
  );
}

/** 1.5 (Q6): put the module in "Min kö" (Kurser), so that it is recommended next. */
function QueueButton({ id }: { id: string }) {
  const queued = useLiveQuery(async () => (await getModuleQueue()).includes(id), [id]);
  if (queued === undefined) return null;
  return queued
    ? <button className="btn secondary small" style={{ marginTop: 10 }} onClick={() => void removeFromModuleQueue(id)}><Icon name="check" size={16} /> I min kö</button>
    : <button className="btn secondary small" style={{ marginTop: 10 }} onClick={async () => { await addToModuleQueue(id); toast('Lagd i din kö under Kurser'); }}><Icon name="queue" size={16} /> Lägg i min kö</button>;
}

export function ModuleOverview({ id }: { id: string }) {
  const repo = getContent();
  const m = repo.getModule(id);
  const progress = useLiveQuery(() => getModuleProgress(id), [id]);
  const completedIds = useLiveQuery(async () => new Set((await getDb().moduleProgress.where('status').equals('completed').toArray()).map((p) => p.moduleId)), [], new Set<string>());
  const [place, setPlace] = useState<Awaited<ReturnType<typeof modulePlace>>>(null);
  useEffect(() => { modulePlace(id).then(setPlace).catch(() => setPlace(null)); }, [id]);
  const today = useToday();
  // Kapitel per underämne (2026-12-19): "Fysik · kap. 1 · modul 3 av 10".
  const chapter = useTrackPath()?.chapters?.placeOf(id);
  const dict = useDictionarySheet();
  const mixed = useMixedState(id);
  const order = useOrderInfo(id);
  const locked = !!mixed?.locked;
  // 1.16: the catalog (only the header's title and the back arrow's fallback need it) is read after the page
  // has opened, not during the opening: parsing it stopped the page four times.
  const [catalog, setCatalog] = useState<CatalogIndex | null>(() => getLoadedCatalog() ?? null);
  useEffect(() => {
    if (catalog) return;
    const t = setTimeout(() => { loadCatalog().then(setCatalog).catch(() => setCatalog(null)); }, 700);
    return () => clearTimeout(t);
  }, [catalog]);
  if (!m) return <p>Modulen finns inte.</p>;
  const catPath = placementPath(catalog, m.id);
  const missingPrereq = m.prerequisites.filter((p) => !completedIds.has(p) && repo.getModule(p));
  const part = learnPartLabel(progress);
  const waiting = !!today && learnPartWaiting(progress, today);
  return (
    <div className="stack">
      <PageHeader title={catPath[catPath.length - 1]?.titleSv ?? 'Kurser'} onBack={() => { const parent = catPath[catPath.length - 1]; goBack(parent ? { name: 'explore', categoryId: parent.catalogCategoryId } : { name: 'explore' }); }} />
      <header>
        {chapter && <div className="chapter-mark">{chapterLabelSv(chapter)}</div>}
        <h1>{m.titleSv}</h1>
        <Ja text={m.titleJa} className="muted" as="div" />
        <p className="small" style={{ marginTop: 8 }}>{m.descriptionSv}</p>
        <Ja text={m.descriptionJa} as="p" className="small muted" />
        {place && <div className="small muted" style={{ marginBottom: 6 }}><strong>{place.systemTitle}</strong> · {place.trackTitle} · modul {place.stigPosition ?? place.position} av {place.stigOf ?? place.of}</div>}
        <div className="row wrap" style={{ gap: 6 }}>
          <span className="badge">Nivå {m.level}</span>
          <span className="badge">{m.words.length} ord</span>
          {isModuleOffline(m.id) && <span className="badge" title="Lektionen är sparad på enheten och fungerar utan internet">Sparad offline</span>}
          {m.tags.map((t) => <span key={t} className="badge">#{t}</span>)}
        </div>
        {progress?.status !== 'completed' && !locked && <QueueButton id={m.id} />}
      </header>
      {mixed && <MixedPanel moduleId={m.id} state={mixed} />}
      {order && progress?.status !== 'completed' && <OrderPanel info={order} showWords />}
      {missingPrereq.length > 0 && (
        <div className="xsmall muted">Texterna använder också ord från {missingPrereq.map((p, i) => <span key={p}>{i > 0 && ', '}<a href={href({ name: 'module', id: p })}>{repo.getModule(p)?.titleSv}</a></span>)}. Slå upp ett ord genom att trycka på det.</div>
      )}
      {STEPS.map((s, i) => {
        const status = progress?.steps[s.id] ?? 'not_started';
        const unlocked = !locked && isStepUnlocked(progress, s.id);
        return (
          <div key={s.id} className={`card ${s.tint} row`} style={{ opacity: unlocked ? 1 : 0.6 }}>
            <span className={`step-num ${status === 'completed' ? 'done' : ''}`}>{status === 'completed' ? <Icon name="check" size={18} /> : i + 1}</span>
            <div className="grow">
              <strong>{s.sv}</strong>
              <Ja text={s.ja} className="small ja-gloss" as="div" />
              <div className="xsmall muted">{s.id === 'learn' && part && status !== 'completed' ? `Del ${part.part} av ${part.parts}${waiting ? ' · nästa del i morgon' : ''}` : s.desc}</div>
            </div>
            {status === 'completed' && s.id !== 'learn' ? (
              <button className="btn secondary small" onClick={() => navigate({ name: s.id, id })}>Öppna</button>
            ) : status === 'completed' ? (
              <span className="chip done">Klar</span>
            ) : (
              <button className="btn small" disabled={!unlocked || (s.id === 'learn' && waiting)} onClick={() => navigate({ name: s.id, id })} aria-label={`${status === 'in_progress' ? 'Fortsätt' : 'Börja'}: ${s.sv}`}>
                {status === 'in_progress' ? 'Fortsätt' : 'Börja'}
              </button>
            )}
          </div>
        );
      })}
      {locked && <p className="xsmall faint">En blandmodul går att göra när kraven ovan är nådda. Modulens ord kan du titta på redan nu.</p>}
      {!locked && !isStepUnlocked(progress, 'read') && <p className="xsmall faint">Stegen låses upp i tur och ordning. Modulen är klar när texten är läst.</p>}
      <a className="small" href={href({ name: 'converse', id: m.id })} style={{ textAlign: 'center' }}>Prata om orden – frivilligt samtal{progress?.steps.converse === 'completed' ? ' (gjort)' : ''}</a>
      <details>
        <summary>Modulens ord ({m.words.length})</summary>
        <ul className="list">
          {m.words.map((w) => {
            const ref = repo.getLex(w.senseId);
            if (!ref) return null;
            return (
              <li key={w.senseId}>
                <button className="list-item" onClick={() => dict.open({ senseId: w.senseId })}>
                  <span className="grow"><strong lang="sv">{ref.entry.lemma}</strong> <Ja text={ref.sense.ja} className="small ja-gloss" /></span>
                  <span className="badge">{w.active ? 'aktivt' : 'förstå'}</span>
                </button>
              </li>
            );
          })}
        </ul>
      </details>
    </div>
  );
}
