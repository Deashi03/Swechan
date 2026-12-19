/**
 * Kapitel per underämne (2026-12-19): the chapter test of a subject chapter (#/prov/R06-A03.1). The stop is on
 * the stig now; the test itself (word questions, a longer text with reading questions, grade A–F) is filled in
 * from 24 December (the plan "Kapitelprov per underämne"). Until then this page shows the chapter and its modules.
 */
import { useLiveQuery } from 'dexie-react-hooks';
import { chapterTitleSv } from '../../content/chapters';
import { getContent } from '../../content/repository';
import { getDb } from '../../storage/db';
import { useTrackPath } from '../app/hooks';
import { goBack, href } from '../app/router';
import { Icon } from '../components/Icon';
import { PageHeader } from '../components/PageHeader';
import { PageSkeleton } from '../components/Skeleton';

export function SubjectTestScreen({ id }: { id: string }) {
  const path = useTrackPath();
  const done = useLiveQuery(async () => new Set((await getDb().moduleProgress.where('status').equals('completed').toArray()).map((p) => p.moduleId)), []);
  if (!path || !done) return <PageSkeleton />;
  const index = path.chapters;
  const c = index?.get(id);
  if (!index || !c) return <div className="stack"><PageHeader title="Kapitelprov" onBack={() => goBack({ name: 'explore' })} /><p>Provet finns inte.</p></div>;
  const repo = getContent();
  const title = chapterTitleSv(index.titleOf(c), c);
  const left = c.modules.filter((m) => !done.has(m)).length;
  const words = c.modules.reduce((n, m) => n + (repo.getModule(m)?.words.length ?? 0), 0);
  return (
    <div className="stack subject-test">
      <PageHeader title="Kapitelprov" onBack={() => goBack({ name: 'explore' })} />
      <header>
        <div className="chapter-mark">{index.titleOf(c)} · kap. {c.number} av {index.file.areas[c.area]?.chapters ?? c.number}</div>
        <h1>Kapitelprov: {title}</h1>
        <p className="small muted" style={{ margin: 0 }}>{c.modules.length} moduler · {words} ord</p>
      </header>
      <div className="card">
        <strong>{left === 0 ? 'Alla moduler i kapitlet är klara.' : `${left} ${left === 1 ? 'modul' : 'moduler'} kvar innan provet öppnas.`}</strong>
        <p className="small" style={{ marginBottom: 0 }}>Provet repeterar kapitlets ord och har sedan en längre text med frågor om läsförståelsen. Du får betyg från A till F. Själva provet läggs in under de kommande veckorna.</p>
      </div>
      <ol className="subject-test-modules" aria-label="Kapitlets moduler">
        {c.modules.map((m, i) => {
          const mod = repo.getModule(m);
          if (!mod) return null;
          return (
            <li key={m}>
              <a href={href({ name: 'module', id: m })} className="row between">
                <span>{i + 1}. {mod.titleSv}</span>
                {done.has(m) ? <span className="chip ok"><Icon name="check" size={12} /> Klar</span> : <span className="chip">Kvar</span>}
              </a>
            </li>
          );
        })}
      </ol>
    </div>
  );
}
