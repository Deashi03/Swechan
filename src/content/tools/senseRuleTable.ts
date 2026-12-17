/**
 * 1.17 del 4 (punkt 7): per-form rules for the most frequent risky words (om, för, var, vad, jag, vara, så, utan …).
 * Each rule looks at the words right before and after and answers only when they decide the sense; `null` sends
 * the word to the reading queue, `undefined` leaves it to the generic rules. The answers of the rules are checked
 * by reading a sample in context (docs/LINKS.md).
 */
import { NO_LINK } from '../../dictionary/segmentText';
import type { RuleCtx } from './senseRules';

/** Subject pronouns (never object forms: för mig is a preposition). */
const SUBJ = new Set(['jag', 'du', 'han', 'hon', 'hen', 'vi', 'ni', 'de', 'dom', 'man', 'den', 'det', 'detta', 'denna', 'någon', 'något', 'ingen', 'inget', 'alla', 'många', 'flera', 'båda', 'allt']);
const PERS = new Set(['jag', 'du', 'han', 'hon', 'hen', 'vi', 'ni', 'de', 'dom', 'man']);
const NUM = new Set(['en', 'ett', 'två', 'tre', 'fyra', 'fem', 'sex', 'sju', 'åtta', 'nio', 'tio', 'elva', 'tolv', 'femton', 'tjugo', 'trettio', 'fyrtio', 'femtio', 'hundra', 'tusen', 'några', 'par', 'många', 'flera', 'ett', 'halv', 'halvt', 'en', 'någon', 'ungefär', 'drygt', 'knappt', 'nästan', 'över', 'cirka']);
const TIME = /^(sekund(er|en)?|minut(er|en)?|timm(e|ar|en)|dag(ar|en)?|veck(a|or|an)|månad(er|en)?|år(et)?|stund(en)?|kvart(en)?|tid|helg(en)?|sommar(en)?|vinter(n)?|höst(en)?|vår(en)?|natt(en)?|kväll(en)?|morgon(en)?|decennium|sekel)$/;
const DET = new Set(['en', 'ett', 'den', 'det', 'de', 'denna', 'detta', 'dessa', 'varje', 'någon', 'något', 'några', 'ingen', 'inget', 'inga', 'min', 'mitt', 'mina', 'din', 'ditt', 'dina', 'sin', 'sitt', 'sina', 'hans', 'hennes', 'deras', 'vår', 'vårt', 'våra', 'er', 'ert', 'era', 'samma', 'alla', 'flera', 'många', 'två', 'tre', 'fyra', 'fem', 'första', 'andra', 'nästa', 'sista', 'hela', 'varenda', 'vilken', 'vilket', 'vilka']);
const MODAL = new Set(['att', 'kan', 'kunde', 'ska', 'skulle', 'vill', 'ville', 'måste', 'får', 'fick', 'brukar', 'borde', 'bör', 'behöver', 'behövde', 'försöker', 'försökte', 'slipper', 'hinner', 'vågar', 'tänker', 'lär', 'kommer', 'orkar', 'verkar', 'råkar', 'låt', 'inte', 'kunna', 'vilja', 'få']);
const NEG = new Set(['inte', 'aldrig', 'ingen', 'inget', 'inga', 'varken', 'knappast', 'ej']);
/** Finite verb forms of verbs that have no entry yet (the dictionary's verbs are added in `isFinite`). */
const FINITE_CORE = new Set(('är var har hade kan kunde ska skulle vill ville måste får fick blir blev går gick kommer kom gör gjorde säger sa sade ' +
  'tar tog ser såg finns fanns står stod ligger låg sitter satt vet visste tycker tyckte tror trodde behöver behövde brukar brukade borde bör verkar ' +
  'heter hette känns kändes ger gav hjälper hjälpte vore lär låter lät slutar slutade börjar började regnar snöar blåser händer hände betyder betydde ' +
  'menar menade vinner vann förlorar hinner hann orkar orkade försöker försökte hittar hittade glömmer glömde frågar frågade svarar svarade äter åt ' +
  'dricker drack sover sov bor bodde jobbar jobbade arbetar arbetade läser läste skriver skrev pratar pratade talar talade lyssnar lyssnade kör körde ' +
  'åker åkte reser reste flyger flög springer sprang väljer valde vet kostar kostade räcker räckte passar passade fungerar fungerade gäller gällde ' +
  'blev mår mådde lever levde dör dog känner kände ringer ringde träffar träffade stänger stängde öppnar öppnade bär bar skickar skickade').split(' '));

/** Frequent core adjectives without an entry (all forms are derived: lång, långt, långa). */
const ADJ_BASE = ('stor liten lång kort hög låg ny gammal ung bra dålig god varm kall het sval dyr billig lätt svår enkel tung snabb långsam ' +
  'stark svag tjock tunn bred smal djup grund mjuk hård fin ful vacker glad ledsen arg trött sjuk frisk rädd säker osäker farlig viktig vanlig ' +
  'ovanlig vanlig möjlig omöjlig nödvändig noggrann tydlig otydlig nära lik olik rolig tråkig konstig svår ren smutsig torr våt blöt tom full ' +
  'öppen stängd tidig sen klar mörk ljus röd grön blå gul svart vit grå brun rosa lila ren fri rik fattig stolt nöjd lugn tyst hög stilla ' +
  'känslig skarp slö rak böjd platt rund jämn ojämn sur söt salt bitter stark fet mager tät gles hel halv trasig snäll elak modig dum ' +
  'klok smart flitig lat sjuk duktig noga försiktig vänlig artig ärlig sann falsk egen enda ensam själv rätt fel bekväm obekväm populär ' +
  'privat offentlig allmän särskild speciell vanlig vild tam gammaldags modern dyr effektiv aktiv passiv naturlig konstgjord lokal global').split(' ');
const ADJ = new Set(ADJ_BASE.flatMap((a) => [a, a.endsWith('d') ? `${a.slice(0, -1)}t` : `${a}t`, `${a}a`, `${a}are`, `${a}ast`]).concat(['stort', 'små', 'gott', 'nytt', 'högt', 'långt', 'gamla', 'äldre', 'större', 'mindre', 'bättre', 'sämre', 'högre', 'lägre', 'längre', 'mer', 'mest', 'fler', 'flest', 'tidigt', 'sent', 'mycket', 'lite', 'ofta', 'sällan', 'nog', 'länge', 'fort', 'snabbt', 'långsamt', 'litet', 'lilla', 'små', 'gott', 'nytt', 'unga', 'stora', 'största', 'minsta', 'bästa', 'sämsta', 'äldsta', 'yngsta', 'yngre']));
/** Function words (a word that is not one of these, a verb form or punctuation is a content word). */
const FUNC = new Set(('och eller men som att i på till från med av för om vid under över efter mot genom hos utan när så inte är var har ' +
  'hade kan ska vill får blir den det de en ett dem sig sin sitt sina han hon hen vi ni jag du man där här då nu också bara även redan ' +
  'eftersom innan medan tills fast trots både varken samt än vad hur varför vem vilken vilket vilka alla allt mycket lite').split(' '));

type W = { text: string; lower: string; sentenceStart: boolean; comma: boolean };

class View {
  constructor(readonly ctx: RuleCtx) {}
  get ws(): W[] { return this.ctx.risk.words; }
  get w(): number { return this.ctx.risk.w; }
  at(k: number): string { return this.ws[this.w + k]?.lower ?? ''; }
  raw(k: number): string { return this.ws[this.w + k]?.text ?? ''; }
  /** Is there no more word in the sentence after offset k? */
  endAfter(k: number): boolean { const nx = this.ws[this.w + k + 1]; return !nx || nx.sentenceStart; }
  get start(): boolean { return this.ws[this.w]!.sentenceStart; }
  /** A comma right before the word at offset k. */
  comma(k = 0): boolean { return !!this.ws[this.w + k]?.comma; }
  /** The text is a dictionary definition and this is its first word (definitions of verbs start with the infinitive). */
  get defStart(): boolean { return this.w === 0 && this.ctx.key === 'def'; }
  /** The words of the sentence before the risky word. */
  before(): string[] {
    const out: string[] = [];
    for (let i = this.w - 1; i >= 0; i--) { out.unshift(this.ws[i]!.lower); if (this.ws[i]!.sentenceStart) break; }
    return this.ws[this.w]!.sentenceStart ? [] : out;
  }
  has(entryId: string): boolean { return this.ctx.risk.options.some((o) => o.entryId === entryId); }
  own(entryId: string): boolean { return this.ctx.own.has(entryId); }
  pos(word: string): Set<string> {
    const out = new Set<string>();
    if (!word) return out;
    for (const id of this.lookup(word)) { const e = this.ctx.repo.getLexEntry(id); if (e) out.add(e.pos); }
    return out;
  }
  lookup(word: string): string[] { return lexIndex(this.ctx).get(word) ?? []; }
  isFinite(word: string): boolean { return FINITE_CORE.has(word) || finiteForms(this.ctx).has(word); }
  isNoun(word: string): boolean { return this.pos(word).has('noun') || /^[A-ZÅÄÖ]/.test(word); }
  isAdj(word: string): boolean { const p = this.pos(word); return ADJ.has(word) || p.has('adjective') || p.has('adverb'); }
  /** A noun or an adjective (not a function word, verb form or punctuation): "en kort [tid]". */
  isContent(k: number): boolean { const x = this.at(k); return !!x && !FUNC.has(x) && !this.isFinite(x) && !(this.ws[this.w + k]?.sentenceStart); }
  /** A subject followed by a finite verb starts at offset k (a clause: om hon kommer, för det är kallt). */
  clauseAt(k: number): boolean {
    const s = this.at(k);
    if (!s) return false;
    const subj = !['vilken', 'vilket', 'vilka', 'hur', 'vad', 'varför', 'när', 'var', 'vem', 'vems'].includes(s) && (SUBJ.has(s) || DET.has(s) || (this.isContent(k) && !this.isFinite(s)));
    if (!subj) return false;
    for (let j = k + 1; j <= k + 4; j++) {
      if (this.ws[this.w + j]?.sentenceStart || this.ws[this.w + j]?.comma) return false;
      const x = this.at(j);
      if (!x) return false;
      if (this.isFinite(x) && !(DET.has(s) && j === k + 1 && this.pos(x).has('noun'))) return true;
      if (['inte', 'också', 'bara', 'redan', 'alltid', 'aldrig', 'ofta', 'ju', 'nog', 'själv', 'själva', 'verkligen', 'faktiskt', 'gärna', 'snart', 'fortfarande'].includes(x)) continue;
      if (SUBJ.has(s) && !DET.has(s)) return false; // a pronoun subject: the verb comes right after
      if (j - k <= 2 && (this.isContent(j) || DET.has(x))) continue; // en balk, skruvens huvud, de flesta barn
      return false;
    }
    return false;
  }
  /** The single-word sense with this id is among the options. */
  pick(senseId: string): string | null { return this.ctx.risk.options.some((o) => o.n === 1 && o.entryId === entryOf(senseId)) ? senseId : null; }
}

/** The sense a link opens when the sentence does not say more: the text's own sense, else the first in display order. */
export function firstSense(e: { senses: { id: string; order?: number }[] }, prefer?: string): string {
  if (prefer && e.senses.some((s) => s.id === prefer)) return prefer;
  const ordered = [...e.senses].sort((a, b) => (a.order ?? 99) - (b.order ?? 99));
  return ordered[0]!.id;
}

function entryOf(senseId: string): string { return `e.${senseId.slice(2, senseId.lastIndexOf('.'))}`; }

let lexCache: Map<string, string[]> | null = null;
let finiteCache: Set<string> | null = null;
function lexIndex(ctx: RuleCtx): Map<string, string[]> {
  if (lexCache) return lexCache;
  lexCache = new Map();
  const add = (f: string, id: string) => { const k = f.toLowerCase(); const l = lexCache!.get(k); if (l) { if (!l.includes(id)) l.push(id); } else lexCache!.set(k, [id]); };
  for (const e of ctx.repo.lexicon) {
    if (e.lemma.includes(' ')) continue;
    add(e.lemma, e.id);
    const inf = e.inflection as unknown as Record<string, unknown>;
    for (const v of Object.values(inf)) if (typeof v === 'string' && !v.includes(' ')) add(v, e.id);
  }
  return lexCache;
}
function finiteForms(ctx: RuleCtx): Set<string> {
  if (finiteCache) return finiteCache;
  finiteCache = new Set();
  for (const e of ctx.repo.lexicon) {
    if (e.inflection.kind !== 'verb' || e.lemma.includes(' ')) continue;
    finiteCache.add(e.inflection.present.toLowerCase());
    finiteCache.add(e.inflection.past.toLowerCase());
  }
  return finiteCache;
}

/** Pairs: keep the expression (sense of the pair) or read the first word alone. */
function pairOrSplit(v: View, keep: boolean): string | null {
  const longest = v.ctx.risk.options[0]!;
  if (keep) { const e = v.ctx.repo.getLexEntry(longest.entryId); return e ? firstSense(e) : null; }
  let singles = v.ctx.risk.options.filter((o) => o.n === 1);
  // A verb expression read word by word: the first word is the verb (ligger i Stockholm: låg is not the adjective).
  if (v.ctx.repo.getLexEntry(longest.entryId)?.pos === 'verb') singles = singles.filter((o) => v.ctx.repo.getLexEntry(o.entryId)?.pos === 'verb');
  if (!singles.length) return NO_LINK;
  if (singles.length === 1) { const e = v.ctx.repo.getLexEntry(singles[0]!.entryId); return e ? firstSense(e, v.ctx.ownSense) : null; }
  return null;
}

const DEVICES = new Set(['datorn', 'dator', 'teven', 'tv', 'tv:n', 'lampan', 'radion', 'ljuset', 'strömmen', 'telefonen', 'mobilen', 'maskinen', 'ugnen', 'spisen', 'förstärkaren', 'apparaten', 'motorn', 'fläkten', 'skärmen', 'värmen', 'musik', 'musiken', 'kaffe', 'kaffet', 'vattnet', 'tvättmaskinen', 'diskmaskinen', 'högtalaren', 'den', 'det']);
const PREP_NEXT = new Set(['i', 'på', 'till', 'från', 'med', 'av', 'vid', 'under', 'över', 'genom', 'mot', 'för', 'om', 'efter', 'hos', 'bakom', 'framför', 'bredvid', 'utanför', 'inne', 'ute']);

type Rule = (v: View) => string | null | undefined;

const RULES: Record<string, Rule> = {
  om: (v) => {
    { const b = v.before().slice(-3); if (b.some((x) => /^(tycker|tyckte|tycka|tyckt|tyck|ber|bad|be|bett|bedja)$/.test(x)) && /^(tycker|tyckte|tycka|tyckt|tyck|ber|bad|be|bett|bedja|inte|också|mest|verkligen|mycket|jättemycket|alltid|ofta|nog|själv|henne|honom|dem|mig|dig|oss|er|man|hon|han|jag|du|vi|ni|de|hen|ju|faktiskt)$/.test(v.at(-1))) return NO_LINK; }
    if (v.at(1) === 'igen' || (v.at(-1) === 'och' && v.at(-2) === 'om') || (v.at(1) === 'och' && v.at(2) === 'om')) return 's.om.4';
    if (['börja', 'börjar', 'började', 'börjat', 'byta', 'byter', 'bytte', 'bytt', 'göra', 'gör', 'gjorde', 'gjort', 'tänka', 'tänker', 'tänkte', 'tänkt', 'skriva', 'skriver', 'skrev', 'räkna', 'räknar', 'bygga', 'bygger', 'byggde', 'byggt', 'starta', 'startar'].includes(v.at(-1)) && (v.endAfter(0) || ['till', 'från', 'det', 'den', 'helt', 'allt'].includes(v.at(1)))) return 's.om.4';
    if ((NUM.has(v.at(1)) || /^[0-9]/.test(v.raw(1))) && (TIME.test(v.at(2)) || TIME.test(v.at(3))) && !v.clauseAt(1)) return 's.om.2';
    if (v.at(1) === 'en' && v.at(2) === 'stund') return 's.om.2';
    if (/^(dagen|veckan|året|månaden|timmen|kvällen|morgonen|natten|sommaren|vintern|hösten|våren|helgen|minuten|sekunden|dygnet)$/.test(v.at(1)) && !v.clauseAt(1)) return 's.om.3';
    if (['halsen', 'axlarna', 'midjan', 'handleden', 'benen'].includes(v.at(1)) || ['runt', 'kring'].includes(v.at(-1))) return 's.om.5';
    if (v.at(-1) === 'gott' || v.at(-1) === 'ont') return 's.om.1';
    // Om …: (a definition that says what the word is about) – a preposition.
    if (v.start && v.ws.slice(v.w + 1, v.w + 5).some((t) => t.sentenceStart) && !v.clauseAt(1)) return 's.om.1';
    if (v.clauseAt(1)) {
      if (v.w > 0 && !v.start && !v.comma() && v.isContent(-1) && !v.isFinite(v.at(-1)) && !/^(se|ser|såg|vet|veta|visste|visa|visar|visade|undra|undrar|undrade|fråga|frågar|frågade|kolla|kollar|testa|testar|pröva|prövar|avgöra|avgör|bestämma|bestämmer|kontrollera|kontrollerar|märka|märker|osäker|osäkra|tveksam|bara|även|särskilt|speciellt|framför|utom|ens)$/.test(v.at(-1))) return null;
      if (/^(fråg|undr|osäker|tveksam|vet$|veta$|visste|kolla|testa|pröva|se$|ser$|såg$|bestäm|märk|kontroll|avgör|undersök|visa)/.test(v.at(-1))) return 's.om-conjunction.2';
      return 's.om-conjunction.1';
    }
    if (v.start) return null;
    return 's.om.1';
  },
  för: (v) => {
    const n1 = v.at(1);
    const after = v.ws.slice(v.w + 1, v.w + 7).map((t) => t.lower);
    if (after.includes('sedan') && after.indexOf('sedan') <= 4 && (NUM.has(n1) || /^[0-9]/.test(v.raw(1)) || ['länge', 'mycket', 'ett', 'en', 'några', 'många', 'flera'].includes(n1))) return 's.för.3';
    if (v.ctx.own.has('e.föra') || v.ctx.own.has('e.för-noun')) return null;
    if (v.comma() && v.clauseAt(1)) return 's.för-conjunction.1';
    if (v.comma() && ['då', 'annars', 'sedan', 'här', 'där', 'nu', 'ibland', 'oftast', 'i', 'på'].includes(n1) && v.isFinite(v.at(2))) return 's.för-conjunction.1';
    if (v.start && v.clauseAt(1) && PERS.has(n1)) return 's.för-conjunction.1';
    if (n1 === 'för' || v.at(-1) === 'för') return null;
    // för stor / för länge – too; a noun after it makes it "for" (för stora företag), and många/få/mycket are read.
    if (v.isAdj(n1) && !(v.isContent(2) && !v.isAdj(v.at(2)) && !v.endAfter(1))) return 's.för.2';
    if (v.isAdj(n1)) return ['många', 'få', 'mycket', 'lite', 'fler', 'mer'].includes(n1) ? null : 's.för.1';
    if (PERS.has(v.at(-1)) && !v.start && !v.comma()) return null; // hon för (föra) – read in context
    if (/^[A-ZÅÄÖ]/.test(v.raw(-1)) && !v.ws[v.w - 1]?.sentenceStart && !DET.has(n1) && !v.isContent(1)) return null;
    return 's.för.1';
  },
  var: (v) => {
    if (v.own('e.var-sår')) return null;
    const n1 = v.at(1);
    if (n1 === 'och' && v.at(2) === 'en') return 's.var.2';
    if (/^(tredje|fjärde|femte|sjätte|sjunde|åttonde|nionde|tionde|annan|annat|femtonde|tjugonde|hundrade)$/.test(n1)) return 's.var.2';
    if (v.start && (v.isFinite(n1) || n1 === 'finns' || n1 === 'ligger') && !['är'].includes('')) {
      // Var bor du? / Var ligger … – where. (Var är … is also where.)
      return 's.var.1';
    }
    if (v.start && (v.isAdj(n1) || ['inte', 'snäll', 'tyst', 'försiktig', 'så'].includes(n1)) && v.ws.slice(v.w).some((t) => t.text.includes('!'))) return 's.vara.1';
    const prev = v.at(-1);
    if (/^(vet|visste|veta|undrar|undrade|fråga|frågar|frågade|se|ser|såg|visa|visar|visade|berätta|berättar|berättade|hitta|hittar|minns|glömt|glömde|kolla|ta reda)$/.test(prev) && v.clauseAt(1)) return 's.var.1';
    if (prev === 'och' && v.at(-2) === 'här') return 's.var.1';
    if (!v.start && v.clauseAt(1) && !SUBJ.has(prev)) return 's.var.1';
    if (!v.start) return 's.vara.1';
    // Sentence start: Var det … / Var försiktig – read in context.
    return null;
  },
  vad: (v) => {
    if (v.own('e.vad-kropp')) return null;
    const sentence = v.ws.slice(v.w);
    if (v.start && v.isAdj(v.at(1)) && !v.isFinite(v.at(1))) return 's.vad.3';
    if (['gör', 'göra', 'gjorde', 'säger', 'sa', 'äter', 'köper', 'tar', 'får', 'allt'].includes(v.at(-1))) return 's.vad.2';
    void sentence;
    return 's.vad.1';
  },
  jag: (v) => (['ett', 'sitt', 'mitt', 'ditt', 'vårt', 'ert', 'hans', 'hennes', 'deras', 'eget', 'det', 'starkt', 'svagt', 'inre', 'nya'].includes(v.at(-1)) && !v.isFinite(v.at(1)) ? (v.has('e.jag') ? 's.jag.1' : null) : 's.jag-pronomen.1'),
  vara: (v) => {
    const p = v.at(-1);
    if (['en', 'varje', 'någon', 'ingen', 'denna', 'samma', 'annan', 'ny', 'sådan', 'billig', 'dyr', 'viss', 'farlig', 'importerad', 'svensk'].includes(p) || (v.isAdj(p) && !['mycket', 'lite', 'ofta', 'nog', 'länge'].includes(p) && /(ig|isk|ad|en|ande|ende)$/.test(p))) return 's.vara-produkt.1';
    if (v.own('e.vara-produkt') && !MODAL.has(p) && !['kan', 'ska', 'måste', 'att'].includes(p)) return null;
    return 's.vara.1';
  },
  varan: () => 's.vara-produkt.1',
  så: (v) => {
    if (v.own('e.så-verb')) return null;
    const n1 = v.at(1), p = v.at(-1);
    if (['här', 'där'].includes(n1)) return 's.så.2';
    if (v.isAdj(n1) && !v.clauseAt(1)) return 's.så.1';
    if (v.endAfter(0)) return 's.så.2';
    if (v.comma() && v.clauseAt(1)) return 's.så-conjunction.1';
    if (v.comma() && v.isFinite(n1)) return 's.så.3';
    if (/^(gör|göra|gjorde|gjort|säger|sa|sade|säga|tror|trodde|tycker|tyckte|heter|kallas|kallade|kallar|kalla|står|stod|ser|såg|låter|lät)$/.test(p) && !v.clauseAt(1)) return 's.så.2';
    if (p === 'och' && v.isFinite(n1)) return 's.så.3';
    if (!v.start && v.clauseAt(1) && !v.isContent(-1)) return 's.så-conjunction.1';
    return null;
  },
  utan: (v) => {
    const before = v.before();
    const neg = before.some((x) => NEG.has(x));
    if (!neg) return 's.utan.1';
    if (v.at(1) === 'att') return 's.utan.1';
    if (v.comma() || v.clauseAt(1) || v.isFinite(v.at(1)) || ['också', 'även', 'snarare', 'tvärtom'].includes(v.at(1))) return 's.utan-conjunction.1';
    return null;
  },
  runt: (v) => {
    if (NUM.has(v.at(1)) || /^[0-9]/.test(v.raw(1)) || ['klockan', 'hundra', 'tusen'].includes(v.at(1))) return 's.runt.2';
    if (['är', 'var', 'blir', 'blev', 'helt', 'ett', 'så', 'mer'].includes(v.at(-1)) && (v.endAfter(0) || ['och', 'men', 'som'].includes(v.at(1)))) return 's.rund.1';
    return 's.runt.1';
  },
  kort: (v) => {
    const p = v.at(-1);
    if (v.own('e.korta') || v.own('e.kort')) return null;
    if (['för', 'så', 'väldigt', 'ganska', 'mycket', 'lite', 'är', 'var', 'blir', 'blev', 'helt', 'alldeles', 'rätt', 'mer'].includes(p) || v.at(1) === 'sagt') return 's.kort-adj.1';
    if (v.isContent(1) && !PREP_NEXT.has(v.at(1))) return 's.kort-adj.1';
    if (/^(redogör|berätta|berättar|förklara|förklarar|beskriv|beskriver|svara|svarar|sammanfatta|sammanfattar)/.test(p)) return 's.kort-adj.1';
    if (['med', 'ett', 'kortet', 'sitt', 'mitt', 'ditt', 'hennes', 'hans', 'nytt', 'varje', 'inget', 'samma', 'vårt', 'deras', 'något', 'emot', 'inte', 'ger', 'skickar', 'skriver', 'köper', 'tar', 'visar', 'drar', 'blandar', 'delar'].includes(p) && !v.isContent(1)) return 's.kort.1';
    return null;
  },
  korta: (v) => (['att', 'kan', 'ska', 'måste', 'vill', 'kunde', 'skulle', 'behöver'].includes(v.at(-1)) ? 's.korta.1' : v.own('e.korta') ? null : 's.kort-adj.1'),
  delar: (v) => {
    const p = v.at(-1), n1 = v.at(1);
    if (n1 === 'av' || DET.has(p) || NUM.has(p) || v.isAdj(p) || ['i', 'två', 'tre', 'olika', 'flera', 'alla', 'andra', 'vissa', 'många', 'och', 'eller', 'nya', 'gamla', 'små', 'stora', 'lösa', 'rörliga', 'viktiga', 'inre', 'yttre'].includes(p)) return v.own('e.dela') ? null : 's.del.1';
    if (PERS.has(p) || PERS.has(n1) || ['upp', 'ut', 'in', 'med', 'sig', 'på'].includes(n1) || p === 'som') return v.own('e.del') ? null : 's.dela.1';
    if (v.isFinite(n1)) return 's.del.1';
    return null;
  },
  delarna: () => 's.del.1',
  fast: (v) => {
    if (v.own('e.fast-conjunction')) return null;
    if ((v.comma() || v.start) && (v.clauseAt(1) || v.isFinite(v.at(2)))) return 's.fast-conjunction.1';
    if (v.comma() && v.at(1) === 'det') return 's.fast-conjunction.1';
    if (!v.comma() && (v.isFinite(v.at(-1)) || /^(sitta|suttit|hålla|hållit|fastna|stå|sätta|satt|binda|bundit|låsa|låst|skruva|skruvat|limma|limmat|spika|spikat|spänna|spände|spänner|spänt|löda|löder|lödde|frysa|fryser|frös|fruset|hårdare|hårt|ordentligt|bli|vara|ha|fäst|klistra|knyta|knyter|knöt|tejpa|sydd|sy|syr|nita|fixera|kila)$/.test(v.at(-1))) && !v.isContent(1)) return 's.fast.2';
    return null;
  },
  rätt: (v) => {
    const p = v.at(-1), n1 = v.at(1);
    if (v.own('e.rätt')) return null;
    if (v.isAdj(n1) && !v.isContent(2) && ['bra', 'mycket', 'lätt', 'svårt', 'stor', 'stort', 'ofta', 'länge', 'långt', 'snabbt', 'vanligt', 'vanlig', 'nöjd', 'trött', 'kallt', 'varmt', 'roligt', 'dyrt', 'billigt', 'enkelt', 'säker', 'säkert', 'nära', 'många', 'lite', 'fint', 'gott', 'skönt', 'ny', 'nytt', 'gammal', 'liten', 'små', 'svår', 'lika'].includes(n1)) return 's.rätt-adverb.1';
    if (['till', 'att'].includes(n1) && !['är', 'var', 'blir', 'det'].includes(p)) return 's.rätt.2';
    if (v.isContent(1) && !PREP_NEXT.has(n1) && !['och', 'eller', 'men'].includes(n1)) return 's.rätt-adj.1';
    if (['är', 'var', 'blir', 'blev', 'helt', 'det', 'inte', 'vara', 'bli'].includes(p)) return 's.rätt-adj.1';
    if ((v.endAfter(0) || v.comma(1) || ['och', 'när', 'på', 'i', 'om', 'med', 'från', 'igen', 'nu', 'direkt'].includes(n1)) && (v.isFinite(p) || /^(göra|svara|räkna|stava|uttala|gissa|tänka|sjunga|hitta|allt|gör|gjorde)$/.test(p))) return 's.rätt-adverb.2';
    return null;
  },
  ljus: (v) => {
    const p = v.at(-1);
    if (['är', 'var', 'blir', 'blev', 'så', 'mer', 'väldigt', 'ganska', 'helt', 'för'].includes(p) && !v.isContent(1)) return 's.ljus.1';
    if (v.isContent(1) && !['ljus', 'och', 'eller'].includes(v.at(1)) && !v.isFinite(v.at(1)) && !['solens', 'det', 'de', 'starkt', 'mycket', 'lite', 'synligt', 'synliga'].includes(p)) return null;
    return 's.ljus-noun.1';
  },
  lever: (v) => (v.own('e.lever') || ['levern', 'en', 'min', 'din', 'hans', 'hennes', 'och', 'i'].includes(v.at(-1)) ? null : 's.leva.1'),
  min: (v) => (v.own('e.min-ansikte') || ['en', 'sur', 'glad', 'allvarlig', 'förvånad', 'ledsen', 'arg', 'god'].includes(v.at(-1)) ? null : 's.min.1'),
  åker: (v) => (v.own('e.åker') || ['en', 'på', 'stora', 'över', 'bondens', 'sin', 'hans', 'från'].includes(v.at(-1)) ? null : 's.åka.1'),
  väg: (v) => (v.own('e.väga') && PERS.has(v.at(-1)) ? null : (v.has('e.väg') ? (['visa', 'visar', 'fråga', 'frågar', 'hitta', 'hittar', 'enkel', 'annan', 'ny', 'bästa'].some((x) => v.before().includes(x)) ? 's.väg.2' : 's.väg.1') : null)),
  vägar: () => 's.väg.1',
  såg: (v) => (['en', 'med', 'sin', 'elektrisk', 'ett'].includes(v.at(-1)) || v.own('e.såg') ? null : 's.se.1'),
  framför: (v) => (v.own('e.framföra') || (PERS.has(v.at(-1)) && !DET.has(v.at(1))) ? null : 's.framför.1'),
  inför: (v) => (v.own('e.införa') || PERS.has(v.at(-1)) || ['regeringen', 'staten', 'kommunen', 'skolan', 'riksdagen', 'man', 'företaget', 'landet'].includes(v.at(-1)) ? null : 's.inför.1'),
  slutet: (v) => (['ett', 'är', 'var', 'helt', 'blir'].includes(v.at(-1)) && !['av', 'på'].includes(v.at(1)) ? null : 's.slut.1'),
  bär: (v) => (PERS.has(v.at(-1)) || ['upp', 'ut', 'in', 'hem', 'på', 'med', 'iväg', 'bort', 'fram', 'ner', 'runt', 'omkring', 'över'].includes(v.at(1)) || /^[A-ZÅÄÖ]/.test(v.raw(-1)) ? 's.bära.1' : ['plockar', 'plocka', 'äter', 'äta', 'med', 'och', 'några', 'röda', 'blå', 'söta', 'giftiga', 'färska', 'frysta'].includes(v.at(-1)) ? 's.bär.1' : null),
  exakt: (v) => (v.start && v.endAfter(0) ? 's.exakt-interj.1' : 's.exakt.1'),
  val: (v) => (v.own('e.val-djur') ? null : /rösta|parti|riksdag|kommun|valdag|valet|röst|kandidat|demokrati/.test(v.ws.map((t) => t.lower).join(' ')) ? 's.val.2' : 's.val.1'),
  bo: (v) => (v.own('e.bo-noun') ? null : ['ett', 'sitt', 'fågelns', 'nytt', 'boet', 'stort', 'litet', 'eget', 'tomt', 'gammalt'].includes(v.at(-1)) || (DET.has(v.at(-1)) && v.at(-1) !== 'att') || (v.isAdj(v.at(-1)) && !v.ws[v.w - 1]!.sentenceStart) ? (v.has('e.bo-noun') ? 's.bo-noun.1' : null) : 's.bo.1'),
  tro: (v) => (['att', 'kan', 'ska', 'inte', 'måste', 'vill', 'skulle', 'kunde', 'börjar', 'svårt', 'tro', 'jag', 'du', 'vi'].includes(v.at(-1)) || v.at(1) === 'att' || v.at(1) === 'på' ? 's.tro-verb.1' : ['sin', 'en', 'kristen', 'egen', 'stark', 'hans', 'hennes', 'deras'].includes(v.at(-1)) ? 's.tro.1' : null),
  stänger: (v) => (v.own('e.stång') ? null : 's.stänga.1'),
  ring: (v) => (v.start || v.at(-1) === 'och' ? (v.own('e.ring') ? null : 's.ringa.1') : ['en', 'ett', 'sin', 'min', 'guld', 'stor', 'liten'].includes(v.at(-1)) ? null : null),
  ringer: () => 's.ringa.1',
  träffar: (v) => (PERS.has(v.at(-1)) || /^[A-ZÅÄÖ]/.test(v.raw(-1)) || DET.has(v.at(1)) ? 's.träffa.1' : null),
  fiskar: (v) => (PERS.has(v.at(-1)) ? (v.own('e.fiska') ? null : 's.fiska.1') : DET.has(v.at(-1)) || NUM.has(v.at(-1)) || v.pos(v.at(-1)).has('adjective') || ['och', 'som', 'av', 'med', 'efter'].includes(v.at(-1)) ? 's.fisk.1' : null),
  fisken: () => 's.fisk.1',
  tänder: (v) => (PERS.has(v.at(-1)) || ['ljus', 'lampan', 'ljuset', 'en', 'eld'].includes(v.at(1)) ? null : 's.tand.1'),
  tunga: (v) => (['en', 'sin', 'min', 'din', 'hans', 'hennes', 'räcker', 'bränner'].includes(v.at(-1)) ? (v.has('e.tunga') ? 's.tunga.1' : null) : v.isContent(1) || ['är', 'var', 'blir', 'så', 'för', 'mycket', 'väldigt', 'de'].includes(v.at(-1)) ? 's.tung.1' : null),
  tankar: (v) => (v.own('e.tanka') || PERS.has(v.at(-1)) || PERS.has(v.at(1)) || (/^[A-ZÅÄÖ]/.test(v.raw(1)) && v.isContent(1)) || (/^[A-ZÅÄÖ]/.test(v.raw(-1)) && !v.ws[v.w - 1]!.sentenceStart) ? null : 's.tanke.1'),
  droppar: (v) => (v.own('e.droppa') || PERS.has(v.at(-1)) || PERS.has(v.at(1)) || (/^[A-ZÅÄÖ]/.test(v.raw(1)) && v.isContent(1)) || (/^[A-ZÅÄÖ]/.test(v.raw(-1)) && !v.ws[v.w - 1]!.sentenceStart) ? null : 's.droppe.1'),
  sår: (v) => (v.own('e.så-verb') || PERS.has(v.at(-1)) || PERS.has(v.at(1)) || (/^[A-ZÅÄÖ]/.test(v.raw(1)) && v.isContent(1)) || (/^[A-ZÅÄÖ]/.test(v.raw(-1)) && !v.ws[v.w - 1]!.sentenceStart) ? null : 's.sår.1'),
  lärt: (v) => (['har', 'hade', 'ha', 'att'].includes(v.at(-1)) || v.at(1) === 'sig' || v.at(1) === 'mig' || v.at(1) === 'oss' ? 's.lära.1' : null),
  fria: (v) => (['att', 'kan', 'ska', 'ville'].includes(v.at(-1)) || v.at(1) === 'till' ? 's.fria.1' : 's.fri.1'),
  fritt: () => 's.fri.1',
  fint: (v) => (v.own('e.fint') ? null : 's.fin.1'),
  bred: (v) => (['att', 'kan', 'ska'].includes(v.at(-1)) || v.at(1) === 'smör' ? null : 's.bred.1'),
  blöt: () => 's.blöt.1',
  blött: () => 's.blöt.1',
  blöta: (v) => (['att', 'kan', 'ska', 'måste'].includes(v.at(-1)) || v.own('e.blöta') ? null : 's.blöt.1'),
  söta: (v) => (['att', 'kan', 'ska', 'måste'].includes(v.at(-1)) || v.own('e.söta') ? null : 's.söt.1'),
  låga: (v) => (v.own('e.låga') || ['en', 'som', 'med', 'liten', 'blå', 'öppen'].includes(v.at(-1)) ? null : 's.låg.1'),
  stöd: (v) => (v.own('e.stödja') ? null : 's.stöd.1'),
  slut: (v) => (v.has('e.slut') ? 's.slut.1' : undefined),
  ordnar: (v) => (v.own('e.orden') ? null : 's.ordna.1'),
  orden: (v) => (v.own('e.orden') ? null : v.has('e.ord') ? 's.ord.1' : null),
  särskilt: (v) => (['har', 'hade', 'ha', 'kan'].includes(v.at(-1)) ? null : 's.särskilt.1'),
  trä: (v) => (v.own('e.trä-verb') || ['att', 'kan', 'ska', 'måste'].includes(v.at(-1)) ? null : 's.trä.1'),
  träet: () => 's.trä.1',
  kör: (v) => (v.own('e.kör') || v.own('e.kör-interj') ? null : PERS.has(v.at(-1)) || /^[A-ZÅÄÖ]/.test(v.raw(-1)) || ['bilen', 'bussen', 'tåget', 'som', 'föraren', 'man', 'programmet', 'datorn'].includes(v.at(-1)) ? 's.köra.1' : null),
  rör: (v) => (v.own('e.rör') ? null : v.at(1) === 'sig' || v.at(1) === 'vid' || v.at(1) === 'inte' || PERS.has(v.at(-1)) ? 's.röra.2' : ['ett', 'genom', 'i', 'långt', 'tunt', 'smalt'].includes(v.at(-1)) ? 's.rör.1' : null),
  röra: (v) => (['att', 'kan', 'ska', 'får', 'inte', 'måste', 'vill', 'brukar', 'kunna', 'fick', 'kunde', 'skulle'].includes(v.at(-1)) || v.defStart ? (v.at(1) === 'i' ? 's.röra.1' : v.at(1) === 'vid' || v.isContent(1) ? 's.röra.2' : null) : ['en', 'i', 'stor', 'ingen', 'sådan', 'någon'].includes(v.at(-1)) ? 's.röra-noun.1' : null),
  lagar: (v) => {
    const p = v.at(-1);
    if (PERS.has(p) || p === 'som' || ['mat', 'middag', 'frukost', 'lunch', 'maten', 'cykeln', 'bilen', 'kläder', 'skor', 'hål', 'saker'].includes(v.at(1)) || (/^[A-ZÅÄÖ]/.test(v.raw(-1)) && !v.ws[v.w - 1]?.sentenceStart) || PERS.has(v.at(1))) return v.own('e.lag') ? null : 's.laga.1';
    if (v.endAfter(0) || ['och', 'om', 'för', 'som', 'eller', 'i', 'mot', 'kallas', 'är', 'ska', 'kan', 'säger', 'gäller', 'finns', 'styr'].includes(v.at(1)) || v.comma(1)) return v.own('e.laga') ? null : 's.lag.1';
    return null;
  },
  steg: (v) => {
    const p = v.at(-1);
    if (v.own('e.stiga')) return null;
    if (DET.has(p) || NUM.has(p) || v.isAdj(p) || ['första', 'nästa', 'sista', 'varje', 'ett', 'några', 'små', 'stora', 'långa', 'korta', 'tunga', 'fler', 'olika', 'flera', 'i', 'med', 'av', 'två', 'tre', 'per'].includes(p)) return 's.steg.1';
    return null;
  },
};

/** Pairs: when the expression fits (nothing that makes the words literal). */
const PAIRS: Record<string, Rule> = {
  'e.vara-för': (v) => pairOrSplit(v, v.endAfter(1) && !v.isAdj(v.at(2))),
  'e.gå-till': (v) => pairOrSplit(v, v.endAfter(1) || ['så', 'på'].includes(v.at(2))),
  'e.ligga-i': (v) => pairOrSplit(v, v.endAfter(1) || ['ordentligt', 'hårt', 'mycket', 'extra'].includes(v.at(2))),
  'e.vad-händer': (v) => pairOrSplit(v, v.endAfter(1) && v.ws[v.w + 1]?.text !== undefined && !['om', 'när', 'med', 'i', 'sedan', 'då', 'nu'].includes(v.at(2)) && false),
  'e.bara-om': (v) => pairOrSplit(v, v.clauseAt(2)),
  'e.det-händer': (v) => pairOrSplit(v, v.endAfter(1) || ['ju', 'ibland', 'alla'].includes(v.at(2)) && v.endAfter(2)),
  'e.stå-för': (v) => pairOrSplit(v, ['det', 'vad', 'sina', 'sitt', 'sin', 'något', 'allt', 'kostnaden', 'notan', 'maten'].includes(v.at(2))),
  'e.lägga-ut': (v) => pairOrSplit(v, false),
  'e.vara-skriven': (v) => pairOrSplit(v, ['i', 'på', 'hos'].includes(v.at(2)) && /^[A-ZÅÄÖ]/.test(v.raw(3)) ),
  'e.skilja-sig': (v) => pairOrSplit(v, !['från', 'åt', 'mellan', 'mycket', 'lite', 'mest', 'något', 'inte', 'genom', 'också', 'en', 'ofta', 'tydligt'].includes(v.at(2)) && v.endAfter(1)),
  'e.vara-på': (v) => pairOrSplit(v, false),
  'e.ta-i': (v) => pairOrSplit(v, v.endAfter(1) || ['ordentligt', 'hårt', 'mer', 'lite'].includes(v.at(2))),
  'e.så-här': (v) => pairOrSplit(v, false),
  'e.ha-det': (v) => pairOrSplit(v, v.endAfter(1)),
  'e.komma-upp': (v) => pairOrSplit(v, false),
  'e.ta-ut': (v) => pairOrSplit(v, false),
  'e.mot-varandra': (v) => pairOrSplit(v, false),
  'e.ska-vi': (v) => pairOrSplit(v, v.start || v.ws[v.w]!.sentenceStart),
  'e.komma-från': (v) => pairOrSplit(v, (/^[A-ZÅÄÖ]/.test(v.raw(2)) && v.at(2) !== '') || /[a-zåäö]s$/.test(v.at(2)) && !['oss', 'dess', 'hus', 'buss', 'is', 'glas', 'gas', 'kurs', 'bas', 'ris', 'mus', 'process'].includes(v.at(2))),
  'e.slå-på': (v) => pairOrSplit(v, DEVICES.has(v.at(2)) || (DEVICES.has(v.at(3)) && v.at(3) !== 'den' && v.at(3) !== 'det')),
  'e.sätta-på': (v) => pairOrSplit(v, DEVICES.has(v.at(2)) || (DEVICES.has(v.at(3)) && v.at(3) !== 'den' && v.at(3) !== 'det')),
};

const PREP_BEFORE = new Set(['i', 'på', 'till', 'från', 'med', 'av', 'vid', 'under', 'över', 'genom', 'mot', 'för', 'om', 'efter', 'hos', 'utan', 'mellan', 'bland', 'alla', 'två', 'tre', 'fyra', 'fem', 'flera', 'många', 'några', 'inga', 'olika', 'båda', 'nya', 'egna', 'stora', 'små', 'andra', 'vissa', 'de', 'dessa', 'sina', 'mina', 'dina', 'våra', 'era', 'deras', 'hans', 'hennes', 'och', 'eller']);

/**
 * A noun plural that is also a verb in the present (hamnar, fångar, bromsar, skruvar): a subject right before makes
 * it the verb, a determiner, number, adjective or preposition makes it the noun. Also an adjective that is also an
 * infinitive (klara, lösa, torka): att or a modal before makes it the verb, är/blir/så/för or a noun after the adjective.
 */
function nounOrVerb(v: View): string | null | undefined {
  const r = v.ctx.risk;
  const singles = r.options.filter((o) => o.n === 1);
  if (singles.length !== 2 || r.options.length !== 2) return undefined;
  const es = singles.map((o) => v.ctx.repo.getLexEntry(o.entryId)!);
  if (es.some((e) => !e)) return undefined;
  const verb = es.find((e) => e.pos === 'verb');
  const other = es.find((e) => e.pos === 'noun' || e.pos === 'adjective');
  if (!verb || !other || verb === other) return undefined;
  const form = r.words[r.w]!.lower;
  const vi = verb.inflection.kind === 'verb' ? verb.inflection : null;
  if (!vi) return undefined;
  const p = v.at(-1);
  const first = (e: typeof verb) => firstSense(e, v.ctx.ownSense ?? v.ctx.ownSenses?.get(e.id));
  const finite = form === vi.present.toLowerCase() || form === vi.past.toLowerCase();
  const infinitive = form === vi.infinitive.toLowerCase();
  if (finite) {
    if (!v.start && !v.comma() && (PERS.has(p) || p === 'som' || (/^[A-ZÅÄÖ]/.test(v.raw(-1)) && !v.ws[v.w - 1]!.sentenceStart))) return first(verb);
    if (other.pos === 'noun' && (DET.has(p) || NUM.has(p) || PREP_BEFORE.has(p) || v.isAdj(p))) return first(other);
    return undefined;
  }
  if (infinitive) {
    if (MODAL.has(p) || v.defStart) return first(verb);
    if (other.pos === 'adjective' && (['är', 'var', 'blir', 'blev', 'så', 'för', 'helt', 'mer', 'väldigt', 'de', 'den', 'det'].includes(p) || DET.has(p))) return first(other);
    if (other.pos === 'noun' && (DET.has(p) || PREP_BEFORE.has(p) || v.isAdj(p))) return first(other);
  }
  return undefined;
}

/**
 * Two related headwords where either link is close to the text: a participle and its verb (godkänd/godkänna,
 * misstänkt/misstänka), or an adjective and its adverb (djup/djupt, självklar/självklart). The syntax picks one.
 */
function related(v: View): string | null | undefined {
  const r = v.ctx.risk;
  if (r.options.length !== 2 || r.options.some((o) => o.n !== 1)) return undefined;
  const es = r.options.map((o) => v.ctx.repo.getLexEntry(o.entryId)!);
  if (es.some((e) => !e)) return undefined;
  const adj = es.find((e) => e.pos === 'adjective');
  const verb = es.find((e) => e.pos === 'verb');
  const adv = es.find((e) => e.pos === 'adverb');
  const p = v.at(-1);
  const pick = (e: (typeof es)[number]) => firstSense(e, v.ctx.ownSense ?? v.ctx.ownSenses?.get(e.id));
  if (adj && verb && verb.inflection.kind === 'verb') {
    const vi = verb.inflection;
    const stem = verb.lemma.replace(/a$/, '');
    const isParticiple = adj.lemma.startsWith(stem.slice(0, Math.max(3, stem.length - 1))) && /(d|t|en)$/.test(adj.lemma);
    if (!isParticiple) return undefined;
    const form = r.words[r.w]!.lower;
    if (form === vi.supine.toLowerCase() && ['har', 'hade', 'ha', 'haft', 'att'].includes(p)) return pick(verb);
    if (form === vi.supine.toLowerCase() && v.isContent(-1) && !v.isFinite(p)) return undefined;
    return pick(adj);
  }
  if (adj && adv && adv.lemma.startsWith(adj.lemma.slice(0, Math.max(3, adj.lemma.length - 1)))) {
    if (v.isContent(1) && !v.isFinite(v.at(1)) && !v.isAdj(v.at(1))) return pick(adj);
    if (['är', 'var', 'blir', 'blev', 'verkar', 'känns', 'ett', 'det', 'så', 'helt'].includes(p) && v.endAfter(0)) return pick(adj);
    return pick(adv);
  }
  return undefined;
}

export function ruleFor(ctx: RuleCtx): string | null | undefined {
  const v = new View(ctx);
  const r = ctx.risk;
  if (r.reason === 'pair') {
    const ids = r.options.filter((o) => o.n === r.options[0]!.n).map((o) => o.entryId);
    const rule = ids.map((id) => PAIRS[id]).find(Boolean);
    if (!rule) return null;
    const res = rule(v);
    const pairSense = !!res && !!ctx.repo.getLexEntry(r.options[0]!.entryId)?.senses.some((s) => s.id === res);
    if (pairSense) return res;
    // Split: the first word alone, by its own rule when it has one.
    const word = RULES[r.words[r.w]!.lower];
    if (word) { const x = word(v); return x && x !== NO_LINK && !r.options.some((o) => o.n === 1 && o.entryId === entryOf(x)) ? null : x ?? null; }
    return res ?? null;
  }
  const rule = RULES[r.words[r.w]!.lower];
  if (!rule) { const x = related(v); return x !== undefined ? x : nounOrVerb(v); }
  const res = rule(v);
  if (res && res !== NO_LINK && !r.options.some((o) => o.n === 1 && o.entryId === entryOf(res))) return null;
  return res;
}
