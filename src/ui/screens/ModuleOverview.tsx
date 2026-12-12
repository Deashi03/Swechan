import { useLiveQuery } from 'dexie-react-hooks';
import { Art } from '../art/LazyArt';
import { useEffect, useState } from 'react';
import type { CatalogIndex } from '../../content/catalog/catalogIndex';
import { loadCatalog } from '../../content/catalog/loadCatalog';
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
import { getModuleProgress, isStepUnlocked } from '../../modules/moduleService';
import { getDb } from '../../storage/db';
import type { ModuleProgressRecord, StepId } from '../../storage/types';
import { href, navigate } from '../app/router';
import { Icon } from '../components/Icon';
import { Ja } from '../components/Ja';
import { useDictionarySheet } from '../dictionary/DictionarySheet';
import { PageHeader } from '../components/PageHeader';
import { toast } from '../components/Toast';
import { addToModuleQueue, getModuleQueue, removeFromModuleQueue } from '../../modules/moduleQueue';

const STEPS: { id: StepId; sv: string; ja: string; tint: string; desc: string }[] = [
  { id: 'learn', sv: 'Lär dig orden', ja: '{言葉|ことば}を{覚|おぼ}える', tint: 'tint-module', desc: 'Interaktiva övningar' },
  { id: 'read', sv: 'Läs en text', ja: '{文章|ぶんしょう}を{読|よ}む', tint: 'tint-read', desc: 'Text + läsförståelse' },
  { id: 'converse', sv: 'Använd orden i samtal', ja: '{会話|かいわ}で{使|つか}う', tint: 'tint-converse', desc: 'Frivillig muntlig träning med ChatGPT' },
];

export function moduleStatusLabel(p: ModuleProgressRecord | undefined): string {
  if (!p) return 'Ej påbörjad';
  if (p.status === 'completed') return 'Klar';
  const n = Object.values(p.steps).filter((s) => s === 'completed').length;
  return `Pågår · ${n}/3 steg`;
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
      {m.prerequisites.length > 0 && (
        <div className="xsmall muted" style={{ marginTop: 4 }}>Bygger på: {m.prerequisites.map((id) => getContent().getModule(id)?.titleSv).filter(Boolean).join(', ')}</div>
      )}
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
  const dict = useDictionarySheet();
  const [catalog, setCatalog] = useState<CatalogIndex | null>(null);
  useEffect(() => { loadCatalog().then(setCatalog).catch(() => setCatalog(null)); }, []);
  if (!m) return <p>Modulen finns inte.</p>;
  const catPath = placementPath(catalog, m.id);
  const missingPrereq = m.prerequisites.filter((p) => !completedIds.has(p));
  return (
    <div className="stack">
      <PageHeader title={catPath[catPath.length - 1]?.titleSv ?? 'Kurser'} onBack={() => { const parent = catPath[catPath.length - 1]; navigate(parent ? { name: 'explore', categoryId: parent.catalogCategoryId } : { name: 'explore' }); }} />
      <header>
        <h1>{m.titleSv}</h1>
        <Ja text={m.titleJa} className="muted" as="div" />
        <p className="small" style={{ marginTop: 8 }}>{m.descriptionSv}</p>
        <Ja text={m.descriptionJa} as="p" className="small muted" />
        <div className="row wrap" style={{ gap: 6 }}>
          <span className="badge">Nivå {m.level}</span>
          <span className="badge">{m.words.length} ord</span>
          {isModuleOffline(m.id) && <span className="badge" title="Lektionen är sparad på enheten och fungerar utan internet">Sparad offline</span>}
          {m.tags.map((t) => <span key={t} className="badge">#{t}</span>)}
        </div>
        {progress?.status !== 'completed' && <QueueButton id={m.id} />}
      </header>
      {missingPrereq.length > 0 && (
        <div className="card tint-warning small stack-sm">
          <div><strong>Den här modulen bygger på:</strong> {missingPrereq.map((p) => <a key={p} href={href({ name: 'module', id: p })}>{repo.getModule(p)?.titleSv}</a>)}</div>
          <div>Förklaringarna använder ord från den modulen. Gör den gärna först – men du kan också börja direkt.</div>
          <Ja as="div" className="xsmall muted" text="このモジュールの{説明|せつめい}には、{前|まえ}のモジュールの{言葉|ことば}が{使|つか}われています。" />
        </div>
      )}
      {STEPS.map((s, i) => {
        const status = progress?.steps[s.id] ?? 'not_started';
        const unlocked = isStepUnlocked(progress, s.id);
        return (
          <div key={s.id} className={`card ${s.tint} row`} style={{ opacity: unlocked ? 1 : 0.6 }}>
            <span className={`step-num ${status === 'completed' ? 'done' : ''}`}>{status === 'completed' ? <Icon name="check" size={18} /> : i + 1}</span>
            <div className="grow">
              <strong>{s.sv}</strong>
              <Ja text={s.ja} className="small ja-gloss" as="div" />
              <div className="xsmall muted">{s.desc}</div>
            </div>
            {status === 'completed' && s.id !== 'learn' ? (
              <button className="btn secondary small" onClick={() => navigate({ name: s.id, id })}>Öppna</button>
            ) : status === 'completed' ? (
              <span className="chip done">Klar</span>
            ) : (
              <button className="btn small" disabled={!unlocked} onClick={() => navigate({ name: s.id, id })} aria-label={`${status === 'in_progress' ? 'Fortsätt' : 'Starta'}: ${s.sv}`}>
                {status === 'in_progress' ? 'Fortsätt' : 'Starta'}
              </button>
            )}
          </div>
        );
      })}
      {!isStepUnlocked(progress, 'read') && <p className="xsmall faint">Stegen låses upp i tur och ordning.</p>}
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
