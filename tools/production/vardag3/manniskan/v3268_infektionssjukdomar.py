import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v3 import *
fix('s.uteblivet-besök.1', defSv='När man inte kommer till en bokad tid och inte har hört av sig innan.',
    defJa='{予約|よやく}した{時間|じかん}に{来|こ}ず、{前|まえ}もって{連絡|れんらく}もしなかったこと。',
    explanation={
    'sv': 'Ett uteblivet besök är när man har en bokad tid men inte kommer och inte har hört av sig. I många regioner får man betala för ett uteblivet besök, även om besöket annars hade varit gratis. Tiden kunde ha gått till någon annan som behövde den. Därför är det viktigt att ringa i tid om man inte kan komma.',
    'ja': '「uteblivet besök」は、{予約|よやく}があるのに{来|こ}ず、{連絡|れんらく}もしなかったことです。{多|おお}くの{地域|ちいき}では、ふだんは{無料|むりょう}の{受診|じゅしん}でも、{無断|むだん}キャンセルには{料金|りょうきん}がかかります。その{時間|じかん}は、{必要|ひつよう}としているほかの{人|ひと}に{使|つか}えたはずです。だから、{行|い}けないときは{早|はや}めに{電話|でんわ}することが{大切|たいせつ}です。'},
    usageNote={
    'sv': 'Ett uteblivet besök är en läkartid som man inte kom till och inte ringde om.',
    'ja': '「uteblivet besök」は、{行|い}かず、{電話|でんわ}もしなかった{診察|しんさつ}の{予約|よやく}のことです。'})
reading = ('En sommar med sjukdomar', [
 'I juli fick Alis son Omar vattkoppor. Han hade kliande blåsor över hela kroppen och fick vara hemma från förskolan i en vecka. Ali ringde 1177. – Vattkoppor är en vanlig infektionssjukdom hos barn, sa sjuksköterskan. Den går oftast över av sig själv.',
 'Några veckor senare såg Ali en röd ring på sitt ben. Han hade blivit biten av en fästing i skogen. Han bokade en tid på vårdcentralen och fick en sms-påminnelse dagen innan. Läkaren sa att det var borrelia och gav honom medicin.',
 'Läkaren frågade också om hans sjukdomshistoria. – Har du haft någon lång sjukhusvistelse? Ali berättade att han låg på sjukhus i två veckor under pandemin. – Och finns det sjukdomar som brukar ligga i släkten? – Min pappa har högt blodtryck, men min mormor är 92 och frisk och kry.',
 'Ali skulle egentligen komma tillbaka efter två veckor, men han glömde tiden. Det blev ett uteblivet besök, och han fick en räkning. – Nästa gång ringer jag om jag inte kan komma, säger han.',
 'Nu ska Alis lilla dotter få sina första vaccin på BVC. Ett av dem skyddar mot kikhosta, som kan vara farlig för bebisar. Ali har satt en påminnelse i mobilen.',
 ], [
  ch('q1', 'detail', 'Vad fick Omar i juli?', ['Vattkoppor', 'Borrelia', 'Kikhosta', 'Influensa'],
     'I juli fick Alis son Omar vattkoppor.', 'オマルは{水|みず}ぼうそうにかかりました。'),
  ch('q2', 'usage', 'Hur fick Ali borrelia?', ['Han blev biten av en fästing.', 'Han fick det av Omar.', 'Han åt dålig mat.', 'Han badade i en sjö.'],
     'Han hade blivit biten av en fästing i skogen.', '{森|もり}でダニに{刺|さ}されたからです。'),
  tf('q3', 'detail', 'Alis mormor är sjuk.', False,
     '– Min pappa har högt blodtryck, men min mormor är 92 och frisk och kry.', 'おばあさんは92{歳|さい}でとても{元気|げんき}です。'),
  tf('q4', 'inference', 'Ali betalade för ett besök som han inte kom till.', True,
     'Det blev ett uteblivet besök, och han fick en räkning.', '{無断|むだん}キャンセルになり、{請求書|せいきゅうしょ}が{届|とど}きました。'),
  ch('q5', 'detail', 'Vad skyddar ett av dotterns vaccin mot?', ['Kikhosta', 'Vattkoppor', 'Borrelia', 'Högt blodtryck'],
     'Ett av dem skyddar mot kikhosta, som kan vara farlig för bebisar.', '{百日咳|ひゃくにちぜき}を{予防|よぼう}するワクチンがあります。'),
 ])
conv = ('Ni pratar om infektionssjukdomar och om att gå till läkaren.',
 ['Vilka barnsjukdomar hade du när du var liten?', 'Vad gör du efter en dag i skogen, för att inte få borrelia?', 'Ligger någon sjukdom i släkten hos dig?', 'Får man betala för ett uteblivet besök i Japan?'])
v3(268, 'infektionssjukdomar', 'Infektionssjukdomar', '{感染症|かんせんしょう}',
   'Lär dig prata om vanliga infektionssjukdomar hos barn och vuxna, berätta om din sjukdomshistoria för en läkare och förstå regler för bokade tider.',
   '{子|こ}どもや{大人|おとな}によくある{感染症|かんせんしょう}について{話|はな}し、{医師|いし}に{自分|じぶん}の{病歴|びょうれき}を{伝|つた}え、{予約|よやく}のルールを{理解|りかい}できるようになります。',
   'B1', reading, conv, tags=['hälsa', 'sjukdom', 'vård'])
