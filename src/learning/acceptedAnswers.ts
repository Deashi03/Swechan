/**
 * Egna godkända svar (1.1, "Jag hade rätt" från japanska appen). När ett skrivet svar räknades som fel
 * men betydde samma sak kan användaren trycka "Jag hade rätt": svaret räknas som rätt och sparas här,
 * så att det godkänns direkt nästa gång samma form efterfrågas.
 *
 * Svaren är användardata: de sparas i meta-tabellen under nyckeln `acceptedAnswers`
 * (`<övningstyp>|<senseId>|<rätt form>` → svar), följer med i säkerhetskopian och behålls när
 * utvecklingsläget nollställer progressionen.
 */
import { getMeta, setMeta } from '../storage/db';

export type AcceptedMap = Record<string, string[]>;

let map: AcceptedMap = {};
let loaded: Promise<void> | null = null;

/** The key of one asked form: the same answer is only accepted for the same word and form. */
export const acceptedKey = (type: string, senseId: string, canonical: string) => `${type}|${senseId}|${canonical.trim().toLowerCase()}`;

export function loadAcceptedAnswers(): Promise<void> {
  loaded ??= getMeta<AcceptedMap>('acceptedAnswers').then((m) => { map = m ?? {}; }).catch(() => undefined);
  return loaded;
}

/** Tests and imports: read the database again. */
export function reloadAcceptedAnswers(): Promise<void> {
  loaded = null;
  return loadAcceptedAnswers();
}

export const getAcceptedAnswers = (key: string): string[] => map[key] ?? [];

export async function addAcceptedAnswer(key: string, answer: string): Promise<void> {
  await loadAcceptedAnswers();
  const a = answer.trim();
  if (!a) return;
  const have = map[key] ?? [];
  if (have.some((x) => x.toLowerCase() === a.toLowerCase())) return;
  map = { ...map, [key]: [...have, a] };
  await setMeta('acceptedAnswers', map);
}
