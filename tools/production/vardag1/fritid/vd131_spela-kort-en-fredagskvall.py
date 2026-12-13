import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from vd import *
fix('s.kort.4', defSv='En bild som man tar, till exempel med mobilen.',
    defJa='{撮|と}った{写真|しゃしん}。たとえばスマートフォンで{撮|と}ったもの。')
fix('s.ruter.1', defSv='Den färg i en kortlek som har röda fyrkanter som står på ett hörn.')
fix('s.leda.2', defSv='Vara före de andra just nu i ett spel, så att man vinner om spelet slutar nu.',
    defJa='ゲームや{試合|しあい}で、{今|いま}ほかの{人|ひと}より{先|さき}にいて、{今|いま}{終|お}われば{勝|か}つ{状態|じょうたい}である。',
    examples=[{'sv': 'Mia leder just nu, men spelet är inte slut.', 'ja': '{今|いま}はミアがリードしていますが、ゲームはまだ{終|お}わっていません。'}],
    frame={'subject': 'Mia', 'complement': 'just nu'})
fix('s.leda.3', examples=[{'sv': 'Om man sover för lite kan det leda till problem.', 'ja': '{睡眠|すいみん}が{足|た}りないと、{問題|もんだい}につながることがあります。'}])
reading = ('En kväll med kortspel', [
 'Det är fredag kväll, och Johan har bjudit hem Kenji och Sara. De ska spela kort. Johan tar fram en kortlek. Den har 52 kort i fyra färger. Två färger är röda, hjärter och ruter. Två färger är svarta, till exempel spader.',
 'Johan blandar korten länge och delar ut sju kort till var och en. – Det här kortspelet är lätt, säger han. Man lägger ett kort i samma färg som det översta kortet på bordet. Kan man inte göra det, tar man ett nytt kort. Den som först inte har några kort kvar vinner.',
 'Sara lägger hjärter fem. Kenji har inget hjärter, så han måste ta ett nytt kort. Johan lägger hjärter kung och skrattar. Kenji har nu många kort i handen, och de flesta är spader.',
 'Efter tre spel leder Sara. Hon har vunnit två gånger. – Du har tur med korten, säger Kenji. – Nej, jag är bara bra! svarar Sara.',
 'Sedan visar Kenji ett japanskt kortspel, hanafuda. På de korten finns inga siffror, bara bilder av blommor och växter. – Det här ser svårare ut, säger Johan. Men Kenji blandar redan korten, och de börjar igen.'],
 [ch('q1', 'detail', 'Vilka färger är röda i en kortlek?', ['Hjärter och ruter', 'Spader och ruter', 'Hjärter och spader', 'Bara spader'],
     'Två färger är röda, hjärter och ruter.', 'ハートとダイヤの{二|ふた}つのマークが{赤|あか}です。'),
  ch('q2', 'detail', 'Hur många kort får varje spelare?', ['Sju', 'Fem', 'Tre', 'Tio'],
     'Johan blandar korten länge och delar ut sju kort till var och en.', 'ヨハンは{一人|ひとり}に7{枚|まい}ずつカードを{配|くば}ります。'),
  ch('q3', 'usage', 'Vad betyder det att Sara leder efter tre spel?', ['Hon har vunnit flest gånger just nu', 'Hon delar ut korten', 'Hon blandar korten', 'Hon har förlorat alla spel'],
     'Efter tre spel leder Sara.', '「leder」は、{今|いま}いちばん{多|おお}く{勝|か}っている、という{意味|いみ}です。サラは2{回|かい}{勝|か}っています。'),
  tf('q4', 'inference', 'Kenji kunde lägga ett kort när Sara hade lagt hjärter fem.', False,
     'Kenji har inget hjärter, så han måste ta ett nytt kort.', 'ケンジはハートのカードを{持|も}っていなかったので、カードを{出|だ}せず、{新|あたら}しいカードを{取|と}らなければなりませんでした。'),
  tf('q5', 'inference', 'Johan tror att hanafuda är lättare än hans kortspel.', False,
     '– Det här ser svårare ut, säger Johan.', 'ヨハンは{花札|はなふだ}のほうが{難|むずか}しそうだと{言|い}っています。')])
conv = ('Ni pratar om kortspel och andra spel som man spelar med vänner.',
 ['Vilka kortspel kan du spela?', 'Vem brukar blanda och dela ut korten när du spelar?',
  'Har du spelat hanafuda eller något annat japanskt kortspel?', 'Vad gör du när någon leder och du vill vinna?'])
vd(131, 'spela-kort-en-fredagskvall', 'Spela kort en fredagskväll', '{金曜|きんよう}の{夜|よる}にトランプをする',
   'Lär dig att prata om en kortlek och dess färger, förklara hur ett enkelt kortspel går till och säga vem som leder.',
   'トランプのマークについて{話|はな}し、{簡単|かんたん}なカードゲームの{遊|あそ}び{方|かた}を{説明|せつめい}し、{誰|だれ}がリードしているかを{言|い}えるようになります。',
   'B1', reading, conv, tags=['fritid', 'spel', 'kortspel'])
