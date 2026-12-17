import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v3 import *
fix('s.stående-medicin.1', explanation={'sv': 'Stående medicin är medicin som man tar regelbundet under lång tid, till exempel mot högt blodtryck eller ett hjärta som inte fungerar som det ska. Läkare och sjuksköterskor frågar nästan alltid om man har någon stående medicin, för nya mediciner kan påverka den. Det är bra att ha en lista över sina mediciner med sig.', 'ja': '「stående medicin」は、{高血圧|こうけつあつ}や{心臓|しんぞう}の{不調|ふちょう}などのために、{長|なが}い{間|あいだ}{決|き}まって{飲|の}んでいる{薬|くすり}です。{新|あたら}しい{薬|くすり}が{影響|えいきょう}することがあるので、{医者|いしゃ}や{看護師|かんごし}はほとんど{必|かなら}ず{常用薬|じょうようやく}があるかどうかを{聞|き}きます。{自分|じぶん}の{薬|くすり}のリストを{持|も}っていくとよいでしょう。'})
fix('s.barnsjukdom.1', explanation={'sv': 'Barnsjukdomar är sjukdomar som de flesta förr fick när de var små, och som många bara får en gång. I dag får barn sprutor som skyddar mot många av dem.', 'ja': '「barnsjukdom」は、{昔|むかし}はほとんどの{人|ひと}が{小|ちい}さいころにかかり、{多|おお}くの{人|ひと}が{一度|いちど}しかかからない{病気|びょうき}です。{今|いま}は{子|こ}どもが{予防|よぼう}{注射|ちゅうしゃ}を{受|う}けるので、その{多|おお}くを{防|ふせ}げます。'})
fix('s.vaccinerad.1', defSv='Som har fått en spruta som skyddar mot en sjukdom.', defJa='{病気|びょうき}を{防|ふせ}ぐ{注射|ちゅうしゃ}（ワクチン）を{受|う}けた。')
reading = ('Mormors första besök', [
 'Meis mormor har flyttat från Japan till Sverige. I dag har hon sin första tid hos en läkare, och Mei följer med och hjälper till med svenskan.',
 'I väntrummet får mormor en hälsodeklaration. Där ska hon uppge sina sjukdomar och om hon har någon stående medicin. Mormor tar en tablett mot högt blodtryck varje dag.',
 'Det finns också en fråga om överkänslighet. Mormor kan inte ta en viss sorts medicin, för då får hon utslag.',
 'Läkaren frågar om hennes sjukdomshistoria. – Jag hade alla barnsjukdomar när jag var liten, och jag är vaccinerad mot det mesta, säger mormor. För tio år sedan genomgick hon en operation. Hon blev opererad i höften och var inlagd i två veckor. Det är den enda gången hon har legat på sjukhus.',
 '– Finns det något ärftligt? frågar läkaren. – Ja, högt blodtryck ligger i släkten, säger mormor. Min mamma hade det också.',
 'Läkaren skriver allt i journalen. Sedan gör han en kort undersökning och lyssnar på hjärtat. – Du är frisk och stark för din ålder, säger han och ler. – Om några veckor kommer du att bli kallad till ett nytt besök, så att vi kan ta ett blodprov.'],
 [ch('q1', 'detail', 'Varför följer Mei med?', ['För att hjälpa mormor med svenskan', 'För att hon är sjuk', 'För att boka en tid', 'För att hämta medicin'],
     'I dag har hon sin första tid hos en läkare, och Mei följer med och hjälper till med svenskan.', 'メイはおばあさんのスウェーデン{語|ご}を{手伝|てつだ}うためです。'),
 ch('q2', 'detail', 'Vilken stående medicin har mormor?', ['En tablett mot högt blodtryck', 'Hostmedicin', 'Medicin mot feber', 'Ingen'],
     'Mormor tar en tablett mot högt blodtryck varje dag.', '{毎日|まいにち}、{高血圧|こうけつあつ}の{錠剤|じょうざい}を{飲|の}んでいます。'),
 tf('q3', 'detail', 'Mormor har legat på sjukhus många gånger.', False,
     'Det är den enda gången hon har legat på sjukhus.', '{入院|にゅういん}したのはその1{回|かい}だけです。'),
 ch('q4', 'usage', 'Varför frågar hälsodeklarationen om överkänslighet?', ['Vissa mediciner kan ge en stark reaktion', 'Läkaren vill veta vad hon tycker om', 'Den frågar om hennes familj', 'Den frågar om hon är trött'],
     'Mormor kan inte ta en viss sorts medicin, för då får hon utslag.', '「överkänslighet（{過敏症|かびんしょう}）」は、{体|からだ}がある{薬|くすり}などに{強|つよ}く{反応|はんのう}することです。おばあさんはある{薬|くすり}を{飲|の}むと{発疹|ほっしん}が{出|で}ます。'),
 tf('q5', 'inference', 'Läkaren tycker att mormor mår bra.', True,
     '– Du är frisk och stark för din ålder, säger han och ler.', '{医者|いしゃ}は「{年齢|ねんれい}のわりに{元気|げんき}で{丈夫|じょうぶ}だ」と{言|い}っています。')])
conv = ('Ni pratar om att berätta om sin hälsa för en läkare.',
 ['Vad är viktigt att berätta för en ny läkare?', 'Finns det någon sjukdom som ligger i din släkt?', 'Har du varit inlagd på sjukhus någon gång?', 'Skulle du vilja läsa din egen journal?'])
v3(7, 'beskriva-sjukdomshistoria', 'Beskriva sjukdomshistoria', '{病歴|びょうれき}を{説明|せつめい}する',
   'Lär dig berätta om dina tidigare sjukdomar, operationer och mediciner när du träffar en ny läkare eller fyller i en blankett.',
   '{新|あたら}しい{医者|いしゃ}に{会|あ}うときや{書類|しょるい}に{記入|きにゅう}するときに、これまでの{病気|びょうき}、{手術|しゅじゅつ}、{薬|くすり}について{話|はな}せるようになります。',
   'B1', reading, conv, tags=['hälsa', 'vård', 'vårdbesök'])
