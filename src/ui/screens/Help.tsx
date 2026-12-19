/**
 * 1.20.2 (planen "Plan för introduktion och tutorial i Swechan", princip 5): the help page on Urara's page. Every
 * part of the introduction can be shown again: all of it, the overview, the tutorial module (as a replay, which
 * gives no cards and no streak) and each of the eight stations of the rest of the app.
 */
import { STATIONS, tourRange } from '../../tour/steps';
import { endTour, getTour, startTour, startTourPart } from '../../tour/tourState';
import { goBack, navigate } from '../app/router';
import { Icon } from '../components/Icon';
import { Ja } from '../components/Ja';
import { PageHeader } from '../components/PageHeader';

function Row({ title, ja, onClick }: { title: string; ja: string; onClick: () => void }) {
  return (
    <li>
      <button type="button" className="list-item" onClick={onClick}>
        <span className="grow" style={{ textAlign: 'left' }}><strong>{title}</strong><br /><Ja text={ja} className="xsmall muted" /></span>
        <Icon name="chevron" size={18} />
      </button>
    </li>
  );
}

export function HelpScreen() {
  const part = async (range: { from: number; until: number }) => { await startTourPart(range); navigate({ name: 'home' }); };
  return (
    <div className="stack">
      <PageHeader title="Hjälp" onBack={() => goBack({ name: 'urara' })} />
      <Ja as="p" className="muted" text="アプリの{使|つか}い{方|かた}を、もう{一度|いちど}{見|み}られます。" />
      <ul className="list card" style={{ padding: '0 12px' }} aria-label="Hela introduktionen">
        <Row title="Hela introduktionen" ja="{最初|さいしょ}から{全部|ぜんぶ}" onClick={async () => { await startTour(); navigate({ name: 'home' }); }} />
        <Row title="Översikten" ja="アプリの{全体|ぜんたい}（１{分|ぷん}）" onClick={() => void part(tourRange({ act: 1 }))} />
        <Row title="Så fungerar en modul" ja="{練習用|れんしゅうよう}のモジュール（７{分|ふん}）" onClick={async () => { if (getTour().active) await endTour(true); navigate({ name: 'tutorial' }); }} />
      </ul>
      <h2 className="section-title">Resten av appen</h2>
      <ul className="list card" style={{ padding: '0 12px' }} aria-label="Resten av appen">
        {STATIONS.map((s) => <Row key={s.n} title={s.sv} ja={s.ja} onClick={() => void part(tourRange({ station: s.n }))} />)}
      </ul>
    </div>
  );
}
