/**
 * Motifs that are drawn when they are first asked for (1.20.5, prestanda i modulerna).
 *
 * A file of word motifs is a table `{ 'id': drawing, … }` with 100–200 drawings, and every drawing is put
 * together from the kit when the file is loaded. A word card needs one of them, but loading its file drew them
 * all: 10–25 ms of work on a phone, in the middle of a session, for every new file. The build (the plugin
 * `swechan-lazy-motifs` in vite.config.ts) therefore rewrites each table to `lazyMotifs({ 'id': () => drawing })`,
 * in the app and in the tests alike. The tables read the same as before: a drawing is made on first use and kept.
 */
export function lazyMotifs(thunks: Record<string, () => string>): Record<string, string> {
  const out: Record<string, string> = {};
  for (const key of Object.keys(thunks)) {
    let made = false;
    let value = '';
    Object.defineProperty(out, key, {
      enumerable: true,
      configurable: true,
      get() {
        if (!made) { value = thunks[key]!(); made = true; }
        return value;
      },
    });
  }
  return out;
}

/** `{ ...A, ...B }` for lazy tables: the drawings are passed on without being made. Later tables win, as in a spread. */
export function mergeMotifs(...tables: Record<string, string>[]): Record<string, string> {
  const out: Record<string, string> = {};
  for (const t of tables) Object.defineProperties(out, Object.getOwnPropertyDescriptors(t));
  return out;
}
