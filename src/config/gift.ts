/**
 * 1.19 (julklappen, planen "Plan: julhälsning och rundtur i Swechan", B1–B4): the Christmas greeting that replaces
 * the welcome screen at the first start. The pictures are files in public/gift/ (B1 A); with none, a drawn picture
 * of Jonathan and Urara stands in their place.
 */
export const giftConfig = {
  /** Files in public/gift/, the first is the main picture. Empty = the drawn picture. */
  photos: [] as string[],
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
