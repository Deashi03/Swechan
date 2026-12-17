"""Etapp 9: genomläsningen av kandidaterna till blandmoduler.

Läser quality/backlog/blandmoduler.json (npm run tracks:mixed) och skriver den granskade listan
src/content/data/tracks/mixed.json. Genomläsningen är gjord för hand: varje ord i kandidaterna lästes i sin
mening, och de falska träffarna står nedan som regler (ord som bara liknar ett ord från det andra spåret, eller
som används i en annan betydelse än den som spåret lär ut). En kandidat som har färre än sex ord kvar från
ett och samma spår väljs bort med skälet. Kravet räknas om från orden som är kvar.

Kör från repots rot:  python3 tools/production/bland/review.py
"""
import json, re, sys

MIN = 6
# (lemma, mönster för formen i texten eller None = alla former, skäl)
FALSE = [
    ('binda', r'förbind|regelbund', 'förbinda och regelbundet är andra ord än binda'),
    ('tal', r'tusentals', 'tusentals är inte talet i matematik'),
    ('driva', r'överdriv', 'överdriva är ett annat ord än driva (ett företag)'),
    ('sträng', r'strängen$', 'svetsfogens sträng är inte ett instruments sträng'),
    ('pendel', r'pendlar$', 'pendla (resa till jobbet) är inte en pendel'),
    ('ledning', None, 'spåret lär ut ledning som värmeledning; texterna menar elledningar och rör'),
    ('bi', None, 'turbin är inte ett bi'),
    ('borg', r'medborgar', 'medborgare har inget med en borg att göra'),
    ('etik', r'etikett', 'etikett är inte etik'),
    ('lin', None, 'linser är inte lin'),
    ('nöt', r'nötkött', 'nötkött är inte nötter'),
    ('repa', None, 'reparera och upprepa är andra ord än repa'),
    ('län', r'^län$', 'träffen är länge eller länder, inte ett län'),
    ('föra över', r'överförd', 'överförd betydelse är inte att föra över pengar'),
    ('art', None, 'bergart och jordart är inte arter'),
    ('tecken', None, 'spåret lär ut tecken som skrivtecken; texten menar kopplingsschemats symboler'),
    ('strålning', None, 'spåret lär ut värmestrålning; texterna menar radioaktiv strålning'),
    ('sund', r'östersund', 'Östersund är en stad'),
    ('horn', r'signalhorn', 'ett signalhorn är inte ett djurs horn'),
    ('kur', r'busskur', 'en busskur är inte en kur'),
    ('ande', None, 'bubblande är inte en ande'),
    ('etisk', r'asketisk', 'asketisk är inte etisk'),
    ('para sig', None, 'para används om annat än parning'),
    ('dom', r'ungdom', 'ungdomar är inte domar'),
    ('stånd', r'tillstånd', 'tillstånd är inte ett stånd'),
    ('bränning', None, 'förbränning är inte bränningar'),
    ('bön', None, 'kaffebönor är inte böner'),
    ('sökning', r'undersökning', 'en undersökning är inte en sökning'),
    ('snitt', None, 'spåret lär ut snitt i mängdlära; texten menar en snittyta på en ritning'),
    ('båge', None, 'spåret lär ut båge som vapen; texterna menar en form (brobåge, himlens båge)'),
    ('skydd', r'brandskydd|skyddsjord', 'spåret lär ut skydd som skyddsrum; brandskydd och skyddsjord är något annat'),
    ('tåla', None, 'spåret lär ut tåla om kroppen; texterna menar material'),
    ('stiga', None, 'spåret lär ut stiga om priser; texterna menar mest kurvor och vattennivåer'),
    ('belägga', None, 'sekretessbelagd hör inte till belägga (bevisa)'),
    ('döma', r'^döma$', 'träffen kan vara fördöma'),
    ('glöd', r'glödlamp', 'en glödlampa är inte glöd'),
    ('mål', r'ändamål', 'ändamål är ett annat ord än mål'),
    ('mod', r'moderat', 'moderat har inget med mod att göra'),
    ('ting', r'någonting|ingenting|allting', 'någonting är inte ett ting (tingsrätt, forntida ting)'),
    ('gran', r'gransk', 'granska är inte en gran'),
    ('agera', r'passager', 'passagerare är inte agera'),
    ('givare', r'rådgivar', 'rådgivare är inte en givare'),
    ('med flit', None, 'flit (att arbeta hårt) är inte uttrycket med flit'),
    ('brott', r'genombrott', 'genombrott är inte ett brott'),
    ('skatt', r'skattkist', 'en skattkista är inte skatt till staten'),
    ('lokal', r'lokaltidning', 'lokaltidningen är adjektivet lokal, inte en lokal (rum)'),
]
# Enstaka moduler där ett ord betyder något annat just där.
LOCAL = {
    ('m.vikingatida-samhallen', 'skatt'): 'skatten är en silverskatt, inte skatt till staten',
    ('m.formsprutning', 'sträng'): 'plaststrängen till skrivaren är inte ett instruments sträng',
    ('m.skyddade-omraden', 'block'): 'blocken är stenblock, inte politiska block',
}

# Enstaka moduler där ordet används i spårets betydelse trots regeln ovan.
KEEP = {('m.elnatets-balans', 'stiga')}  # "Då stiger priset"

def false_reason(module, lemma, token):
    if (module, lemma) in KEEP: return None
    if (module, lemma) in LOCAL: return LOCAL[(module, lemma)]
    for l, pat, why in FALSE:
        if l == lemma and (pat is None or re.search(pat, token)): return why
    return None

def main():
    cands = json.load(open('quality/backlog/blandmoduler.json'))['candidates']
    accepted, rejected = [], []
    for c in cands:
        req, removed = [], []
        for s in c['sources']:
            kept = []
            for w in s['words']:
                m = re.match(r'(.+) \((s\.[^,]+), steg (\d+), «(.*)»\)$', w)
                lemma, sid, step, tok = m.group(1), m.group(2), int(m.group(3)), m.group(4)
                why = false_reason(c['moduleId'], lemma, tok)
                if why: removed.append(f'{lemma} ({tok}): {why}')
                else: kept.append((sid, step))
            if len(kept) >= MIN:
                req.append({'track': s['track'], 'step': max(st for _, st in kept), 'words': [sid for sid, _ in kept]})
        if req:
            accepted.append({'moduleId': c['moduleId'], 'requires': req})
        else:
            rejected.append({'moduleId': c['moduleId'], 'reason': 'Färre än sex ord från samma spår efter genomläsningen. ' + '; '.join(removed)})
    out = {
        '_comment': 'Etapp 9 (docs/TRACKS_PLAN.md): blandmodulerna i Universitetsord, genomlästa. En blandmodul öppnas när hon har klarat `step` moduler i spåret `track`; `words` är orden därifrån som texterna bygger på. Skrivs av tools/production/bland/review.py ur kandidaterna i `npm run tracks:mixed`; `npm run tracks:mixed -- --check` kontrollerar listan i CI.',
        'modules': accepted,
        'rejected': rejected,
    }
    with open('src/content/data/tracks/mixed.json', 'w', encoding='utf-8') as f:
        f.write('{\n "_comment": ' + json.dumps(out['_comment'], ensure_ascii=False) + ',\n "modules": [\n')
        f.write(',\n'.join('  ' + json.dumps(m, ensure_ascii=False) for m in accepted))
        f.write('\n ],\n "rejected": [\n')
        f.write(',\n'.join('  ' + json.dumps(r, ensure_ascii=False) for r in rejected))
        f.write('\n ]\n}\n')
    print(f'{len(accepted)} blandmoduler, {len(rejected)} bortvalda av {len(cands)} kandidater')

main()
