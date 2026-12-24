/// <reference types="vitest/config" />
import { defineConfig } from 'vite';
import react from '@vitejs/plugin-react';
import type { Plugin } from 'vite';
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';
import crypto from 'node:crypto';
import { buildLexicon } from './src/content/lexicon';
import { lazyMotifSource } from './src/content/tools/lazyMotifSource';


/**
 * Writes dist/asset-list.json: every hashed file of this build. The service worker (public/sw.js)
 * keeps cached assets across releases and removes only files that are no longer listed.
 */
const assetList: Plugin = {
  name: 'swechan-asset-list',
  apply: 'build',
  generateBundle(_options, bundle) {
    const files = Object.keys(bundle).filter((f) => f.startsWith('assets/')).sort();
    this.emitFile({ type: 'asset', fileName: 'asset-list.json', source: JSON.stringify(files) });
  },
};

/**
 * Kvalitetsplanen A4b: `virtual:swechan-lexicon` – the light part of every headword (src/content/lexicon.ts)
 * plus the dictionary file that holds it. Generated from src/content/data/dictionary at build time; the full
 * entries are loaded per file when a screen needs them (src/content/dictionarySource.lazy.ts).
 */
const lexicon: Plugin = {
  name: 'swechan-lexicon',
  resolveId(id) { return id === 'virtual:swechan-lexicon' ? '\0virtual:swechan-lexicon' : null; },
  load(id) {
    if (id !== '\0virtual:swechan-lexicon') return null;
    const dir = path.resolve(path.dirname(fileURLToPath(import.meta.url)), 'src/content/data/dictionary');
    const dicts = fs.readdirSync(dir).filter((f) => f.endsWith('.json')).sort().map((file) => {
      this.addWatchFile(path.join(dir, file));
      return { file, entries: (JSON.parse(fs.readFileSync(path.join(dir, file), 'utf8')) as { entries: Record<string, unknown>[] }).entries };
    });
    // 1.16: exported as text; the app parses it on first use, after the first screen (dictionarySource.lazy.ts).
    return `export default ${JSON.stringify(JSON.stringify(buildLexicon(dicts)))};`;
  },
};

/**
 * 1.5 (buggrapporten 4): the blind-test records in the word-picture register (about 576 kB) are production
 * notes that the app never reads. They are removed from the register in the production build only; tests and
 * tools read the file as it is.
 */
const stripBlindTests: Plugin = {
  name: 'swechan-strip-blind-tests',
  apply: 'build',
  enforce: 'pre',
  transform(code, id) {
    if (!id.endsWith('/src/content/data/images/wordVisuals.json')) return null;
    const data = JSON.parse(code) as { images: Record<string, unknown>[] };
    for (const img of data.images) delete img.blindTest;
    return { code: JSON.stringify(data), map: null };
  },
};

/**
 * 1.20.5 (prestanda i modulerna): the tables of word motifs in src/ui/wordArt are rewritten so that a drawing is
 * made when it is first used instead of when its file is loaded (src/ui/wordArt/lazyMotifs.ts):
 *   const X: Record<string, Svg> = { 'a': draw(), … }   →   lazyMotifs({ 'a': () => (draw()), … })
 *   const X: Record<string, Svg> = { ...M1, ...M2 }      →   mergeMotifs(M1, M2)
 * Only top-level tables with that exact type and nothing but plain entries (or nothing but spreads) are touched;
 * a file with a top-level `let` (a counter the drawings share) is left alone. Used by the build, the dev server
 * and the tests alike, so the tests draw through the same code as the app.
 */
const LAZY_MOTIFS = path.resolve(path.dirname(fileURLToPath(import.meta.url)), 'src/ui/wordArt/lazyMotifs.ts').split(path.sep).join('/');
const lazyMotifs: Plugin = {
  name: 'swechan-lazy-motifs',
  enforce: 'pre',
  transform(code, id) {
    const file = id.split('?')[0]!.split(path.sep).join('/');
    if (!/\/src\/ui\/wordArt\/[^/]+\.ts$/.test(file) || /\.test\.ts$|\/lazyMotifs\.ts$/.test(file)) return null;
    const out = lazyMotifSource(code, LAZY_MOTIFS);
    return out ? { code: out, map: null } : null;
  },
};

/**
 * 1.5 (buggrapporten 6): a short fingerprint of every avatar strip. The strips keep fixed names in public/avatar,
 * so the app asks for `<name>.webp?v=<fingerprint>`: a replaced strip gets a new address and is never played
 * with the timing list of another version.
 */
function avatarHashes(): Record<string, string> {
  const dir = path.resolve(path.dirname(fileURLToPath(import.meta.url)), 'public/avatar');
  if (!fs.existsSync(dir)) return {};
  const out: Record<string, string> = {};
  for (const f of fs.readdirSync(dir).filter((x) => x.endsWith('.webp')).sort()) {
    out[f] = crypto.createHash('sha1').update(fs.readFileSync(path.join(dir, f))).digest('hex').slice(0, 8);
  }
  return out;
}

// base: './' keeps every asset path relative, so the same build works on
// GitHub Pages (/Swechan/), any sub-path and locally. Routing is hash-based.
export default defineConfig(({ command }) => ({
  base: './',
  define: { __AVATAR_HASHES__: JSON.stringify(avatarHashes()) },
  plugins: [react(), assetList, lexicon, stripBlindTests, lazyMotifs],
  // 1.2: large JSON (module index, word pictures, content) is emitted as JSON.parse("…"), which the
  // browser parses much faster than the same data as a JavaScript object literal.
  json: { stringify: true },
  // Kvalitetsplanen A4b: the production build loads the dictionary lazily (lexicon at start, full
  // entries per file); tests, tools and the dev server load everything at once.
  resolve: command === 'build' ? { alias: [{ find: /^\.\/dictionarySource$/, replacement: path.resolve(path.dirname(fileURLToPath(import.meta.url)), 'src/content/dictionarySource.lazy.ts') }] } : undefined,
  build: {
    target: 'es2020',
    sourcemap: false,
    rollupOptions: {
      output: {
        // Separate chunks so app updates don't invalidate cached libraries/content.
        manualChunks(id) {
          if (id.includes('node_modules')) return 'vendor';
          if (id.includes('virtual:swechan-lexicon')) return 'lexicon';
          // Animation player (0.12): its own lazily loaded chunk.
          if (id.includes('/src/ui/anim/')) return 'anim';
          // Face rig + face scenes (0.14): one lazy chunk, loaded when a face visual is shown.
          if (id.includes('/src/ui/face/') || id.includes('/src/content/data/faces/') || id.endsWith('/src/content/faces.ts')) return 'face';
          // Lesson bodies are lazy-loaded: let each become its own chunk (0.4 phase D).
          if (id.includes('/src/content/data/modules/')) return undefined;
          // 24 december: chapter-test texts and the sentence bank, one lazy chunk per file.
          if (id.includes('/src/content/data/chapterTexts/') || id.includes('/src/content/data/sentences/')) return undefined;
          const dict = /\/src\/content\/data\/dictionary\/m-[^/]+\.json$/.test(id);
          // 1.2: one small chunk per dictionary file (was one ~1 MB chunk per subject group), so that a
          // module or a review loads only the entries it needs.
          if (dict) return undefined;
          if (id.includes('/src/content/data/dictionary/')) return 'dict-base';
          if (id.endsWith('/src/content/data/images/wordVisuals.json')) return 'visuals';
          if (id.endsWith('/src/content/data/moduleIndex.json')) return 'module-index';
          if (id.includes('/src/content/data/')) return 'content';
        },
      },
    },
  },
  test: {
    globals: true,
    environment: 'jsdom',
    setupFiles: ['./src/test/setup.ts'],
    css: false,
    // content-wide tests iterate over every module word; they grow with the content
    testTimeout: 60_000,
    // agent worktrees (.claude/worktrees) contain full copies of the repo
    exclude: ['**/node_modules/**', '**/dist/**', '.claude/**'],
  },
}));
