/**
 * 1.17 (del 2, punkt 10, D2 och D6): Urara's menu. A tap on her face on the home screen opens a sheet with her
 * profile picture (the Urara that stood in the top left corner of the home screen in 1.4.1), Statistik
 * (until 1.17 a tab of its own), Kapitel och pokaler and Inställningar (until 1.17 the pill and the gear in the
 * header). Del 3 adds Mina listor, the word lists saved from the dictionary.
 */
import { useLiveQuery } from 'dexie-react-hooks';
import { getDb, getMeta } from '../../storage/db';
import { saveBackupFile } from '../../storage/backup';
import { toast } from '../components/Toast';
import { goBack, href, type Route } from '../app/router';
import { Avatar } from '../avatar/Avatar';
import { PageHeader } from '../components/PageHeader';
import { chapterState } from '../../rewards/chapters';
import { Icon } from '../components/Icon';
import { Ja } from '../components/Ja';
import { useRef, useState } from 'react';
import { useStreak, useToday, useSettings } from '../app/hooks';
import { getContent } from '../../content/repository';
import { wordOfTheDay } from '../../daily/wordOfTheDay';
import { getSpeech } from '../../audio/speech';
import { fx } from '../../feedback/fx';

/** 1.18 (Q4): the backup with one tap – how old the last copy is, and "Spara nu" straight to the share sheet. */
export function backupAgeSv(last: number | undefined, now = Date.now()): string {
  if (!last) return 'Ingen kopia sparad än';
  const days = Math.floor((now - last) / 86_400_000);
  return `Senaste kopia: ${days <= 0 ? 'i dag' : days === 1 ? 'i går' : `för ${days} dagar sedan`}`;
}
/** 1.18 (R10): a hidden thing – five quick taps on Urara and she says a Swedish sentence with today's word. */
function UraraSays() {
  const today = useToday();
  const s = useSettings();
  const taps = useRef<number[]>([]);
  const [said, setSaid] = useState<{ sv: string; ja: string } | null>(null);
  const tap = async () => {
    const now = Date.now();
    taps.current = [...taps.current.filter((t) => now - t < 1500), now];
    if (taps.current.length < 5) return;
    taps.current = [];
    const w = today && getContent().lexiconReady ? wordOfTheDay(today) : undefined;
    if (w) await getContent().ensureSenses([w.sense.id]).catch(() => undefined);
    const ex = w ? getContent().getSense(w.sense.id)?.sense.examples[0] : undefined;
    const line = ex ? { sv: ex.sv, ja: ex.ja } : { sv: 'Hej! Vad roligt att du pluggar svenska i dag.', ja: 'やあ！{今日|きょう}もスウェーデン{語|ご}を{勉強|べんきょう}してくれてうれしい。' };
    setSaid(line);
    fx.reveal();
    getSpeech().speak(line.sv.replace(/\{([^|}]+)\|[^}]+\}/g, '$1'), { rate: s.ttsRate });
  };
  return (
    <>
      <button type="button" className="urara-profile-pic" onClick={() => void tap()} aria-label="Uraras profilbild"><Avatar name="urara" size={126} play={!!said} always label="Uraras profilbild" /></button>
      {said && (
        <div className="urara-says card small" role="status">
          <span lang="sv">{said.sv}</span>
          <Ja text={said.ja} as="div" className="ja-word" />
        </div>
      )}
    </>
  );
}

/**
 * 1.18.8 (produktägarens val 9 ur planen "ordboken, startsidan och Uraras meny"): Urara's menu is a page of its own
 * with a back arrow – her big picture (five quick taps and she says a sentence), three numbers about the learner
 * and one list in one style. Until 1.18.8 it was a side drawer with her name twice and the backup in a card apart.
 */
export function UraraPage() {
  const lists = useLiveQuery(() => getDb().wordLists.count(), [], 0);
  const learned = useLiveQuery(() => getDb().cards.count(), [], 0);
  const streak = useStreak();
  const progress = useLiveQuery(() => getDb().moduleProgress.toArray(), [], []);
  const chapter = chapterState(progress.filter((p) => p.status === 'completed').length);
  const last = useLiveQuery(() => getMeta<number>('lastBackupAt'), []);
  const [busy, setBusy] = useState(false);
  const days = streak?.current ?? 0;
  const rows: { route: Route; icon: string; title: string; sub: string }[] = [
    { route: { name: 'lists' }, icon: 'bookmark', title: 'Mina listor', sub: lists ? `${lists} ${lists === 1 ? 'lista' : 'listor'} · öva på dina egna ord` : 'Välj ord i ordboken och spara dem som en lista' },
    { route: { name: 'stats' }, icon: 'chart', title: 'Statistik', sub: 'Dagens siffror, prognosen och historiken' },
    { route: { name: 'chapters' }, icon: 'chest', title: 'Prov, kistor och pokaler', sub: `Nästa kista om ${10 - chapter.done} ${10 - chapter.done === 1 ? 'modul' : 'moduler'}` },
  ];
  const backup = async () => { setBusy(true); try { if (await saveBackupFile()) toast('Säkerhetskopian är sparad'); } finally { setBusy(false); } };
  return (
    <div className="stack urara-page">
      <PageHeader title="Urara" onBack={() => goBack({ name: 'home' })} />
      <div className="urara-hero">
        <UraraSays />
        <Ja text="{今日|きょう}も{一緒|いっしょ}にがんばろう！" className="small muted" as="div" />
      </div>
      <div className="urara-stats" role="list" aria-label="Dina siffror">
        <a role="listitem" className="urara-stat streak" href={href({ name: 'stats' })}><strong>{days}</strong><span className="xsmall muted">{days === 1 ? 'dag i rad' : 'dagar i rad'}</span></a>
        <a role="listitem" className="urara-stat words" href={href({ name: 'stats' })}><strong>{learned.toLocaleString('sv-SE')}</strong><span className="xsmall muted">inlärda ord</span></a>
        <a role="listitem" className="urara-stat chapter" href={href({ name: 'chapters' })}><strong>{Math.min(10, chapter.done)}/10</strong><span className="xsmall muted">till kistan</span></a>
      </div>
      <ul className="list card" style={{ padding: '0 12px' }} aria-label="Uraras meny">
        {rows.map((r) => (
          <li key={r.title}>
            <a className="list-item" href={href(r.route)}>
              <span className="icon-circle" aria-hidden><Icon name={r.icon} size={18} /></span>
              <span className="grow"><strong>{r.title}</strong><br /><span className="xsmall muted">{r.sub}</span></span>
              <Icon name="chevron" size={18} />
            </a>
          </li>
        ))}
        <li>
          <button type="button" className="list-item backup-row" disabled={busy} onClick={() => void backup()}>
            <span className="icon-circle" aria-hidden><Icon name="share" size={18} /></span>
            <span className="grow" style={{ textAlign: 'left' }}><strong>Säkerhetskopia</strong><br /><span className="xsmall muted">{backupAgeSv(last)} · Spara nu</span></span>
            {!last && <span className="backup-due" aria-label="Ingen kopia sparad" />}
          </button>
        </li>
        <li>
          <a className="list-item" href={href({ name: 'settings' })}>
            <span className="icon-circle" aria-hidden><Icon name="gear" size={18} /></span>
            <span className="grow"><strong>Inställningar</strong><br /><span className="xsmall muted">Ljud, figurer, repetition och nivåtest</span></span>
            <Icon name="chevron" size={18} />
          </a>
        </li>
        <li>
          <a className="list-item" href={href({ name: 'help' })}>
            <span className="icon-circle" aria-hidden><Icon name="sparkle" size={18} /></span>
            <span className="grow"><strong>Hjälp</strong><br /><span className="xsmall muted">Se introduktionen igen, en del i taget</span></span>
            <Icon name="chevron" size={18} />
          </a>
        </li>
      </ul>
    </div>
  );
}
