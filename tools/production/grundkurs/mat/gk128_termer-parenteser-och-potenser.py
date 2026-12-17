import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from gk import *
fix('s.konstantterm.1', explanation={
    'sv': 'En konstantterm är en term utan variabel. Den är bara ett tal, till exempel 7 eller −9. Värdet på en konstantterm är alltid detsamma, vilket tal variabeln än har. I vardagen kan en fast avgift vara en konstantterm i ett uttryck för vad något kostar.',
    'ja': '「konstantterm（{定数項|ていすうこう}）」は{変数|へんすう}を{含|ふく}まない{項|こう}で、7や−9のように{数|かず}だけです。{変数|へんすう}がどんな{値|あたい}でも、{定数項|ていすうこう}の{値|あたい}は{変|か}わりません。{日常|にちじょう}では、{料金|りょうきん}の{式|しき}の{基本料金|きほんりょうきん}が{定数項|ていすうこう}にあたります。'})
# Orden hade inga okända ordformer längs vägen; bara texten skrivs om.
reading = ('Termer, parenteser och potenser', [
 'Ett algebraiskt uttryck består av termer. I uttrycket 4x + 7 är 4x en variabelterm, eftersom den har en variabel. 7 är en konstantterm, eftersom den bara är ett tal. Varje term har ett förtecken. I 5 − 2x har termen 2x förtecknet minus, så termen är −2x. Om det inte står något förtecken först, är det plus som är underförstått.',
 'Man måste kunna skilja på termer av olika slag. Termer av samma slag har samma variabel, till exempel 2x och 5x. Dem kan man lägga ihop: 2x + 5x = 7x. Men 2x och 3y kan man inte lägga ihop till en term.',
 'I en affär är styckpriset för en bulle 12 kronor och för en kaka 15 kronor. Om man köper x bullar och y kakor, kostar det 12x + 15y kronor. Det uttrycket kan man inte göra kortare, eftersom bullar och kakor har olika variabler.',
 'När man räknar ut ett uttryck, är ordningsföljden viktig. Först räknar man det som står inom parentes. Sedan räknar man potenser, till exempel 3² = 3 · 3 = 9. Därefter räknar man gånger och delat med, och sist plus och minus.',
 'Titta på 2 · (1 + 3)². Först räknar man ut parentesen: 1 + 3 = 4. Sedan räknar man potensen: 4² = 16. Sist tar man gånger 2: 2 · 16 = 32. Utan parentesen blir svaret ett annat: 2 · 1 + 3² = 2 + 9 = 11.'],
 [ch('q1', 'detail', 'Vad är 7 i uttrycket 4x + 7?', ['En konstantterm', 'En variabelterm', 'En koefficient', 'Ett förtecken'],
     '7 är en konstantterm, eftersom den bara är ett tal.', '7は{文字|もじ}を{含|ふく}まない{数|かず}だけの{項|こう}なので、{定数項|ていすうこう}です。'),
  ch('q2', 'inference', 'Vad blir 3a + 4a?', ['7a', '12a', '7', 'Det går inte att lägga ihop dem'],
     'Dem kan man lägga ihop: 2x + 5x = 7x.', '3aと4aは{同類項|どうるいこう}なので、まとめて7aになります。'),
  tf('q3', 'detail', 'Man räknar plus och minus före potenser.', False,
     'Därefter räknar man gånger och delat med, och sist plus och minus.', 'たし{算|ざん}とひき{算|ざん}は{最後|さいご}です。{累乗|るいじょう}はその{前|まえ}に{計算|けいさん}します。'),
  ch('q4', 'inference', 'Vad blir (2 + 3)²?', ['25', '13', '10', '11'],
     'Först räknar man det som står inom parentes.', 'まずかっこの{中|なか}を{計算|けいさん}して5、それから5² = 25です。'),
  ch('q5', 'usage', 'Vilket ord passar? ”Ettan i 1x skriver man inte. Den är …”', ['underförstådd', 'förtecken', 'styckpris', 'ordningsföljd'],
     'Om det inte står något förtecken först, är det plus som är underförstått.', '{書|か}かなくてもわかることを「underförstådd」と{言|い}います。1xの1も{書|か}きません。')])
conv = ('Ni pratar om i vilken ordning man gör saker, i matematik och i vardagen.',
 ['Lärde du dig en regel för ordningsföljden när man räknar i skolan i Japan?', 'Vilka saker i vardagen måste man göra i en bestämd ordningsföljd?',
  'Vad är underförstått i Sverige men inte i Japan, eller tvärtom?', 'Jämför du styckpriset när du handlar? Hur gör du då?'])
gk(128, 'termer-parenteser-och-potenser', 'Termer, parenteser och potenser', '{項|こう}、かっこ、{累乗|るいじょう}',
   'Lär dig känna igen olika sorters termer i ett uttryck, lägga ihop det som hör ihop och räkna i rätt ordning med parenteser och potenser.',
   '{式|しき}の{中|なか}のいろいろな{項|こう}を{見分|みわ}け、まとめられるものをまとめて、かっこや{累乗|るいじょう}を{含|ふく}む{式|しき}を{正|ただ}しい{順序|じゅんじょ}で{計算|けいさん}できるようになります。',
   'B2', reading, conv, tags=['matematik', 'algebra'])
