import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
fix('s.uppoffring.1', explanation={
 'sv': 'En uppoffring är något som man själv väljer att ge upp, eftersom något annat är viktigare, till exempel tid, pengar eller ett drömjobb. Man gör uppoffringar för sin familj, för en utbildning eller för sitt arbete. Ordet visar att det kostar något att välja.',
 'ja': '「uppoffring」は、ほかのことのほうが{大切|たいせつ}なので、{時間|じかん}・お{金|かね}・{夢|ゆめ}の{仕事|しごと}などを{自分|じぶん}から{手放|てばな}すことです。{家族|かぞく}や{教育|きょういく}、{仕事|しごと}のために「göra uppoffringar（{犠牲|ぎせい}を{払|はら}う）」と{言|い}います。{選|えら}ぶことには{代償|だいしょう}がある、ということを{表|あらわ}す{言葉|ことば}です。'})
fix('s.överlåta.1', examples=[
 {'sv': 'Karin överlät sin biljett till Kenji.', 'ja': 'カリンは{自分|じぶん}のチケットをケンジに{譲|ゆず}りました。'},
 {'sv': 'Lägenheten överläts till hennes son.', 'ja': 'そのマンションは{彼女|かのじょ}の{息子|むすこ}に{譲渡|じょうと}された。'}],
 explanation={
 'sv': 'Överlåta är ett formellt ord som betyder att man ger något som är ens eget, till exempel en rätt, en lägenhet eller en biljett, till någon annan. Föräldrar kan till exempel överlåta några av sina lediga dagar med barnet till varandra. Ordet är vanligt i avtal och lagar.',
 'ja': '「överlåta」はかたい{言葉|ことば}で、{権利|けんり}・アパート・チケットなど、{自分|じぶん}のものをほかの{人|ひと}に{渡|わた}すことです。たとえば{両親|りょうしん}は、{子|こ}どもと{過|す}ごす{休|やす}みの{日|ひ}の{一部|いちぶ}をお{互|たが}いに{譲|ゆず}ることができます。{契約|けいやく}や{法律|ほうりつ}でよく{使|つか}われる{言葉|ことば}です。'})
fix('s.undermedveten.1', explanation={
 'sv': 'Undermedveten beskriver tankar, känslor och minnen som påverkar oss utan att vi märker det. Forskare menar att mycket av det vi gör styrs av det undermedvetna, till exempel vad vi tycker om eller vilka vi litar på. Ordet används också i uttrycket i det undermedvetna.',
 'ja': '「undermedveten」は、{気|き}づかないうちに{私|わたし}たちに{影響|えいきょう}する{考|かんが}え・{感情|かんじょう}・{記憶|きおく}を{表|あらわ}します。{何|なに}が{好|す}きか、{誰|だれ}を{信|しん}じるかなど、{行動|こうどう}の{多|おお}くは{潜在意識|せんざいいしき}に{左右|さゆう}されていると{研究者|けんきゅうしゃ}は{考|かんが}えています。「i det undermedvetna（{潜在意識|せんざいいしき}の{中|なか}で）」という{表現|ひょうげん}でも{使|つか}います。'})
reading = ('Vem är jag, och vad är vi?', [
 'Varför lyder människor en stat? På 1600-talet gav filosofen John Locke ett svar som många fortfarande diskuterar. Människorna överlåter en del av sin frihet till staten. I gengäld skyddar staten deras liv och deras egendom. Avtalet är alltså ömsesidigt: om staten inte skyddar folket, har folket rätt att byta ut sina ledare.',
 'Locke menade också att vissa rättigheter är universella. De gäller alla människor, i alla länder, oavsett vad kungen säger. Den tanken finns kvar i dag, till exempel i FN:s förklaring om de mänskliga rättigheterna från 1948.',
 'Men en människa är inte bara en fri individ. Vi lever i grupper, och ibland gör vi en uppoffring för gruppen. Gruppen kan också styra oss mer än vi tror. Grupptryck märks inte alltid. Ofta följer vi de andra på ett undermedvetet sätt, utan att vi har bestämt oss för det.',
 'En annan gammal fråga är vad en människa består av. Filosofen Descartes skrev på 1600-talet att vi har en andlig själ och en materiell kropp. Kroppen kan man mäta och väga, men själen kan tänka och tvivla. Hur de två hänger ihop har filosofer diskuterat sedan dess.',
 'Locke frågade också vad som gör att jag är samma person i dag som för tio år sedan. Kroppen förändras hela tiden. Hans svar var minnet: jag är den som minns det jag har gjort. Men vad händer då med en människa som får minnesförlust? Är hon fortfarande samma person? Frågan är svår, och filosofer är inte överens.',
 ], [
  ch('q1', 'detail', 'Vad får människorna av staten enligt Locke?', ['Skydd för sitt liv och sin egendom', 'Mer frihet än förut', 'Pengar och mat', 'En andlig själ'],
     'I gengäld skyddar staten deras liv och deras egendom.', 'その{代|か}わりに、{国家|こっか}は{人々|ひとびと}の{命|いのち}と{財産|ざいさん}を{守|まも}ります。'),
  tf('q2', 'detail', 'Enligt Locke gäller vissa rättigheter bara i några länder.', False,
     'De gäller alla människor, i alla länder, oavsett vad kungen säger.', 'それらの{権利|けんり}は、{王|おう}が{何|なに}と{言|い}おうと、すべての{国|くに}のすべての{人|ひと}に{当|あ}てはまります。'),
  ch('q3', 'usage', 'Vilket ord passar? Själen är … och kroppen är materiell.', ['andlig', 'universell', 'ömsesidig', 'undermedveten'],
     'Filosofen Descartes skrev på 1600-talet att vi har en andlig själ och en materiell kropp.', 'デカルトは、{人|ひと}には{精神的|せいしんてき}な{魂|たましい}と{物質的|ぶっしつてき}な{体|からだ}があると{書|か}きました。'),
  tf('q4', 'inference', 'Man kan följa en grupp utan att själv märka det.', True,
     'Ofta följer vi de andra på ett undermedvetet sätt, utan att vi har bestämt oss för det.', '{私|わたし}たちは{自分|じぶん}で{決|き}めたわけでもないのに、{無意識|むいしき}のうちにほかの{人|ひと}に{従|したが}うことがよくあります。'),
  ch('q5', 'inference', 'Varför blir minnesförlust ett problem för Lockes svar?', ['Han menade att minnet gör oss till samma person', 'Han menade att kroppen aldrig förändras', 'Han trodde inte på själen', 'Han menade att staten bestämmer vem man är'],
     'Hans svar var minnet: jag är den som minns det jag har gjort.', 'ロックの{答|こた}えは{記憶|きおく}でした。{自分|じぶん}がしたことを{覚|おぼ}えている{人|ひと}が「わたし」だというのです。'),
 ])
conv = ('Ni pratar om individen, gruppen och staten.',
 ['Har du någon gång gjort en uppoffring för en grupp? Vad hände?', 'När har du känt grupptryck, och hur gjorde du?',
  'Tror du att det finns universella rättigheter? Vilka?', 'Är du samma person i dag som när du var barn? Varför eller varför inte?'])
fd(21, 'individ-samhalle-och-identitet', 'Individ, samhälle och identitet', '{個人|こじん}、{社会|しゃかい}、アイデンティティ',
   'Lär dig förklara klassiska tankar om varför vi lyder staten, hur gruppen påverkar oss och vad som gör en människa till samma person över tid.',
   'なぜ{人|ひと}は{国家|こっか}に{従|したが}うのか、グループが{私|わたし}たちにどう{影響|えいきょう}するか、そして{人|ひと}が{時|とき}を{経|へ}ても{同|おな}じ{人|ひと}であるのはなぜかについて、{古典的|こてんてき}な{考|かんが}え{方|かた}を{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['historia', 'filosofi', 'samhälle'])
