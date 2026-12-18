/**
 * 1.19 (julklappen, planen "Plan: julhälsning och rundtur i Swechan", B1–B4): the Christmas greeting that replaces
 * the welcome screen at the first start. The picture is a Christmas animation of Jonathan and Urara (the product
 * owner's answer to B1, 18 December), packed like the other avatars (public/avatar/, ui/avatar/manifest.json).
 */
import type { AvatarName } from '../ui/avatar/moments';

export const giftConfig = {
  /** The animation that comes out of the parcel: Jonathan gives Urara a present (eight drawings, 18 December). */
  avatar: 'tillsammans-jul' as AvatarName,
  greetingSv: 'God jul, Urara! Den här julklappen är en app jag har byggt till dig, så att du kan lära dig svenska lite varje dag.',
  greetingJa: 'メリークリスマス、ウララ！このプレゼントは、{毎日|まいにち}{少|すこ}しずつスウェーデン{語|ご}を{学|まな}べるように、あなたのために{作|つく}ったアプリです。',
  signature: 'Jonathan',
};

/**
 * B4 A: the greeting is shown at the first start only during the Christmas season, 1 December to 6 January
 * (Trettondedag jul). Outside it the ordinary welcome screen is shown, so nothing needs to be removed after Christmas.
 */
export function isGiftSeason(d: Date = new Date()): boolean {
  const m = d.getMonth(), day = d.getDate();
  return m === 11 || (m === 0 && day <= 6);
}
