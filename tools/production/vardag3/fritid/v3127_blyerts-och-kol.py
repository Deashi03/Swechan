import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v3 import *
fix('s.teckning.3', defSv='Mönstret av färger på ett djur, till exempel på en fågels fjädrar.', defJa='{動物|どうぶつ}の{色|いろ}の{模様|もよう}。たとえば{鳥|とり}の{羽|はね}の{模様|もよう}。')
fix('s.skiss.2', examples=[{'sv': 'Han visade en första skiss av det nya projektet.', 'ja': '{彼|かれ}は、{新|あたら}しいプロジェクトの{最初|さいしょ}の{案|あん}を{見|み}せました。'}])
fix('s.skissblock.1', defSv='Ett block med papper som man gör skisser och teckningar i.')

reading = ('Tisdagskurs i teckning', [
 'Hiroshi har bott i Sverige i två år. I höstas började han på en kvällskurs i teckning på ett studieförbund. Varje tisdag tecknar han i tre timmar tillsammans med tio andra vuxna.',
 'Kursledaren Lena börjar alltid med blyertspennan. – Det finns mjuka och hårda pennor, berättar hon. En mjuk penna ger svarta streck, och en hård penna ger ljusa streck. Vässa pennan och gör lätta streck först!',
 'Hiroshi gör en snabb skiss av en kopp i sitt skissblock. När ett streck blir fel suddar han med suddgummit. Efter några veckor får gruppen prova kol. Kolet är mjukt, och snart har alla svarta fingrar. Hiroshi använder fingret för att få mjuka skuggor, och på andra ställen gör han många små streck tätt intill varandra.',
 'Den bästa kvällen är när de tecknar kroki. En modell står stilla mitt i rummet, två minuter i taget. – Ni hinner inte teckna detaljer, bara rörelsen, säger Lena. Hiroshi tycker att det är svårt men roligt.',
 'Sista kvällen tecknar gruppen några äpplen, en flaska och en tygbit på ett bord. Hiroshi tar hem sin teckning och sätter upp den på väggen. Hans morfar i Japan målade tavlor med pensel och svart färg, och nu tecknar Hiroshi själv – fast med kol.',
 ], [
 ch('q1', 'detail', 'Var går Hiroshi på kurs?', ['På ett studieförbund', 'På universitetet', 'På ett museum', 'På sitt jobb'],
    'I höstas började han på en kvällskurs i teckning på ett studieförbund.', '{学習協会|がくしゅうきょうかい}の{夜間講座|やかんこうざ}に{通|かよ}っています。'),
 ch('q2', 'detail', 'Vilka streck ger en mjuk penna enligt Lena?', ['Svarta streck', 'Ljusa streck', 'Röda streck', 'Tunna grå streck'],
    'En mjuk penna ger svarta streck, och en hård penna ger ljusa streck.', 'やわらかい{鉛筆|えんぴつ}は{黒|くろ}い{線|せん}になります。'),
 ch('q3', 'usage', 'Varför använder Hiroshi fingret när han tecknar med kol?', ['För att få mjuka skuggor', 'För att göra rent bordet', 'För att sudda ett streck', 'För att vässa kolet'],
    'Hiroshi använder fingret för att få mjuka skuggor, och på andra ställen gör han många små streck tätt intill varandra.', 'やわらかい{影|かげ}をつけるためです。'),
 tf('q4', 'detail', 'Modellen på krokikvällen står stilla i en timme.', False,
    'En modell står stilla mitt i rummet, två minuter i taget.', 'モデルは{二分|にふん}ずつポーズをとります。'),
 tf('q5', 'inference', 'Med en hård penna blir strecken ljusare än med en mjuk.', True,
    'En mjuk penna ger svarta streck, och en hård penna ger ljusa streck.', '{硬|かた}い{鉛筆|えんぴつ}は{薄|うす}い{線|せん}になります。'),
 ])
conv = ('Ni pratar om att teckna och om kurser i teckning.',
 ['Tecknade du mycket när du var barn? Vad tecknade du?', 'Vill du hellre teckna med blyerts eller med kol? Varför?', 'Skulle du vilja prova att teckna kroki?', 'Har du ett skissblock eller en bok där du skriver eller tecknar?'])
v3(127, 'blyerts-och-kol', 'Blyerts och kol', '{鉛筆|えんぴつ}と{木炭|もくたん}',
   'Att teckna på en kurs: vad man tecknar med och hur pennorna skiljer sig åt, hur man gör en skiss och rättar den, hur man får fram skuggor och vad som händer på en krokikväll.',
   '{講座|こうざ}で{絵|え}を{描|か}く：{何|なに}で{描|か}くか、{鉛筆|えんぴつ}の{違|ちが}い、スケッチの{描|か}き{方|かた}と{直|なお}し{方|かた}、{影|かげ}のつけ{方|かた}、そしてクロッキーの{夜|よる}に{何|なに}をするかを{学|まな}びます。',
   'B1', reading, conv, tags=['konst', 'teckning', 'kultur'])
