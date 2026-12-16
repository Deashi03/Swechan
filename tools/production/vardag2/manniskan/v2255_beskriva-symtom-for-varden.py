import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v2 import *

YR_SV = 'Yr och yrsel handlar om balansen, och det snurrar i huvudet är ett vardagligt sätt att säga samma sak. Vimmelkantig är lättare och lite lekfullt, svimfärdig betyder att man känner sig så svag att man nästan faller ihop, och svartna för ögonen betyder att allt blir mörkt en kort stund.'
YR_JA = '「yr」と「yrsel」はバランスについての{言葉|ことば}で、「det snurrar i huvudet」は{同|おな}じことを{言|い}う{日常的|にちじょうてき}な{言|い}い{方|かた}です。「vimmelkantig」はもっと{軽|かる}く、{少|すこ}しふざけた{感|かん}じがあります。「svimfärdig」は{力|ちから}が{抜|ぬ}けて{倒|たお}れそうなこと、「svartna för ögonen」は{少|すこ}しの{間|あいだ}{目|め}の{前|まえ}が{真|ま}っ{暗|くら}になることです。'
fix('s.vimmelkantig.1', synonyms=[{'senseId': 's.omtöcknad.1', 'relation': 'near'}], usageNote={'sv': YR_SV, 'ja': YR_JA})
fix('s.svimfärdig.1', synonyms=[{'senseId': 's.omtöcknad.1', 'relation': 'near'}], usageNote={'sv': YR_SV, 'ja': YR_JA},
 defSv='Som känner sig så svag och yr att man snart kan falla ihop.', defJa='とても{弱|よわ}ってめまいがして、もうすぐ{倒|たお}れそうだと{感|かん}じる。',
 explanation={'sv': 'Den som är svimfärdig känner sig så yr och svag att det känns som att man ska falla ihop. Det kan hända när man står länge i värmen, inte har ätit eller ser blod. Då är det bra att sätta sig eller lägga sig ner med benen högt, så att blodet kommer till huvudet igen.',
 'ja': '「svimfärdig」は、めまいがして{力|ちから}が{抜|ぬ}け、{気|き}を{失|うしな}って{倒|たお}れそうに{感|かん}じる{状態|じょうたい}です。{暑|あつ}い{中|なか}で{長|なが}く{立|た}っていたとき、{食事|しょくじ}をしていないとき、{血|ち}を{見|み}たときなどに{起|お}こります。そんなときは{座|すわ}るか、{脚|あし}を{高|たか}くして{横|よこ}になると、{血|ち}が{頭|あたま}に{戻|もど}ってきます。'})
fix('s.aptitlös.1', explanation={'sv': 'Den som är aptitlös vill inte äta, fast det är dags för mat. Det är vanligt när man är sjuk, har feber eller mår illa, men det kan också komma av oro eller av att man är ledsen. Ett par dagar utan lust att äta är oftast inte farligt, men man måste ändå dricka.',
 'ja': '「aptitlös」は、{食事|しょくじ}の{時間|じかん}なのに{食|た}べたくない{状態|じょうたい}です。{病気|びょうき}・{熱|ねつ}・{吐|は}き{気|け}のときによくありますが、{心配|しんぱい}や{悲|かな}しみが{原因|げんいん}のこともあります。{数日|すうじつ}{食欲|しょくよく}がなくてもたいてい{危険|きけん}ではありませんが、{水分|すいぶん}はとらなければなりません。'})

reading = ('Ett samtal till 1177', [
 'Kenji har känt sig dålig i två veckor. Han är trött hela tiden och aptitlös, och han är lite förstoppad. En kväll ringer han sjukvårdsrådgivningen på 1177.',
 'Sjuksköterskan frågar om han har ont. – Lite i magen, säger Kenji. – Hur ont gör det på en smärtskala från noll till tio? – Ungefär en trea. Men ibland blir jag vimmelkantig, och i går kände jag mig nästan svimfärdig i duschen.',
 'Sjuksköterskan tycker att han ska träffa en läkare. Nästa dag går han till vårdcentralen. Läkaren frågar om hans sjukdomshistoria. Kenji har aldrig varit sjuk förut, men hans mamma hade samma problem när hon var ung.',
 'Läkaren tar ett blodprov. Två dagar senare kan Kenji läsa svaret i sin journal på 1177.se. Han har järnbrist.',
 'Han får järntabletter och äter mer kött och bönor. Efter några veckor börjar han piggna till. Han är hungrig igen och orkar gå till jobbet utan att vara trött.'],
 [ch('q1', 'detail', 'Vilka besvär har Kenji?', ['Han är trött och aptitlös', 'Han har ont i ryggen', 'Han har hög feber', 'Han hostar mycket'],
     'Han är trött hela tiden och aptitlös, och han är lite förstoppad.', 'いつも{疲|つか}れていて{食欲|しょくよく}がなく、{少|すこ}し{便秘|べんぴ}もしています。'),
  ch('q2', 'usage', 'Vad betyder det att Kenji kände sig svimfärdig?', ['Han kände sig så svag att han nästan föll ihop', 'Han var mycket hungrig', 'Han var glad', 'Han var arg'],
     'Men ibland blir jag vimmelkantig, och i går kände jag mig nästan svimfärdig i duschen.', '「svimfärdig」は、{力|ちから}が{抜|ぬ}けて{倒|たお}れそうに{感|かん}じることです。'),
  tf('q3', 'detail', 'Kenji har varit sjuk många gånger förut.', False,
     'Kenji har aldrig varit sjuk förut, men hans mamma hade samma problem när hon var ung.', 'ケンジはこれまで{病気|びょうき}をしたことがありません。'),
  ch('q4', 'detail', 'Var läser Kenji svaret på blodprovet?', ['I sin journal på 1177.se', 'I ett brev från sjukhuset', 'I tidningen', 'På en lapp i brevlådan'],
     'Två dagar senare kan Kenji läsa svaret i sin journal på 1177.se.', '2{日後|ふつかご}に、1177.seの{自分|じぶん}のカルテで{結果|けっか}を{読|よ}めます。'),
  tf('q5', 'inference', 'Järntabletterna hjälper Kenji.', True,
     'Efter några veckor börjar han piggna till.', '{数週間後|すうしゅうかんご}、ケンジは{元気|げんき}を{取|と}り{戻|もど}し{始|はじ}めます。'),
 ])
conv = ('Ni pratar om hur man beskriver symtom för vården.',
 ['Har du ringt 1177 någon gång? Vad hände?', 'Hur skulle du beskriva din smärta på en smärtskala?',
  'Vad brukar du göra när du är aptitlös?', 'Hur får man råd om vård i Japan?'])
v2(255, 'beskriva-symtom-for-varden', 'Beskriva symtom för vården', '{医療機関|いりょうきかん}に{症状|しょうじょう}を{説明|せつめい}する',
   'Lär dig beskriva hur du mår när du ringer 1177 eller träffar en läkare, och förstå vad vården frågar om.',
   '1177に{電話|でんわ}したり{医者|いしゃ}に{会|あ}ったりするときに{体調|たいちょう}を{説明|せつめい}し、{医療機関|いりょうきかん}に{何|なに}を{聞|き}かれるかがわかるようになります。',
   'B2', reading, conv, tags=['hälsa', 'vård', 'symtom'])
