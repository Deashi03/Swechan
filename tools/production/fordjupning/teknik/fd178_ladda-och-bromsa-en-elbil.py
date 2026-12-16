import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
fix('s.laddinfrastruktur.1', examples=[
 {'sv': 'Laddinfrastrukturen i norra Sverige behöver byggas ut.', 'ja': 'スウェーデン{北部|ほくぶ}の{充電|じゅうでん}インフラは、もっと{整備|せいび}する{必要|ひつよう}があります。'},
 {'sv': 'Regeringen vill lägga mer pengar på laddinfrastruktur.', 'ja': '{政府|せいふ}は{充電|じゅうでん}インフラにもっとお{金|かね}をかけたいと{考|かんが}えています。'}])
fix('s.regenerativ-bromsning.1', explanation={'sv': 'Vid regenerativ bromsning arbetar elmotorn som en generator. Bilens rörelseenergi blir el i stället för värme, och batteriet laddas lite. Därför behöver bromsarna på en elbil inte bytas lika ofta. Vanliga bromsar gör däremot rörelseenergin till värme genom friktion, och den energin försvinner.',
 'ja': '{回生|かいせい}ブレーキでは、{電動|でんどう}モーターが{発電機|はつでんき}として{働|はたら}きます。{車|くるま}の{運動|うんどう}エネルギーは{熱|ねつ}ではなく{電気|でんき}になり、バッテリーが{少|すこ}し{充電|じゅうでん}されます。そのため、{電気自動車|でんきじどうしゃ}ではブレーキを{交換|こうかん}する{回数|かいすう}が{少|すく}なくて{済|す}みます。{一方|いっぽう}、{普通|ふつう}のブレーキは{摩擦|まさつ}で{運動|うんどう}エネルギーを{熱|ねつ}に{変|か}えるので、そのエネルギーは{失|うしな}われます。'})
fix('s.ryckig.1', explanation={'sv': 'Om bilen åker ryckigt rör den sig fram och tillbaka med små ryck, och det känns inte skönt för passagerarna. Det händer ofta när man är ny med enpedalskörning eller trycker för hårt på pedalerna. Motsatsen är att köra mjukt och jämnt.',
 'ja': '{運転|うんてん}がぎくしゃくすると、{車|くるま}が{小|ちい}さくがくがくと{前後|ぜんご}にゆれ、{乗|の}っている{人|ひと}には{快適|かいてき}ではありません。ワンペダル{走行|そうこう}に{慣|な}れていないときや、ペダルを{強|つよ}く{踏|ふ}みすぎたときによく{起|お}こります。{反対|はんたい}はなめらかな{運転|うんてん}です。'})
reading = ('Att ladda och köra en elbil', [
 'En elbil laddas inte på samma sätt som man tankar en bil med bensin. Hur lång laddtiden blir beror på laddaren, på batteriet och på hur fullt batteriet redan är.',
 'Det syns tydligt i bilens laddkurva. När batteriet är nästan tomt kan bilen ta emot mycket effekt, och laddningen går snabbt. När batteriet blir fullare sänker bilen effekten för att skydda batteriet. Därför laddar många bara till 80 procent på långa resor. De sista procenten tar ofta lika lång tid som alla de första.',
 'För att starta laddningen använder man oftast en laddapp i mobilen eller ett laddkort som man håller mot laddaren. Appen visar också var det finns lediga laddare. Hur bra laddinfrastrukturen är skiljer sig mellan olika delar av landet. Längs de stora vägarna i södra Sverige finns många laddare, medan avstånden kan vara längre i norr.',
 'En elbil kan också få tillbaka lite energi medan den kör. Det kallas regenerativ bromsning. När föraren släpper gasen arbetar elmotorn som en generator. Bilens rörelse blir el som går tillbaka till batteriet, i stället för att bli värme i bromsarna. Det fungerar särskilt bra i nedförsbackar och i stadstrafik, där man ofta stannar.',
 'I många elbilar kan man välja enpedalskörning. Då bromsar bilen så mycket när man släpper gasen att den kan stanna helt, och man behöver nästan aldrig bromspedalen. Om man i stället vill att bilen ska rulla vidare en bit, väljer man en svagare inställning. Den som är ny med enpedalskörning kör ofta lite ryckigt de första dagarna. Efter en tid lär man sig att släppa gasen mjukt, och då blir resan jämn och lugn.'],
 [ch('q1', 'detail', 'Varför laddar många bara till 80 procent på långa resor?', ['De sista procenten tar lång tid', 'Batteriet går sönder vid 80 procent', 'Laddkortet slutar fungera', 'Det finns inga laddare i söder'],
     'De sista procenten tar ofta lika lång tid som alla de första.', '{最後|さいご}の{数|すう}パーセントは、それまでの{全部|ぜんぶ}と{同|おな}じくらい{時間|じかん}がかかることがよくあります。'),
  tf('q2', 'detail', 'Avstånden mellan laddarna kan vara längre i norra Sverige.', True,
     'Längs de stora vägarna i södra Sverige finns många laddare, medan avstånden kan vara längre i norr.', 'スウェーデン{南部|なんぶ}の{大|おお}きな{道路|どうろ}{沿|ぞ}いには{充電器|じゅうでんき}がたくさんありますが、{北部|ほくぶ}では{間|あいだ}の{距離|きょり}が{長|なが}いことがあります。'),
  ch('q3', 'usage', 'Vad gör elmotorn vid regenerativ bromsning?', ['Den arbetar som en generator', 'Den värmer bromsarna', 'Den laddar mobilen', 'Den stänger av batteriet'],
     'När föraren släpper gasen arbetar elmotorn som en generator.', 'ドライバーがアクセルを{離|はな}すと、{電動|でんどう}モーターが{発電機|はつでんき}として{働|はたら}きます。'),
  ch('q4', 'inference', 'Varför fungerar regenerativ bromsning bra i stadstrafik?', ['Man stannar ofta där', 'Det finns fler laddare där', 'Bilarna kör fortare där', 'Laddappen fungerar bättre där'],
     'Det fungerar särskilt bra i nedförsbackar och i stadstrafik, där man ofta stannar.', '{下|くだ}り{坂|ざか}や、よく{止|と}まる{町|まち}の{中|なか}の{交通|こうつう}で、{特|とく}によく{働|はたら}きます。'),
  tf('q5', 'inference', 'Att köra ryckigt med enpedalskörning är något som de flesta lär sig bort.', True,
     'Efter en tid lär man sig att släppa gasen mjukt, och då blir resan jämn och lugn.', 'しばらくすると、アクセルをやさしく{離|はな}せるようになり、なめらかで{落|お}ち{着|つ}いた{運転|うんてん}になります。')])
conv = ('Ni pratar om elbilar och hur det är att ladda och köra dem.',
 ['Har du åkt i en elbil? Hur kändes det?', 'Vad skulle vara viktigast för dig: kort laddtid eller lång räckvidd?',
  'Hur bra är laddinfrastrukturen där du bor?', 'Skulle du vilja prova enpedalskörning? Varför eller varför inte?'])
fd(178, 'ladda-och-bromsa-en-elbil', 'Ladda och bromsa en elbil', '{電気自動車|でんきじどうしゃ}の{充電|じゅうでん}とブレーキ',
   'Lär dig förklara hur en elbil laddas, varför laddningen går långsammare mot slutet och hur bilen kan få tillbaka energi när den bromsar.',
   '{電気自動車|でんきじどうしゃ}の{充電|じゅうでん}のしかた、{終|お}わりに{近|ちか}づくと{充電|じゅうでん}が{遅|おそ}くなる{理由|りゆう}、そしてブレーキのときにエネルギーを{取|と}り{戻|もど}すしくみを{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['teknik', 'elbil'])
