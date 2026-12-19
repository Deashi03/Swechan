/**
 * The rewrite behind the build plugin `swechan-lazy-motifs` (vite.config.ts; 1.20.5, prestanda i modulerna).
 * Turns the tables of word motifs into tables whose drawings are made on first use (src/ui/wordArt/lazyMotifs.ts):
 *   const X: Record<string, Svg> = { 'a': draw(), … }   →   __lazyMotifs({ 'a': () => (draw()), … })
 *   const X: Record<string, Svg> = { ...M1, ...M2 }      →   __mergeMotifs(M1, M2)
 * Only top-level tables with exactly that type and nothing but plain entries (or nothing but spreads) are touched.
 * A file with a top-level `let` (a counter the drawings share) is left as it is. Returns null when nothing changes.
 * Never imported by the app.
 */
import ts from 'typescript';

export function lazyMotifSource(code: string, helperPath: string): string | null {
  if (!code.includes('Record<string, Svg> = {')) return null;
  const sf = ts.createSourceFile('motifs.ts', code, ts.ScriptTarget.ESNext, true, ts.ScriptKind.TS);
  const edits: { pos: number; end: number; text: string }[] = [];
  for (const st of sf.statements) {
    if (!ts.isVariableStatement(st)) continue;
    if (st.declarationList.flags & ts.NodeFlags.Let) return null;
    for (const d of st.declarationList.declarations) {
      const init = d.initializer;
      if (!init || !ts.isObjectLiteralExpression(init) || !d.type || d.type.getText(sf).replace(/\s+/g, '') !== 'Record<string,Svg>' || !init.properties.length) continue;
      const props = init.properties;
      if (props.every((p) => ts.isSpreadAssignment(p) && ts.isIdentifier(p.expression))) {
        edits.push({ pos: init.getStart(sf), end: init.getEnd(), text: `__mergeMotifs(${props.map((p) => (p as ts.SpreadAssignment).expression.getText(sf)).join(', ')})` });
        continue;
      }
      if (!props.every((p) => ts.isPropertyAssignment(p) && (ts.isStringLiteral(p.name) || ts.isIdentifier(p.name)))) continue;
      for (const p of props as ts.NodeArray<ts.PropertyAssignment>) {
        edits.push({ pos: p.initializer.getStart(sf), end: p.initializer.getStart(sf), text: '() => (' });
        edits.push({ pos: p.initializer.getEnd(), end: p.initializer.getEnd(), text: ')' });
      }
      edits.push({ pos: init.getStart(sf), end: init.getStart(sf), text: '__lazyMotifs(' });
      edits.push({ pos: init.getEnd(), end: init.getEnd(), text: ')' });
    }
  }
  if (!edits.length) return null;
  // Applied from the end, so earlier positions stay valid; at the same position the entry added last goes first.
  let out = code;
  edits.map((e, i) => ({ ...e, i })).sort((a, b) => b.pos - a.pos || b.i - a.i).forEach((e) => { out = out.slice(0, e.pos) + e.text + out.slice(e.end); });
  // The import goes last (imports are hoisted), so the line numbers of the file stay the same.
  return `${out}\nimport { lazyMotifs as __lazyMotifs, mergeMotifs as __mergeMotifs } from '${helperPath}';\n`;
}
