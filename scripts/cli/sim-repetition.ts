/** npm run sim:repetition [-- --out docs/repetition-sim.md] – simulates the repetition engine (1.3, E0). */
import fs from 'node:fs';
import { buildSimReport } from '../../src/repetition/sim/report';
import { args } from './_shared';

const a = args();
const out = a.includes('--out') ? a[a.indexOf('--out') + 1]! : 'docs/repetition-sim.md';
const md = buildSimReport();
fs.writeFileSync(out, md);
console.log(md);
console.log(`Skrev ${out}`);
