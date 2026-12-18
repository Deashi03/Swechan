/**
 * 1.18 (del 5, Ö4): a picture of the week to share – new words, days studied and the streak, with Urara – sent
 * with the share sheet. Drawn on a canvas in the phone; nothing leaves it unless she shares it.
 */
import { weekOf, type StudyDate } from '../../lib/date';
import { getDb, getMeta } from '../../storage/db';
import type { StreakState } from '../../storage/types';
import { avatarUrl } from '../avatar/Avatar';

export type WeekNumbers = { newWords: number; days: number; streak: number; answers: number; week: StudyDate[] };

export async function weekNumbers(today: StudyDate): Promise<WeekNumbers> {
  const week = weekOf(today);
  const events = await getDb().reviewEvents.where('date').between(week[0]!, week[6]!, true, true).toArray();
  const streak = await getMeta<StreakState>('streak');
  const learned = new Set(events.filter((e) => e.phase === 'learn').map((e) => e.senseId));
  return {
    week,
    newWords: learned.size,
    answers: events.filter((e) => !e.retry).length,
    days: week.filter((d) => streak?.history[d] === 'completed').length,
    streak: streak?.current ?? 0,
  };
}

const MONTHS = ['jan', 'feb', 'mar', 'apr', 'maj', 'jun', 'jul', 'aug', 'sep', 'okt', 'nov', 'dec'];
const short = (d: string) => `${Number(d.slice(8, 10))} ${MONTHS[Number(d.slice(5, 7)) - 1]}`;

function loadImage(src: string): Promise<HTMLImageElement | null> {
  return new Promise((resolve) => { const i = new Image(); i.onload = () => resolve(i); i.onerror = () => resolve(null); i.src = src; });
}

export async function drawWeekCard(n: WeekNumbers): Promise<Blob | null> {
  const S = 1080;
  const c = document.createElement('canvas');
  c.width = S; c.height = S;
  const g = c.getContext('2d');
  if (!g) return null;
  const font = (w: number, px: number) => `${w} ${px}px Manrope, system-ui, -apple-system, sans-serif`;
  g.fillStyle = '#eef3ff'; g.fillRect(0, 0, S, S);
  g.fillStyle = '#2a5bd7'; g.beginPath(); g.arc(S - 120, 140, 260, 0, Math.PI * 2); g.fill();
  g.fillStyle = '#ffd54a'; g.beginPath(); g.arc(140, S - 90, 200, 0, Math.PI * 2); g.fill();
  g.fillStyle = '#14213a';
  g.font = font(800, 64); g.fillText('Uraras vecka', 80, 150);
  g.font = font(600, 36); g.fillStyle = '#4a5878'; g.fillText(`${short(n.week[0]!)} – ${short(n.week[6]!)}`, 80, 205);
  const rows: [string, string][] = [[String(n.newWords), n.newWords === 1 ? 'nytt ord' : 'nya ord'], [String(n.days), n.days === 1 ? 'dag med svenska' : 'dagar med svenska'], [String(n.streak), n.streak === 1 ? 'dag i rad' : 'dagar i rad']];
  rows.forEach(([num, label], i) => {
    const y = 380 + i * 190;
    g.fillStyle = '#ffffff'; g.beginPath(); g.roundRect?.(70, y - 120, 600, 160, 36); g.fill();
    g.fillStyle = '#2a5bd7'; g.font = font(800, 104); g.fillText(num, 110, y + 6);
    const w = g.measureText(num).width;
    g.fillStyle = '#14213a'; g.font = font(700, 44); g.fillText(label, 130 + w, y - 8);
  });
  const urara = await loadImage(avatarUrl('urara-jubel', true));
  if (urara) { const h = 560, w = (urara.width / urara.height) * h; g.drawImage(urara, S - w - 40, S - h - 70, w, h); }
  g.fillStyle = '#4a5878'; g.font = font(600, 32); g.fillText('Swechan · svenska varje dag', 80, S - 60);
  return new Promise((resolve) => c.toBlob((b) => resolve(b), 'image/png'));
}

/** Opens the share sheet with the picture; without one, the picture is downloaded. */
export async function shareWeekCard(today: StudyDate): Promise<'shared' | 'saved' | 'cancelled' | 'failed'> {
  const n = await weekNumbers(today);
  const blob = await drawWeekCard(n);
  if (!blob) return 'failed';
  const file = new File([blob], `swechan-vecka-${n.week[0]}.png`, { type: 'image/png' });
  const nav = navigator as Navigator & { canShare?: (d: { files: File[] }) => boolean };
  if (typeof nav.share === 'function' && nav.canShare?.({ files: [file] })) {
    try { await nav.share({ files: [file], title: 'Uraras vecka', text: `${n.newWords} nya ord och ${n.days} dagar med svenska den här veckan.` }); return 'shared'; }
    catch (e) { if ((e as Error)?.name === 'AbortError') return 'cancelled'; }
  }
  const url = URL.createObjectURL(blob);
  const a = document.createElement('a');
  a.href = url; a.download = file.name; document.body.appendChild(a); a.click(); a.remove();
  setTimeout(() => URL.revokeObjectURL(url), 1000);
  return 'saved';
}
