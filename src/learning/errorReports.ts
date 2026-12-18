/**
 * 1.5 (P10): "Rapportera fel" in the word card and the dictionary. All content is still an AI draft; the
 * learner (Urara) marks what looks wrong while studying. Reports are stored in meta, so they follow the
 * backup file, and Inställningar can copy them as text for the review of the content.
 */
import { getMeta, setMeta } from '../storage/db';
import { now as clockNow } from '../lib/clock';

export const REPORT_KINDS = [
  { key: 'ja', sv: 'Fel japansk översättning' },
  { key: 'reading', sv: 'Fel läsning (furigana)' },
  { key: 'audio', sv: 'Fel uttal' },
  { key: 'example', sv: 'Fel i exempel eller förklaring' },
  { key: 'picture', sv: 'Bilden stämmer inte' },
  { key: 'other', sv: 'Annat' },
] as const;
export type ReportKind = (typeof REPORT_KINDS)[number]['key'];
export type ErrorReport = { senseId: string; kind: ReportKind; note?: string; at: number };

export async function getReports(): Promise<ErrorReport[]> {
  return (await getMeta<ErrorReport[]>('errorReports')) ?? [];
}

export async function addReport(r: Omit<ErrorReport, 'at'>, at: Date = clockNow()): Promise<void> {
  const note = r.note?.trim();
  await setMeta('errorReports', [...(await getReports()), { senseId: r.senseId, kind: r.kind, ...(note ? { note } : {}), at: at.getTime() }]);
}

export async function removeReport(at: number): Promise<void> {
  await setMeta('errorReports', (await getReports()).filter((r) => r.at !== at));
}

/** The reports as plain text, one line each, for copying into a message. */
export function reportsAsText(reports: ErrorReport[], lemmaOf: (senseId: string) => string): string {
  const kind = (k: ReportKind) => REPORT_KINDS.find((x) => x.key === k)?.sv ?? k;
  return reports.map((r) => `${new Date(r.at).toISOString().slice(0, 10)}  ${r.senseId} (${lemmaOf(r.senseId)})  ${kind(r.kind)}${r.note ? ` – ${r.note}` : ''}`).join('\n');
}

/** 1.18 (del 5, Ö5): a reminder after every ten reports since the last one was sent or put off. */
export const REMIND_EVERY = 10;
export type ReportsReminded = { at: number; count: number };
export function reportReminderDue(count: number, reminded: ReportsReminded | undefined): boolean {
  return count >= REMIND_EVERY && count - (reminded?.count ?? 0) >= REMIND_EVERY;
}
export async function markReportsReminded(count: number, at = Date.now()): Promise<void> {
  await setMeta('reportsRemindedAt', { at, count } satisfies ReportsReminded);
}

/** "Skicka till Jonathan": the share sheet (Meddelanden, Mail …) with the list as text, or a copy where it is missing. */
export async function sendReports(text: string, count: number): Promise<'shared' | 'copied' | 'failed'> {
  const nav = navigator as Navigator & { share?: (d: { title?: string; text?: string }) => Promise<void> };
  const canShare = typeof nav.share === 'function';
  try {
    if (canShare) await nav.share!({ title: 'Swechan – rapporterade fel', text });
    else await navigator.clipboard.writeText(text);
  } catch (e) {
    if ((e as Error)?.name === 'AbortError') return 'failed';
    try { await navigator.clipboard.writeText(text); } catch { return 'failed'; }
    await markReportsReminded(count);
    return 'copied';
  }
  await markReportsReminded(count);
  return canShare ? 'shared' : 'copied';
}
