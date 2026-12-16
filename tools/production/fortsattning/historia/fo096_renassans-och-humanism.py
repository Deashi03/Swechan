import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fo import *

fix('s.humanism.2', defSv='Ett sätt att se på livet som bygger på förnuft och respekt för alla människor, utan religion.')
fix('s.återupptäcka.1', explanation={'sv': 'Att återupptäcka betyder att upptäcka något en gång till. Det kan vara något som har varit borta eller glömt länge, till exempel gamla böcker, en gammal maträtt eller något man tyckte om att göra förr men hade slutat med. Under renässansen återupptäckte man många texter från Grekland och Rom.',
    'ja': '「återupptäcka」は、{何|なに}かをもう{一度|いちど}{発見|はっけん}することです。{古|ふる}い{本|ほん}、{昔|むかし}の{料理|りょうり}、{前|まえ}は{好|す}きだったのにやめていたことなど、{長|なが}い{間|あいだ}なくなっていたり{忘|わす}れられていたりしたものに{使|つか}います。ルネサンスの{時代|じだい}には、ギリシャやローマの{多|おお}くの{書物|しょもつ}が{再発見|さいはっけん}されました。'})
fix('s.människosyn.1', synonyms=[{'senseId': 's.livsåskådning.1', 'relation': 'related'}], usageNote={'sv': 'Människosyn handlar bara om hur man ser på människor. Livsfilosofi är hur man själv vill leva, och en livsfråga är en stor fråga om livet.',
    'ja': '「människosyn」は{人間|にんげん}をどう{見|み}るかだけを{表|あらわ}します。「livsfilosofi」は{自分|じぶん}がどう{生|い}きたいか、「livsfråga」は{人生|じんせい}についての{大|おお}きな{問|と}いです。'})

reading = ('En ny tid i Florens', [
 'På 1400-talet var Florens i Italien en rik stad full av konstnärer, forskare och handelsmän. Här började den period som vi i dag kallar renässansen. Ordet betyder att något föds igen.',
 'Många ville återupptäcka gamla texter från Grekland och Rom. De som läste och studerade texterna kallades humanister, och deras sätt att tänka kallas humanism. De hade en ny människosyn: varje människa kunde lära sig mycket och skapa något stort. Därför blev bildning viktig.',
 'Konstnärerna började måla på ett nytt sätt. De målade porträtt av rika köpmän och deras familjer, inte bara bilder från Bibeln. Med perspektiv fick bilderna djup, så att det såg ut som om man tittade in i ett rum eller ut över ett landskap.',
 'Livet var ändå kort för de flesta. Medellivslängden var låg, bland annat för att många barn dog när de var små. Den som överlevde de första åren kunde däremot ofta bli ganska gammal.',
 'Humanisterna läste också om Roms republik, där medborgarna valde sina ledare. De gamla idéerna levde kvar länge. När folket i Nordamerika förde sitt frihetskrig mot Storbritannien på 1770-talet, var det många som pekade på Rom som en förebild.',
 ], [
 ch('q1', 'detail', 'Var började renässansen?', ['I Italien', 'I Sverige', 'I Tyskland', 'I Grekland'],
    'Här började den period som vi i dag kallar renässansen.',
    'ルネサンスはイタリアのフィレンツェで{始|はじ}まりました。'),
 ch('q2', 'usage', 'Vad betyder det att humanisterna ville återupptäcka gamla texter?', ['De ville hitta och läsa texter som många hade glömt', 'De ville skriva nya texter', 'De ville sälja gamla böcker', 'De ville bränna gamla böcker'],
    'Många ville återupptäcka gamla texter från Grekland och Rom.',
    '「återupptäcka」は、{忘|わす}れられていたものをもう{一度|いちど}{見|み}つけることです。'),
 tf('q3', 'detail', 'Konstnärerna under renässansen målade bara bilder från Bibeln.', False,
    'De målade porträtt av rika köpmän och deras familjer, inte bara bilder från Bibeln.',
    '{画家|がか}たちは{聖書|せいしょ}の{絵|え}だけでなく、{裕福|ゆうふく}な{商人|しょうにん}とその{家族|かぞく}の{肖像画|しょうぞうが}も{描|か}きました。'),
 ch('q4', 'detail', 'Varför var medellivslängden låg?', ['Många barn dog när de var små', 'Alla vuxna dog unga', 'Det fanns för mycket mat', 'Konstnärerna arbetade för hårt'],
    'Medellivslängden var låg, bland annat för att många barn dog när de var små.',
    '{幼|おさな}いうちに{亡|な}くなる{子|こ}どもが{多|おお}かったので、{平均寿命|へいきんじゅみょう}は{短|みじか}かったのです。'),
 tf('q5', 'inference', 'Idéer från renässansen fick betydelse långt efter renässansen.', True,
    'De gamla idéerna levde kvar länge.',
    '{何百年|なんびゃくねん}も{後|あと}のアメリカ{独立戦争|どくりつせんそう}でも、ローマが{手本|てほん}とされました。'),
 ])
conv = ('Ni pratar om renässansen och vad den betyder i dag.',
 ['Vilket konstverk från renässansen känner du till?', 'Vad betyder bildning för dig?',
  'Hur ser människosynen ut i ditt land, till exempel i skolan?', 'Vilka gamla idéer tycker du att vi borde återupptäcka i dag?'])
fo(96, 'renassans-och-humanism', 'Renässans och humanism', 'ルネサンスと{人文主義|じんぶんしゅぎ}',
   'Lär dig förklara vad renässansen och humanismen var, hur konsten förändrades och hur gamla idéer levde vidare.',
   'ルネサンスと{人文主義|じんぶんしゅぎ}とは{何|なに}だったのか、{芸術|げいじゅつ}がどう{変|か}わったのか、そして{古|ふる}い{考|かんが}えがどう{受|う}け{継|つ}がれたのかを{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['historia', 'tidigmodern tid', 'konst'],
   factSources=[('Renässansen började i Italien, med Florens som ett centrum på 1400-talet; humanisterna studerade antikens texter.', 'Nationalencyklopedin, artiklarna renässans och humanism', 'aldrig'),
    ('Den amerikanska revolutionens ledare hämtade förebilder från den romerska republiken; frihetskriget mot Storbritannien varade 1775–1783.', 'Encyclopaedia Britannica, American Revolution', 'aldrig')])
