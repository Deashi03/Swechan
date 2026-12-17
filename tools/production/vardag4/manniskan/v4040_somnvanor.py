import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v4 import *
fix('s.sömnstörning.1', examples=[{'sv': 'Stress kan ge sömnstörningar.', 'ja': 'ストレスは{睡眠障害|すいみんしょうがい}の{原因|げんいん}になることがあります。'},
    {'sv': 'Läkaren trodde att det var en sömnstörning och skrev en remiss.', 'ja': '{医師|いし}は{睡眠障害|すいみんしょうがい}だと{考|かんが}え、{紹介状|しょうかいじょう}を{書|か}きました。'}])
fix('s.andnöd.1', explanation={'sv': 'Andnöd är när det är mycket svårt att andas, så att man blir rädd och kanske inte kan prata hela meningar. Det kan komma vid ett svårt astmaanfall, vid en svår allergisk reaktion eller vid sjukdomar i hjärtat och lungorna. Plötslig och svår andnöd är ett akut tecken, och då ska man ringa 112.',
    'ja': '「andnöd」は、{息|いき}をするのがとても{難|むずか}しく、{怖|こわ}くなったり、{文|ぶん}を{最後|さいご}まで{話|はな}せなくなったりする{状態|じょうたい}です。ひどい{喘息|ぜんそく}の{発作|ほっさ}・ひどいアレルギー{反応|はんのう}・{心臓|しんぞう}や{肺|はい}の{病気|びょうき}で{起|お}こることがあります。{急|きゅう}にひどい{呼吸困難|こきゅうこんなん}になったら{緊急|きんきゅう}のサインなので、112に{電話|でんわ}します。'},
    usageNote={'sv': 'Andnöd är känslan av att inte få luft, och den kan komma vid ett astmaanfall. Pipande andning är ljudet när luftvägarna är trånga, och en astmatiker är en person som har en kronisk sjukdom i luftvägarna.',
               'ja': 'andnöd は{息|いき}ができないと{感|かん}じる{状態|じょうたい}で、{喘息|ぜんそく}の{発作|ほっさ}（astmaanfall）のときに{起|お}こることがあります。pipande andning は{気道|きどう}が{狭|せま}いときの{音|おと}、astmatiker は{気道|きどう}の{慢性|まんせい}の{病気|びょうき}（{喘息|ぜんそく}）のある{人|ひと}です。'})
reading = ('Kenji kan inte somna', [
 'Kenji har haft insomningsproblem i flera månader. Han lägger sig klockan elva men ligger ofta vaken till två. På morgonen är han trött, och på jobbet dricker han mycket kaffe.',
 'Till slut går han till vårdcentralen. Sjuksköterskan Sofia frågar om hans sömnvanor. – Har du en fast läggtid? Vad gör du innan du lägger dig? Kenji berättar att han ofta tittar på mobilen i sängen.',
 '– Börja med en sömndagbok, säger Sofia. Skriv varje dag när du lägger dig, när du somnar och när du vaknar. Då ser vi hur din nattsömn ser ut. Sömnbehovet är olika för olika människor, men de flesta vuxna behöver sju till nio timmar.',
 'Hon ger honom också några råd om sömnhygien: inget kaffe efter lunch, ett mörkt och svalt sovrum och ingen mobil i sängen. – Försök ha en sömnrutin, säger hon. Lägg dig och gå upp på samma tider, även på helgerna.',
 'Sofia frågar också om han någon gång vaknar med andnöd. – Nej, säger Kenji. – Bra, säger hon, då tror jag inte att du har en sömnstörning. Kom tillbaka om en månad med dagboken.'],
 [ch('q1', 'detail', 'Vilket problem har Kenji?', ['Han har svårt att somna.', 'Han vaknar för tidigt.', 'Han sover för mycket.', 'Han får andnöd på natten.'],
     'Kenji har haft insomningsproblem i flera månader.', 'ケンジは{何|なん}か{月|げつ}も{寝|ね}つきが{悪|わる}いです。'),
  ch('q2', 'usage', 'Vad skriver man i en sömndagbok?', ['När man lägger sig, somnar och vaknar', 'Vad man har drömt', 'Vad man har ätit', 'Vilka mediciner man tar'],
     'Skriv varje dag när du lägger dig, när du somnar och när du vaknar.', '{毎日|まいにち}、{寝|ね}る{時刻|じこく}・{眠|ねむ}った{時刻|じこく}・{起|お}きた{時刻|じこく}を{書|か}きます。'),
  tf('q3', 'detail', 'Alla vuxna behöver exakt lika mycket sömn.', False,
     'Sömnbehovet är olika för olika människor, men de flesta vuxna behöver sju till nio timmar.', '{必要|ひつよう}な{睡眠時間|すいみんじかん}は{人|ひと}によって{違|ちが}います。'),
  tf('q4', 'inference', 'Kenji måste ändra vad han gör med mobilen på kvällen.', True,
     'Hon ger honom också några råd om sömnhygien: inget kaffe efter lunch, ett mörkt och svalt sovrum och ingen mobil i sängen.', 'ケンジはベッドで{携帯|けいたい}を{見|み}ていますが、ベッドでは{携帯|けいたい}を{使|つか}わないようにと{言|い}われました。'),
  ch('q5', 'inference', 'Varför frågar Sofia om andnöd?', ['För att se om det kan vara en sömnstörning', 'För att Kenji dricker kaffe', 'För att Kenji har ont i halsen', 'För att sovrummet är kallt'],
     '– Bra, säger hon, då tror jag inte att du har en sömnstörning.', '{夜中|よなか}に{息苦|いきぐる}しくて{目|め}が{覚|さ}めるなら、{睡眠障害|すいみんしょうがい}の{可能性|かのうせい}があるからです。')])
conv = ('Ni pratar om sömn och om vad som hjälper när man sover dåligt.',
 ['Hur många timmar sover du en vanlig natt?', 'Har du en fast läggtid? Hur ser din sömnrutin ut?',
  'Vad gör du om du inte kan somna?', 'Vilka råd om sömnhygien tycker du är svårast att följa?'])
v4(40, 'somnvanor-och-insomningsproblem', 'Sömnvanor', '{睡眠習慣|すいみんしゅうかん}',
   'Lär dig berätta hur du sover, beskriva problem med sömnen och förstå råd från vården om hur man sover bättre.',
   '{自分|じぶん}の{睡眠|すいみん}について{話|はな}し、{睡眠|すいみん}の{悩|なや}みを{説明|せつめい}し、よく{眠|ねむ}るための{医療者|いりょうしゃ}のアドバイスが{分|わ}かるようになります。',
   'B2', reading, conv, tags=['vardag', 'hälsa', 'sömn'],
   factSources=[('De flesta vuxna behöver sju till nio timmars sömn, men behovet är olika.', '1177: Sömnbehov', 'årligen')])
