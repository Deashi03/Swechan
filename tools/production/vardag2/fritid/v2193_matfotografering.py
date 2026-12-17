import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v2 import *

fix('s.oskärpa.1', explanation={'sv': 'Oskärpa är motsatsen till skärpa. I en matbild låter man ofta bakgrunden ligga i oskärpa, så att maten syns tydligt. Om hela bilden har oskärpa har den inte blivit bra.',
    'ja': '「oskärpa」は「skärpa（シャープさ）」の{反対|はんたい}です。{料理|りょうり}の{写真|しゃしん}では、{料理|りょうり}がはっきり{見|み}えるように、{背景|はいけい}をわざとぼかすことがよくあります。{写真|しゃしん}{全体|ぜんたい}がぼけていたら、うまく{撮|と}れていません。'})
fix('s.tekopp.1', examples=[{'sv': 'Mormors tekoppar är tunna och har små blommor på sig.', 'ja': '{祖母|そぼ}のティーカップは{薄|うす}くて、{小|ちい}さな{花|はな}の{模様|もよう}があります。'}])

reading = ('Yuki lär sig fotografera mat', [
 'Yuki älskar att laga mat, och hon har en liten matblogg. Men hennes matbilder blir ofta mörka och tråkiga. Därför går hon en kvällskurs. Läraren Jonas har tagit bilderna till flera kokböcker.',
 '– Ni behöver ingen dyr kamera, säger Jonas. En mobilkamera räcker. Det viktigaste är ljuset. Använd dagsljus från ett fönster och släck lampan i taket. Mjukt ljus från sidan gör maten vacker.',
 'Sedan pratar han om kameravinkeln. En pizza fotograferar man ovanifrån. En tårta blir bättre från sidan. I en närbild får bakgrunden gärna ligga i oskärpa.',
 'Uppläggningen är också viktig. Yuki lägger upp sin pasta på en liten tallrik. Hon har smaksatt såsen med citron och lägger några gröna blad överst. Jonas visar hur man stylar bilden: en gaffel, en servett och en vacker tekopp bredvid tallriken. – Maten ska se god ut, inte perfekt, säger han.',
 'På kvällen lägger Yuki ut den nya bilden på sin matblogg. – Vad gott det ser ut! skriver hennes syster i Japan. Pastan har redan blivit kall, men det gör ingenting. Yuki äter den ändå.',
 ], [
  ch('q1', 'inference', 'Varför går Yuki kursen?', ['Hennes matbilder blir mörka och tråkiga.', 'Hon vill bli kock.', 'Hon ska skriva en kokbok.', 'Hon har köpt en dyr kamera.'],
     'Men hennes matbilder blir ofta mörka och tråkiga.', '{料理|りょうり}の{写真|しゃしん}が{暗|くら}くてつまらなくなることが{多|おお}いからです。'),
  ch('q2', 'detail', 'Vilket ljus tycker Jonas att man ska använda?', ['Dagsljus från ett fönster', 'Lampan i taket', 'Ljuset från mobilen', 'Ljuset från ugnen'],
     'Använd dagsljus från ett fönster och släck lampan i taket.', '{窓|まど}からの{自然光|しぜんこう}を{使|つか}い、{天井|てんじょう}の{明|あ}かりは{消|け}します。'),
  ch('q3', 'usage', 'Vilken kameravinkel passar för en pizza, enligt Jonas?', ['Ovanifrån', 'Från sidan', 'Underifrån', 'Bakifrån'],
     'En pizza fotograferar man ovanifrån.', 'ピザは{上|うえ}から{撮|と}ります。'),
  tf('q4', 'detail', 'Jonas säger att man måste ha en dyr kamera.', False,
     '– Ni behöver ingen dyr kamera, säger Jonas.', '{高|たか}いカメラは{必要|ひつよう}ないと{言|い}っています。'),
  tf('q5', 'usage', 'När man stylar en matbild kan man lägga saker bredvid tallriken.', True,
     'Jonas visar hur man stylar bilden: en gaffel, en servett och en vacker tekopp bredvid tallriken.', 'フォークやナプキン、きれいなティーカップを{皿|さら}の{横|よこ}に{置|お}いて、{写真|しゃしん}をスタイリングします。'),
 ])
conv = ('Ni visar varandra matbilder i mobilen och pratar om hur man tar en bra bild.',
 ['Brukar du fotografera mat? Var visar du bilderna?', 'Vad gör att en maträtt ser god ut på bild?', 'Hur är uppläggningen av mat i Japan jämfört med i Sverige?', 'Läser du matbloggar eller kokböcker? Vilka?'])
v2(193, 'matfotografering', 'Matfotografering', '{料理|りょうり}{写真|しゃしん}',
   'Lär dig prata om hur man tar en fin bild av mat: ljuset, kameravinkeln och hur maten läggs upp för bilden.',
   '{料理|りょうり}のきれいな{写真|しゃしん}の{撮|と}り{方|かた}について、{光|ひかり}、カメラアングル、{写真|しゃしん}のための{盛|も}り{付|つ}けを{話|はな}せるようになります。',
   'B1', reading, conv, tags=['fritid', 'mat', 'foto'])
