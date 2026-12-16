import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v3 import *

fix('s.receptfri.1', explanation={
    'sv': 'Receptfri medicin kan man köpa själv, till exempel i en vanlig affär, utan att en läkare först har skrivit ett recept. Det gäller till exempel vissa tabletter mot ont i huvudet.',
    'ja': '「receptfri」な{薬|くすり}は、{先|さき}に{医者|いしゃ}に{処方箋|しょほうせん}を{書|か}いてもらわなくても、ふつうの{店|みせ}などで{自分|じぶん}で{買|か}えます。{一部|いちぶ}の{頭痛薬|ずつうやく}などがそうです。'})
fix('s.halstablett.1', examples=[{'sv': 'Jag köper halstabletter när jag har ont i halsen.', 'ja': 'のどが{痛|いた}いときは、のど{飴|あめ}を{買|か}います。'}])
fix('s.hygienbutik.1', defSv='En butik som säljer tvål, schampo, tandkräm och liknande.',
    defJa='せっけん・シャンプー・{歯磨|はみが}き{粉|こ}などを{売|う}る{店|みせ}。')
fix('s.bomullspinne.1', examples=[{'sv': 'Det finns bomullspinnar i badrummet.', 'ja': '{洗面所|せんめんじょ}に{綿棒|めんぼう}があります。'}])

reading = ('Karin handlar inför resan', [
 'Karin ska åka på en kurs med jobbet i tre dagar. Kvällen innan går hon till en hygienbutik nära stationen för att köpa det hon behöver.',
 'Hon tar en korg och går till gången med hygienartiklar. Där väljer hon tandkräm, ett litet schampo och en oparfymerad tvål. – Starka dofter får jag ont i huvudet av, säger hon till sin kollega Anna, som är med.',
 'Sedan lägger hon ett paket bomullspinnar, våtservetter och några plåster i korgen. Hon tar också mensskydd från hyllan bredvid tvålen.',
 'Karin har lite ont i halsen. Vid kassan står det halstabletter och receptfri medicin mot huvudvärk. – Det är bra att man kan köpa det här utan recept, säger Anna. Karin tar ett paket av varje.',
 'När hon ska betala frågar hon: – Kan jag få ett specificerat kvitto? Jobbet betalar för en del av sakerna, så hon måste visa vad varje sak kostar. Kassören skriver ut kvittot, och Karin lägger det i plånboken.'],
 [ch('q1', 'detail', 'Varför köper Karin oparfymerad tvål?', ['Hon får ont i huvudet av starka dofter.', 'Den är billigast.', 'Anna tycker om den.', 'Den finns i liten flaska.'],
     '– Starka dofter får jag ont i huvudet av, säger hon till sin kollega Anna, som är med.', '{強|つよ}い{香|かお}りで{頭|あたま}が{痛|いた}くなるので、{無香料|むこうりょう}のせっけんを{選|えら}びます。'),
  tf('q2', 'detail', 'Karin har ont i halsen.', True,
     'Karin har lite ont i halsen.', 'カーリンは{少|すこ}しのどが{痛|いた}いです。'),
  ch('q3', 'usage', 'Vad betyder det att medicinen är receptfri?', ['Man kan köpa den utan att gå till en läkare.', 'Den kostar ingenting.', 'Bara läkare får köpa den.', 'Den är för barn.'],
     '– Det är bra att man kan köpa det här utan recept, säger Anna.', '「receptfri」は、{医者|いしゃ}の{処方箋|しょほうせん}がなくても{買|か}えるという{意味|いみ}です。'),
  ch('q4', 'inference', 'Varför behöver Karin ett specificerat kvitto?', ['Hon måste visa jobbet vad varje sak kostar.', 'Hon vill byta tvålen.', 'Kassören säger att hon måste ta det.', 'Hon samlar på kvitton.'],
     'Jobbet betalar för en del av sakerna, så hon måste visa vad varje sak kostar.', '{会社|かいしゃ}が{一部|いちぶ}を{払|はら}うので、{一|ひと}つ{一|ひと}つの{値段|ねだん}を{見|み}せる{必要|ひつよう}があります。'),
  tf('q5', 'detail', 'Karin handlar tillsammans med sin syster.', False,
     '– Starka dofter får jag ont i huvudet av, säger hon till sin kollega Anna, som är med.', 'カーリンと{一緒|いっしょ}にいるのは{同僚|どうりょう}のアンナです。')])
conv = ('Ni pratar om att handla hygienartiklar och enkel medicin.',
 ['Var köper du tvål, schampo och tandkräm?', 'Vad har du alltid med dig när du reser?', 'Vilken receptfri medicin brukar man ha hemma i Japan?', 'Brukar du spara kvitton? Varför eller varför inte?'])
v3(125, 'apotek-och-hygienbutiker', 'Apotek och hygienbutiker', '{薬局|やっきょく}とドラッグストア',
   'Lär dig handla hygienartiklar och enkel medicin, fråga efter det du behöver och be om ett kvitto som visar vad varje sak kostar.',
   '{衛生|えいせい}{用品|ようひん}や{簡単|かんたん}な{薬|くすり}を{買|か}い、{必要|ひつよう}なものを{尋|たず}ねて、{一|ひと}つ{一|ひと}つの{値段|ねだん}が{分|わ}かるレシートを{頼|たの}めるようになります。',
   'B1', reading, conv, tags=['vardag', 'handla', 'hygien'])
