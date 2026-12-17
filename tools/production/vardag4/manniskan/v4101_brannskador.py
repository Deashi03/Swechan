import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v4 import *
fix('s.skyddseffekt.1', synonyms=[{'senseId': 's.flockimmunitet.1', 'relation': 'related'}],
    usageNote={'sv': 'Skyddseffekt är hur bra en vaccination skyddar den som får vaccinet. Om väldigt många är skyddade kan även de som inte har fått vaccinet skyddas.',
               'ja': 'skyddseffekt は、ワクチンを{受|う}けた{人|ひと}がどれだけ{守|まも}られるかです（vaccination）。とても{多|おお}くの{人|ひと}が{守|まも}られていると、ワクチンを{受|う}けていない{人|ひと}まで{守|まも}られることがあります（flockimmunitet）。'})
reading = ('En olycka i köket', [
 'Karin kokade vatten till te när hennes son Nils, fyra år, drog i sladden till vattenkokaren. Det skållheta vattnet rann ner över hans arm. Nils hade skållat sig, och han skrek högt.',
 'Karin visste vad hon skulle göra. Hon höll armen under ljummet vatten i tjugo minuter. Inte iskallt, för det kan skada huden ännu mer. Sedan lindade hon plastfolie löst runt armen och åkte till sjukhuset.',
 'Läkaren tittade på armen. Där fanns några brännblåsor. – Det är en ytlig brännskada, sa hon. Den läker på några veckor. Stick inte hål på blåsorna. Hon frågade också om Nils hade fått alla sina vaccin. – Bra, sa hon. Skyddseffekten håller i många år.',
 'I väntrummet satt en granne till Karin. Det hade brunnit i hans lägenhet på natten, och han hade fått rökförgiftning. Hans hår var svett på ena sidan. – Jag hade lämnat ett ljus på bordet bredvid gardinerna, sa han. Gardinerna var mycket eldfarliga.',
 'När Karin kom hem flyttade hon vattenkokaren längre in på bänken. Hon köpte också nya batterier till brandvarnaren. – Nu händer det inte igen, sa hon till Nils, som redan lekte med sina bilar.'],
 [ch('q1', 'detail', 'Hur skadade sig Nils?', ['Han drog i sladden till vattenkokaren.', 'Han rörde vid spisen.', 'Han lekte med ett ljus.', 'Han ramlade i köket.'],
     'Karin kokade vatten till te när hennes son Nils, fyra år, drog i sladden till vattenkokaren.', 'ニルスが{電気|でんき}ケトルのコードを{引|ひ}っ{張|ぱ}りました。'),
  ch('q2', 'usage', 'Varför ska man inte använda iskallt vatten?', ['Det kan skada huden ännu mer.', 'Det tar för lång tid.', 'Det gör inte ont.', 'Det är dyrt.'],
     'Inte iskallt, för det kan skada huden ännu mer.', '{冷|つめ}たすぎる{水|みず}は{皮膚|ひふ}をもっと{傷|いた}めることがあるからです。'),
  tf('q3', 'detail', 'Nils har en djup brännskada.', False,
     '– Det är en ytlig brännskada, sa hon.', '{浅|あさ}いやけどです。'),
  tf('q4', 'inference', 'Branden hos grannen började med ett ljus.', True,
     '– Jag hade lämnat ett ljus på bordet bredvid gardinerna, sa han.', 'カーテンの{横|よこ}にろうそくを{置|お}いたままにしていました。'),
  ch('q5', 'inference', 'Vad gör Karin för att det inte ska hända igen?', ['Hon flyttar vattenkokaren längre in.', 'Hon köper en ny spis.', 'Hon slutar dricka te.', 'Hon säljer lägenheten.'],
     'När Karin kom hem flyttade hon vattenkokaren längre in på bänken.', '{電気|でんき}ケトルを{台|だい}の{奥|おく}に{移|うつ}しました。')],
)
conv = ('Ni pratar om brännskador och om att undvika olyckor hemma.',
 ['Har du någon gång bränt dig? Vad gjorde du?', 'Vad gör man med en brännblåsa?',
  'Hur kan man göra köket säkrare för små barn?', 'Har du en brandvarnare hemma? Hur ofta testar du den?'])
v4(101, 'brannskador', 'Brännskador', 'やけど',
   'Lär dig vad man gör vid en brännskada och prata om hur man undviker olyckor med hett vatten och eld hemma.',
   'やけどをしたときの{対処法|たいしょほう}を{学|まな}び、{家|いえ}で{熱湯|ねっとう}や{火|ひ}による{事故|じこ}を{防|ふせ}ぐ{方法|ほうほう}について{話|はな}せるようになります。',
   'B1', reading, conv, tags=['vardag', 'hälsa', 'säkerhet'],
   factSources=[('Vid en brännskada ska man kyla med ljummet vatten i ungefär 20 minuter, inte iskallt vatten.', '1177: Brännskador', 'årligen')])
