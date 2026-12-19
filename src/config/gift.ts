/**
 * 1.19 (julklappen, planen "Plan: julhälsning och rundtur i Swechan", B1–B4): the Christmas greeting that replaces
 * the welcome screen at the first start. The picture is a Christmas animation of Jonathan and Urara (the product
 * owner's answer to B1, 18 December), packed like the other avatars (public/avatar/, ui/avatar/manifest.json).
 */
import type { AvatarName } from '../ui/avatar/moments';
import { introEveryStart } from './intro';

export const giftConfig = {
  /** The animation that comes out of the parcel: Jonathan gives Urara a present (built in the avatar thread, 18 December). */
  avatar: 'tillsammans-julklapp' as AvatarName,
  greetingSv: 'God jul, Urara! Den här julklappen är en app jag har byggt till dig, så att du kan lära dig svenska lite varje dag.',
  greetingJa: 'メリークリスマス、ウララ！このプレゼントは、{毎日|まいにち}{少|すこ}しずつスウェーデン{語|ご}を{学|まな}べるように、あなたのために{作|つく}ったアプリです。',
  signature: 'Jonathan',
};

/**
 * The product owner, 18 December: the greeting is shown at the first start only on Christmas Eve, 24 December in
 * Swedish time (whatever the phone's time zone). Any other day the ordinary welcome screen is shown. In the developer
 * tools, "Visa julhälsningen" shows it any day (`previewGift`), without touching the progress.
 */
export function isChristmasEve(d: Date = new Date()): boolean {
  const parts = new Intl.DateTimeFormat('en-GB', { timeZone: 'Europe/Stockholm', month: 'numeric', day: 'numeric' }).formatToParts(d);
  const get = (t: string) => Number(parts.find((p) => p.type === t)?.value);
  return get('month') === 12 && get('day') === 24;
}

/** 1.20: the parcel is the first screen on Christmas Eve, and any day while the introduction is being developed. */
export const giftDue = (d: Date = new Date()): boolean => isChristmasEve(d) || introEveryStart();

let preview = false;
/** Developer tools: show the greeting once more, as a preview. */
export const previewGift = (on: boolean) => { preview = on; };
export const isGiftPreview = () => preview;
