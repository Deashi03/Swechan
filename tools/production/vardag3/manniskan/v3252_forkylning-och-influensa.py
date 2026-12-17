import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v3 import *
fix('s.luftvägsinfektion.1', synonyms=[{'senseId': 's.halsfluss.1', 'relation': 'related'}], explanation={
    'sv': 'Luftvägsinfektion är ett ord för alla infektioner i de delar av kroppen där luften går: näsan, halsen, luftrören och lungorna. Förkylning och influensa är luftvägsinfektioner. De flesta orsakas av virus, och då hjälper inte medicin mot bakterier. Vården använder ordet mycket, till exempel i råd om när man ska stanna hemma.',
    'ja': '「luftvägsinfektion」は、{鼻|はな}・{喉|のど}・{気管支|きかんし}・{肺|はい}など、{空気|くうき}が{通|とお}る{体|からだ}の{部分|ぶぶん}の{感染症|かんせんしょう}すべてを{指|さ}す{言葉|ことば}です。{風邪|かぜ}もインフルエンザも{気道感染症|きどうかんせんしょう}です。ほとんどはウイルスが{原因|げんいん}なので、{細菌|さいきん}に{効|き}く{薬|くすり}は{効|き}きません。{医療機関|いりょうきかん}は、いつ{家|いえ}で{休|やす}むべきかという{助言|じょげん}などで、この{言葉|ことば}をよく{使|つか}います。'},
    usageNote={
    'sv': 'Luftvägsinfektion är ett brett ord. Förkylning, influensa och bihåleinflammation är olika sorter. Bihåleinflammation sitter i de små rummen runt näsan.',
    'ja': '「luftvägsinfektion」は{広|ひろ}い{意味|いみ}の{言葉|ことば}です。{風邪|かぜ}・インフルエンザ・{副鼻腔炎|ふくびくうえん}はその{種類|しゅるい}です。{副鼻腔炎|ふくびくうえん}は{鼻|はな}のまわりの{小|ちい}さな{空洞|くうどう}に{起|お}こります。'})
fix('s.bihåleinflammation.1', synonyms=[{'senseId': 's.halsfluss.1', 'relation': 'related'}], explanation={
    'sv': 'Runt näsan, under ögonen och i pannan finns små tomma rum i skelettet. Vid en bihåleinflammation blir de fulla av slem, och då gör det ont i ansiktet, särskilt när man böjer sig framåt. Man är ofta täppt i näsan länge. Det går oftast över av sig själv, men ibland behövs medicin.',
    'ja': '{鼻|はな}のまわり、{目|め}の{下|した}、{額|ひたい}には、{骨|ほね}の{中|なか}に{小|ちい}さな{空洞|くうどう}があります。{副鼻腔炎|ふくびくうえん}になるとそこが{鼻水|はなみず}でいっぱいになり、とくに{前|まえ}かがみになると{顔|かお}が{痛|いた}みます。{鼻|はな}が{長|なが}い{間|あいだ}つまることもよくあります。たいていは{自然|しぜん}に{治|なお}りますが、{薬|くすり}が{必要|ひつよう}なこともあります。'},
    usageNote={
    'sv': 'En bihåleinflammation kommer ofta efter en luftvägsinfektion, till exempel en förkylning. Den ger ont i ansiktet och pannan, medan en vanlig förkylning mest känns i näsan och halsen.',
    'ja': '{副鼻腔炎|ふくびくうえん}は、{風邪|かぜ}などの{気道感染症|きどうかんせんしょう}のあとによく{起|お}こります。{顔|かお}や{額|ひたい}が{痛|いた}むのに{対|たい}し、ふつうの{風邪|かぜ}はおもに{鼻|はな}と{喉|のど}に{症状|しょうじょう}が{出|で}ます。'})
reading = ('En vinter med virus', [
 'Nu har förkylningssäsongen börjat. På Annas jobb är hälften av kollegorna hemma. Själv vaknar Anna en måndag och känner sig krasslig. Hon är snuvig och har lite ont i halsen. – Jag har nog blivit förkyld, tänker hon.',
 'Hennes sambo Omar mår mycket sämre. Han fick plötsligt hög feber och muskelvärk i hela kroppen. Han kan knappt gå upp ur sängen. Det låter som influensa.',
 'Anna ringer 1177 för att få råd. Sjuksköterskan förklarar att båda har en luftvägsinfektion som kommer av virus. – Förkylningen kommer att gå över av sig själv på en vecka. Influensa har ett snabbare sjukdomsförlopp, men man kan vara trött länge efteråt. Vila och drick mycket.',
 'Efter en vecka är Omar frisk, men Anna är fortfarande täppt i näsan. Nu gör det ont i ansiktet när hon böjer sig framåt. Hon går till vårdcentralen, och läkaren säger att hon har fått en bihåleinflammation.',
 '– Nästa höst tar vi influensavaccin båda två, säger Omar. Vi har inte tid att vara sjuka en hel vinter!',
 ], [
  ch('q1', 'detail', 'Hur mår Anna på måndagen?', ['Hon är krasslig och snuvig.', 'Hon har hög feber.', 'Hon mår helt bra.', 'Hon har ont i magen.'],
     'Själv vaknar Anna en måndag och känner sig krasslig.', 'アンナは{少|すこ}し{体調|たいちょう}が{悪|わる}く、{鼻水|はなみず}が{出|で}ています。'),
  tf('q2', 'detail', 'Omar har muskelvärk och hög feber.', True,
     'Han fick plötsligt hög feber och muskelvärk i hela kroppen.', 'オマルは{高熱|こうねつ}と{全身|ぜんしん}の{筋肉痛|きんにくつう}があります。'),
  ch('q3', 'usage', 'Vad betyder det att förkylningen går över av sig själv?', ['Den försvinner utan medicin.', 'Den blir värre.', 'Man måste gå till läkaren.', 'Den kommer tillbaka varje vecka.'],
     '– Förkylningen kommer att gå över av sig själv på en vecka.', '「gå över av sig själv」は、{薬|くすり}がなくても{自然|しぜん}に{治|なお}るという{意味|いみ}です。'),
  ch('q4', 'detail', 'Vad får Anna efter förkylningen?', ['Bihåleinflammation', 'Influensa', 'Muskelvärk', 'Feber'],
     'Hon går till vårdcentralen, och läkaren säger att hon har fått en bihåleinflammation.', '{医師|いし}によると、{副鼻腔炎|ふくびくうえん}になりました。'),
  tf('q5', 'inference', 'Omar vill skydda sig mot influensa nästa år.', True,
     '– Nästa höst tar vi influensavaccin båda två, säger Omar.', '{来年|らいねん}の{秋|あき}はインフルエンザワクチンを{接種|せっしゅ}するつもりです。'),
 ])
conv = ('Ni pratar om förkylningar, influensa och om att vara sjuk.',
 ['Hur ofta blir du förkyld?', 'Vad gör du när du är krasslig?', 'Tar du influensavaccin? Varför eller varför inte?', 'Vad gör man i Japan för att inte bli förkyld?'])
v3(252, 'forkylning-och-influensa', 'Förkylning och influensa', '{風邪|かぜ}とインフルエンザ',
   'Lär dig beskriva hur du mår när du är förkyld eller har influensa, förstå råd från vården och berätta hur en sjukdom utvecklas.',
   '{風邪|かぜ}やインフルエンザのときの{体調|たいちょう}を{説明|せつめい}し、{医療機関|いりょうきかん}の{助言|じょげん}を{理解|りかい}し、{病気|びょうき}がどう{進|すす}むかを{話|はな}せるようになります。',
   'B1', reading, conv, tags=['hälsa', 'sjukdom', 'vård'])
