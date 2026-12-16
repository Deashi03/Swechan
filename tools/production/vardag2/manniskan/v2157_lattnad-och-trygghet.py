import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v2 import *

fix('s.lättnad.1', explanation={'sv': 'Lättnad är känslan när något jobbigt eller farligt är över, till exempel när man får ett bra svar från sjukhuset. Man säger ofta att man känner en stor lättnad.',
 'ja': '「lättnad」は、たとえば{病院|びょういん}からよい{返事|へんじ}をもらったときなど、{大変|たいへん}なことや{危険|きけん}なことが{終|お}わったときの{気持|きも}ちです。よく「känna en stor lättnad」（とてもほっとする）と{言|い}います。'})
fix('s.ombonad.1', explanation={'sv': 'Ombonad beskriver ett hem eller ett rum som känns varmt och tryggt, ofta med mjuka filtar och kuddar, levande ljus och personliga saker. Det liknar mysig men handlar mer om att rummet känns skyddat och att någon tar hand om det. Ordet passar bra till den svenska vintern, när man vill ha det varmt inne.',
 'ja': '「ombonad」は、やわらかい{毛布|もうふ}やクッション・ろうそく・{思|おも}い{出|で}の{品|しな}などがあって、{暖|あたた}かく{安心|あんしん}できる{家|いえ}や{部屋|へや}を{表|あらわ}します。「mysig（{居心地|いごこち}のよい）」に{似|に}ていますが、{守|まも}られていて{手入|てい}れが{行|い}き{届|とど}いている{感|かん}じが{強|つよ}い{言葉|ことば}です。{家|いえ}の{中|なか}を{暖|あたた}かくしたいスウェーデンの{冬|ふゆ}によく{合|あ}う{言葉|ことば}です。'})

reading = ('Trygg i Sverige', [
 'Aikos mamma i Japan har gjort en operation i dag. Aiko har väntat hela dagen. När hennes pappa ringer och säger att allt gick bra, känner hon en stor lättnad.',
 'Efter samtalet tänker hon på sina första år i Sverige. Då kände hon sig ofta otrygg. Hon förstod inte språket eller hur saker fungerade, och otryggheten gjorde henne trött.',
 'Men med tiden har allt fallit på plats. Hon har fått vänner, ett jobb och en ombonad lägenhet. Nu kan hon känna sig hemma i Sverige. Hon har en känsla av tillhörighet.',
 'Erik är en stor del av hennes trygghet. Han visar omtanke varje dag. När hon är ledsen ger han henne en kram.',
 'På kvällen har någon ätit upp alla kakorna i köket. – Jag är oskyldig! säger Leo, med choklad runt munnen. Aiko och Erik skrattar. Det är skönt att vara hemma.'],
 [ch('q1', 'detail', 'Varför känner Aiko lättnad?', ['Hennes mammas operation gick bra', 'Hon har fått ett nytt jobb', 'Erik har kommit hem', 'Hon har klarat ett prov'],
     'När hennes pappa ringer och säger att allt gick bra, känner hon en stor lättnad.', 'お{母|かあ}さんの{手術|しゅじゅつ}がうまくいったので、ほっとしました。'),
  tf('q2', 'detail', 'Aiko kände sig trygg de första åren i Sverige.', False,
     'Då kände hon sig ofta otrygg.', '{最初|さいしょ}のころは、よく{不安|ふあん}を{感|かん}じていました。'),
  ch('q3', 'usage', 'Vad betyder det att allt har fallit på plats för Aiko?', ['Livet fungerar och känns rätt nu', 'Hennes saker har ramlat ner', 'Hon har flyttat igen', 'Allt är rörigt'],
     'Men med tiden har allt fallit på plats.', '「falla på plats」は、{物事|ものごと}がうまくいき、しっくりくるようになったという{意味|いみ}です。'),
  tf('q4', 'inference', 'Leo har nog ätit kakorna.', True,
     '– Jag är oskyldig! säger Leo, med choklad runt munnen.', 'レオは「{僕|ぼく}は{悪|わる}くない」と{言|い}いますが、{口|くち}のまわりにチョコレートがついています。'),
  tf('q5', 'inference', 'Aiko trivs i Sverige nu.', True,
     'Nu kan hon känna sig hemma i Sverige.', '{今|いま}はスウェーデンでくつろいで{暮|く}らせます。'),
 ])
conv = ('Ni pratar om vad som gör att man känner sig trygg och hemma.',
 ['När kände du en stor lättnad senast?', 'Vad gör ett hem ombonat för dig?',
  'Var känner du dig mest hemma? Varför?', 'Hur visar man omtanke i Japan och i Sverige?'])
v2(157, 'kanna-sig-trygg-och-hemma', 'Lättnad och trygghet', '{安堵|あんど}と{安心|あんしん}',
   'Lär dig beskriva känslor av lättnad, trygghet och otrygghet och berätta vad som får dig att känna dig hemma.',
   'ほっとした{気持|きも}ち、{安心|あんしん}や{不安|ふあん}を{表|あらわ}し、どんなときにくつろげるかを{話|はな}せるようになります。',
   'B1', reading, conv, tags=['känslor', 'trygghet', 'hemmet'])
