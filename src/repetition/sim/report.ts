/** The simulator's report (docs/repetition-sim.md), written by `npm run sim:repetition`. Pure. */
import { meanOf, simulate, type SimOptions, type SimResult } from './simulate';

export type Scenario = { name: string; what: string; options: SimOptions };

export const SCENARIOS: Scenario[] = [
  { name: 'Modul varannan dag, tak 75', what: 'Planens normalfall: 17 ord varannan studiedag i ett halvår.', options: { days: 180, moduleEvery: 2, cap: 75 } },
  { name: 'Modul varje dag, tak 75', what: 'Den som gör en modul om dagen.', options: { days: 180, moduleEvery: 1, cap: 75 } },
  { name: 'Modul varje dag, tak 25', what: 'Standardtaket med en modul om dagen: skulden växer, och det ska synas.', options: { days: 180, moduleEvery: 1, cap: 25 } },
  { name: 'Två vilodagar i veckan', what: 'Modul varannan studiedag, ingen repetition lördag och söndag.', options: { days: 180, moduleEvery: 2, cap: 75, restDays: [5, 6] } },
  { name: 'Slutar med nya ord efter 90 dagar', what: 'Skulden ska krympa när inga nya ord kommer.', options: { days: 180, moduleEvery: 1, cap: 25, stopNewAfter: 90 } },
];

const f1 = (x: number) => x.toFixed(1).replace('.', ',');
const pct = (x: number) => `${Math.round(x * 100)} %`;

export function summarize(r: SimResult) {
  const n = r.days.length;
  const last = r.days[n - 1]!;
  return {
    reviewsFirstMonth: meanOf(r.days, 'done', 0, 30),
    reviewsLastMonth: meanOf(r.days, 'done', n - 30, n),
    debtLastMonth: meanOf(r.days, 'debt', n - 30, n),
    debtPeak: Math.max(...r.days.map((d) => d.debt)),
    cards: last.cards,
    remembered: last.remembered,
    problems: last.problems,
    writtenShare: r.writtenShare,
    againShare: r.againShare,
  };
}

export function buildSimReport(scenarios: Scenario[] = SCENARIOS, date = new Date().toISOString().slice(0, 10)): string {
  const rows = scenarios.map((s) => ({ s, sum: summarize(simulate(s.options)) }));
  const lines = [
    '# Simulering av repetitionsmotorn',
    '',
    `Skriven av \`npm run sim:repetition\` ${date}. Simulatorn (\`src/repetition/sim/\`) kör appens egna regler – FSRS, reglerna S2–S4, övningsvalet per färdighet och dagens urval – mot en simulerad elev. Elevens minne är FSRS med standardparametrar (bästa fallet: schemaläggarens modell stämmer), och att skriva ett ord är lite svårare än att känna igen det (sannolikheten × 0,9). Golv 10 kort om dagen.`,
    '',
    '| Scenario | Repetitioner/dag, första månaden | Repetitioner/dag, sista månaden | Skuld sista månaden (snitt) | Högsta skuld | Kort | Ord som sitter (summa R) | Svåra ord | Skrivövningar | Glömda svar |',
    '|---|---|---|---|---|---|---|---|---|---|',
    ...rows.map(({ s, sum }) => `| ${s.name} | ${f1(sum.reviewsFirstMonth)} | ${f1(sum.reviewsLastMonth)} | ${f1(sum.debtLastMonth)} | ${sum.debtPeak} | ${sum.cards} | ${sum.remembered} | ${sum.problems} | ${pct(sum.writtenShare)} | ${pct(sum.againShare)} |`),
    '',
    '## Scenarierna',
    '',
    ...rows.map(({ s }) => `- **${s.name}.** ${s.what}`),
    '',
    '## Hur siffrorna läses',
    '',
    '- *Skuld* är förfallna kort som inte fick plats under taket den dagen (på vilodagar: alla förfallna).',
    '- *Ord som sitter* är summan av elevens sannolikhet att minnas varje ord den sista dagen.',
    '- *Svåra ord* följer regel S4: minst två "glömt" bland de fem senaste svaren eller fyra glömskor, tills ordet klarats tre gånger i rad.',
    '- Simuleringen är ett bästa fall för minnesmodellen. Verkliga elever avviker; mätpunkterna i varje svar (förutsagt R, stabilitet före, dagar sedan förra) gör att det går att jämföra senare.',
    '',
  ];
  return lines.join('\n');
}
