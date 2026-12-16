import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
fix('s.hyresgästförening.1', explanation={
    'sv': 'I Sverige förhandlas hyrorna för de flesta lägenheter som man hyr fram mellan hyresvärdarna och Hyresgästföreningen. Föreningen har lokala grupper i många bostadsområden. Där kan hyresgästerna träffas, ställa frågor om renoveringar och få råd om sina rättigheter.',
    'ja': 'スウェーデンでは、{多|おお}くの{賃貸住宅|ちんたいじゅうたく}の{家賃|やちん}は、{大家|おおや}と{借家人組合|しゃっかにんくみあい}の{交渉|こうしょう}で{決|き}まります。この{組合|くみあい}は{多|おお}くの{住宅地|じゅうたくち}に{地元|じもと}のグループをもっています。そこで{借|か}り{主|ぬし}は{集|あつ}まって、{改修|かいしゅう}について{質問|しつもん}したり、{自分|じぶん}たちの{権利|けんり}について{助言|じょげん}をもらったりできます。'})
fix('s.standardhöjning.1', defSv='När en bostad blir bättre och finare än förut, till exempel med ett nytt kök eller en diskmaskin.',
    defJa='{新|あたら}しい{台所|だいどころ}や{食器洗|しょっきあら}い{機|き}などで、{住|す}まいが{前|まえ}より{良|よ}く、きれいになること。')
fix('s.renoveringsvräkning.1', explanation={
    'sv': 'Ordet renoveringsvräkning betyder att någon måste flytta från sin bostad fast hen inte vill, eftersom hyran har blivit för hög efter en renovering. Det används i debatten om renoveringar i äldre hyreshus, när hyran höjs så mycket att många inte har råd att bo kvar. Det är ett starkt ord, och hyresvärdarna själva använder det sällan.',
    'ja': '「renoveringsvräkning」は、{改修|かいしゅう}の{後|あと}に{家賃|やちん}が{高|たか}くなりすぎて、{住|す}みたいのに{住|す}まいから{出|で}ていかなければならなくなることです。{古|ふる}い{賃貸住宅|ちんたいじゅうたく}の{改修|かいしゅう}で{家賃|やちん}が{大幅|おおはば}に{上|あ}がり、{多|おお}くの{人|ひと}が{住|す}み{続|つづ}けられなくなることについての{議論|ぎろん}で{使|つか}われます。{強|つよ}い{言葉|ことば}なので、{大家|おおや}{自身|じしん}はあまり{使|つか}いません。'})
reading = ('När ett bostadsområde rustas upp', [
 'Många hyreshus i Sverige byggdes på 1960- och 70-talen, och i dag behöver de rustas upp. Rören för vatten och avlopp håller ungefär 50 år, så i många hus behövs ett stambyte. Fasaderna kan också vara slitna, och då behövs en fasadrenovering. Ibland blir det en större ombyggnad, och i vissa fall blir det rivning av gamla hus.',
 'Under ett stambyte går det inte att bo kvar i lägenheten, eftersom badrummet och köket rivs ut. Hyresvärden erbjuder då ofta en evakueringslägenhet i samma område under några veckor eller månader.',
 'Det är skillnad på att laga det som är gammalt och att göra lägenheten bättre än förut. Om hyresvärden bara byter trasiga rör ska hyran inte höjas för det. Men vid en standardhöjning, till exempel ett nytt kök med diskmaskin, får hyran bli högre. Hyresgästen måste i allmänhet säga ja till en standardhöjning.',
 'Hyresgästföreningen hjälper hyresgäster och förhandlar med hyresvärdarna. Föreningen varnar för renoveringsvräkningar: när hyran efter en renovering blir så hög att många inte har råd att bo kvar och måste flytta.',
 'Om det händer i ett helt område kan det leda till gentrifiering. Området blir populärare och dyrare, och människor med mer pengar flyttar in medan andra flyttar ut. Men en renovering kan också göra ett område tryggare. På en trygghetsvandring går invånare, kommunen och ofta polisen runt i området och letar efter platser som känns otrygga, till exempel mörka gångvägar.'],
 [ch('q1', 'detail', 'Hur länge håller rören för vatten och avlopp ungefär?', ['50 år', '10 år', '100 år', '5 år'],
     'Rören för vatten och avlopp håller ungefär 50 år, så i många hus behövs ett stambyte.', '{水道管|すいどうかん}と{排水管|はいすいかん}はおよそ50{年|ねん}もちます。'),
  ch('q2', 'usage', 'Vilket ord passar? Familjen bor i en annan lägenhet medan deras egen renoveras. Den kallas en …', ['evakueringslägenhet', 'hyresgästförening', 'trygghetsvandring', 'fasadrenovering'],
     'Hyresvärden erbjuder då ofta en evakueringslägenhet i samma område under några veckor eller månader.', '{自分|じぶん}の{部屋|へや}の{改修中|かいしゅうちゅう}に{住|す}む{部屋|へや}を「evakueringslägenhet（{仮住|かりず}まいの{部屋|へや}）」と{言|い}います。'),
  tf('q3', 'inference', 'Hyran ska höjas när hyresvärden byter trasiga rör.', False,
     'Om hyresvärden bara byter trasiga rör ska hyran inte höjas för det.', '{壊|こわ}れた{管|くだ}を{替|か}えるだけなら、{家賃|やちん}を{上|あ}げてはいけません。'),
  tf('q4', 'detail', 'Hyresgästen måste i allmänhet säga ja till en standardhöjning.', True,
     'Hyresgästen måste i allmänhet säga ja till en standardhöjning.', '{設備|せつび}のグレードアップには、ふつう{借|か}り{主|ぬし}の{同意|どうい}が{必要|ひつよう}です。'),
  ch('q5', 'inference', 'Vad är målet med en trygghetsvandring?', ['Att hitta platser som känns otrygga', 'Att höja hyrorna', 'Att riva gamla hus', 'Att hitta nya hyresgäster'],
     'På en trygghetsvandring går invånare, kommunen och ofta polisen runt i området och letar efter platser som känns otrygga, till exempel mörka gångvägar.', '{不安|ふあん}を{感|かん}じる{場所|ばしょ}を{見|み}つけて、{地区|ちく}をより{安全|あんぜん}にするためです。')])
conv = ('Ni pratar om renoveringar och om hur ett bostadsområde förändras.',
 ['Har du bott i ett hus där man gjorde en stor renovering? Hur var det?', 'Vad tycker du är viktigast när ett gammalt bostadsområde rustas upp?',
  'Finns det gentrifiering i städer i Japan? Ge ett exempel.', 'Vilka platser i ditt område känns otrygga på kvällen, och vad kan man göra åt det?'])
fd(75, 'nar-bostadsomraden-rustas-upp', 'När bostadsområden rustas upp', '{住宅地|じゅうたくち}の{改修|かいしゅう}',
   'Lär dig förklara vad som händer när gamla hyreshus renoveras, vilka rättigheter hyresgästerna har och hur en renovering kan förändra ett helt område.',
   '{古|ふる}い{賃貸住宅|ちんたいじゅうたく}が{改修|かいしゅう}されるときに{何|なに}が{起|お}きるか、{借|か}り{主|ぬし}にどんな{権利|けんり}があるか、そして{改修|かいしゅう}が{地区|ちく}{全体|ぜんたい}をどう{変|か}えうるかを{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['samhälle', 'boende'])
