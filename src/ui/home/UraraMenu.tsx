/**
 * 1.17 (del 2, punkt 10, D2 och D6): Urara's menu. A tap on her face on the home screen opens a sheet with her
 * profile picture (the Urara that stood in the top left corner of the home screen in 1.4.1), Statistik
 * (until 1.17 a tab of its own), Kapitel och pokaler and Inställningar (until 1.17 the pill and the gear in the
 * header). Del 3 adds Mina listor, the word lists saved from the dictionary.
 */
import { useLiveQuery } from 'dexie-react-hooks';
import { getDb } from '../../storage/db';
import { href, navigate, type Route } from '../app/router';
import { Avatar } from '../avatar/Avatar';
import { BottomSheet } from '../components/BottomSheet';
import { Icon } from '../components/Icon';
import { Ja } from '../components/Ja';

export function UraraMenu({ chapter, onClose }: { chapter: { chapter: number; done: number } | null; onClose: () => void }) {
  const lists = useLiveQuery(() => getDb().wordLists.count(), [], 0);
  const go = (r: Route) => (e: React.MouseEvent) => { e.preventDefault(); onClose(); navigate(r); };
  const rows: { route: Route; icon: string; title: string; sub: string }[] = [
    { route: { name: 'lists' }, icon: 'bookmark', title: 'Mina listor', sub: lists ? `${lists} ${lists === 1 ? 'lista' : 'listor'} · öva på dina egna ord` : 'Välj ord i ordboken och spara dem som en lista' },
    { route: { name: 'stats' }, icon: 'chart', title: 'Statistik', sub: 'Dagens siffror, prognosen och historiken' },
    { route: { name: 'chapters' }, icon: 'chest', title: 'Kapitel och pokaler', sub: chapter ? `Kapitel ${chapter.chapter} · modul ${chapter.done + 1} av 10` : 'En kista efter var tionde modul' },
    { route: { name: 'settings' }, icon: 'gear', title: 'Inställningar', sub: 'Ljud, figurer, repetition, säkerhetskopia och nivåtest' },
  ];
  return (
    <BottomSheet title="Urara" onClose={onClose}>
      <div className="stack urara-menu">
        <div className="row urara-profile" style={{ gap: 14 }}>
          <span className="urara-profile-pic"><Avatar name="urara" size={84} play={false} always label="Uraras profilbild" /></span>
          <span className="grow">
            <strong className="urara-name">Urara</strong><br />
            <Ja text="{今日|きょう}も{一緒|いっしょ}にがんばろう！" className="small muted" />
          </span>
        </div>
        <ul className="list card" style={{ padding: '0 12px' }} aria-label="Uraras meny">
          {rows.map((r) => (
            <li key={r.title}>
              <a className="list-item" href={href(r.route)} onClick={go(r.route)}>
                <span className="icon-circle" aria-hidden><Icon name={r.icon} size={18} /></span>
                <span className="grow"><strong>{r.title}</strong><br /><span className="xsmall muted">{r.sub}</span></span>
                <Icon name="chevron" size={18} />
              </a>
            </li>
          ))}
        </ul>
      </div>
    </BottomSheet>
  );
}
