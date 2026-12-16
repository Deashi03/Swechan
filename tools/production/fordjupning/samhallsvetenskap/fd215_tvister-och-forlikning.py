import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
reading = ('När någon inte betalar', [
 'Sara har målat om ett kök åt en kund, men kunden betalar inte fakturan på 12 000 kronor. Vad kan Sara göra? I Sverige finns det flera steg, och det första är oftast inte domstolen.',
 'Sara kan först ansöka om ett betalningsföreläggande hos Kronofogden. Kronofogden är en statlig myndighet som hjälper den som ska ha pengar att få dem. Kunden får ett brev och kan antingen betala eller bestrida kravet. Om kunden inte svarar alls kan Kronofogden bestämma att kunden måste betala. Kronofogden kan sedan till exempel ta en del av kundens lön.',
 'Men kunden bestrider kravet. Hon menar att arbetet var dåligt gjort. Då kan Sara väcka talan i tingsrätten. Sara blir käranden, och kunden blir svaranden. Eftersom beloppet är litet blir det ett förenklat tvistemål, som går snabbare och blir billigare än ett vanligt mål. Man behöver oftast inget ombud.',
 'I ett tvistemål ska domstolen försöka få parterna att komma överens. Ibland föreslår domstolen medling. Då hjälper en medlare som inte står på någon sida båda parter att hitta en lösning. Sara och kunden förlikas till slut: kunden betalar 9 000 kronor, och Sara målar om en vägg. En förlikning är ofta en kompromiss, där båda ger med sig lite.',
 'Att komma överens är ofta klokt. I vanliga tvistemål gäller nämligen huvudregeln att den som förlorar betalar både sina egna och den andra partens rättegångskostnader. De kan bli högre än själva beloppet. Den som har en rättsskyddsförsäkring kan få hjälp att betala ett ombud. Försäkringen ingår ofta i hemförsäkringen, men man betalar själv en del av kostnaden.'],
 [ch('q1', 'detail', 'Vad kan Kronofogden göra om kunden inte betalar?', ['Ta en del av kundens lön', 'Döma kunden till fängelse', 'Måla om köket', 'Väcka talan i hovrätten'],
     'Kronofogden kan sedan till exempel ta en del av kundens lön.', '{執行庁|しっこうちょう}は、たとえば{客|きゃく}の{給料|きゅうりょう}の{一部|いちぶ}を{取|と}り{立|た}てることができます。'),
  tf('q2', 'detail', 'I ett förenklat tvistemål behöver man oftast ett ombud.', False,
     'Man behöver oftast inget ombud.', '{少額訴訟|しょうがくそしょう}では、たいてい{代理人|だいりにん}は{必要|ひつよう}ありません。'),
  ch('q3', 'usage', 'Vem är svaranden i Saras mål?', ['Kunden', 'Sara', 'Medlaren', 'Kronofogden'],
     'Sara blir käranden, och kunden blir svaranden.', 'サーラが{原告|げんこく}、{客|きゃく}が{被告|ひこく}になります。'),
  ch('q4', 'inference', 'Varför kan det vara klokt att förlikas?', ['Den som förlorar kan få betala stora rättegångskostnader', 'Medlaren bestämmer alltid', 'Kronofogden kräver det', 'Domstolen får inte döma'],
     'De kan bli högre än själva beloppet.', '{訴訟費用|そしょうひよう}は、{争|あらそ}っている{金額|きんがく}そのものより{高|たか}くなることがあります。'),
  tf('q5', 'inference', 'Både Sara och kunden fick ge med sig lite.', True,
     'Sara och kunden förlikas till slut: kunden betalar 9 000 kronor, och Sara målar om en vägg.', '{客|きゃく}は9000クローナを{払|はら}い、サーラは{壁|かべ}を{一面|いちめん}{塗|ぬ}り{直|なお}します。{両方|りょうほう}が{少|すこ}しずつ{譲|ゆず}りました。')])
conv = ('Ni pratar om hur man löser konflikter om pengar.',
 ['Har du någon gång inte fått betalt för något? Vad gjorde du?', 'Är medling ett bra sätt att lösa konflikter? Varför?',
  'Hur löser man tvister om små belopp i Japan?', 'Tycker du att den som förlorar ska betala den andras kostnader?'])
fd(215, 'tvister-och-forlikning', 'Tvister och förlikning', '{紛争|ふんそう}と{和解|わかい}',
   'Lär dig förstå vad man kan göra när någon inte betalar, hur en tvist prövas i domstol och varför det ofta är klokt att komma överens.',
   'お{金|かね}を{払|はら}ってもらえないときに{何|なに}ができるか、{紛争|ふんそう}が{裁判所|さいばんしょ}でどう{扱|あつか}われるか、そしてなぜ{合意|ごうい}することが{賢|かしこ}い{場合|ばあい}が{多|おお}いのかを{理解|りかい}できるようになります。',
   'C1', reading, conv, tags=['samhälle', 'juridik'])
