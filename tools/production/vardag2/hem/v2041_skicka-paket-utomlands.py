import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v2 import *

fix('s.spårbar.1', synonyms=[{'senseId': 's.rekommenderat-brev.1', 'relation': 'near'}], explanation={'sv': 'Spårbar betyder att man kan följa var något är hela tiden, till exempel ett paket med ett nummer som man kan söka på i en app. Spårbara paket kostar lite mer men är tryggare.',
 'ja': '「spårbar」は、アプリで{番号|ばんごう}を{検索|けんさく}できる{荷物|にもつ}のように、どこにあるかをずっと{追|お}えるという{意味|いみ}です。{追跡|ついせき}できる{荷物|にもつ}は{少|すこ}し{高|たか}いですが、{安心|あんしん}です。'},
 usageNote={'sv': 'Man säger ett spårbart paket eller ett spårbart brev. Ett vanligt brev är inte spårbart: man vet inte var det är förrän det kommer fram.',
 'ja': '「spårbart paket（{追跡|ついせき}できる{荷物|にもつ}）」「spårbart brev（{追跡|ついせき}できる{手紙|てがみ}）」のように{言|い}います。ふつうの{手紙|てがみ}は{追跡|ついせき}できません。{届|とど}くまでどこにあるかわかりません。'})

reading = ('Ett paket till Osaka', [
 'Yuki bor i Uppsala, men hennes mamma bor i Osaka. Mamma fyller år snart, och Yuki vill skicka en present: en tröja och lite svenskt godis.',
 'På posten frågar hon vad det kostar. – Inrikes paket är billigare, men det här är ett utrikes paket, säger mannen i kassan. Japan ligger utanför EU, så du måste fylla i en tulldeklaration.',
 'Yuki skriver vad som finns i paketet och vad det har för värde. – Måste man deklarera godis också? frågar hon. – Ja, allt ska stå med, svarar han. Vissa saker är förbjudna att skicka med flyg, till exempel vissa batterier, men godis går bra.',
 'Hon väljer ett spårbart paket. Då kan hon följa det i en app hela vägen till Osaka.',
 'En vecka senare ringer mamma. Paketet har kommit, men det stod en stund i tullen i Japan. – Jag fick betala lite, säger mamma. Det var både tullavgift och en liten hanteringsavgift.',
 'Yuki blir lite ledsen. Nästa gång ska hon fråga om reglerna i Japan innan hon skickar något.',
 ], [
  ch('q1', 'detail', 'Varför måste Yuki fylla i en tulldeklaration?', ['Japan ligger utanför EU.', 'Paketet är mycket tungt.', 'Hon skickar ett inrikes paket.', 'Hon skickar pengar.'],
     'Japan ligger utanför EU, så du måste fylla i en tulldeklaration.', '{日本|にほん}はEUの{外|そと}にあるので、{税関|ぜいかん}{告知書|こくちしょ}に{記入|きにゅう}しなければなりません。'),
  tf('q2', 'detail', 'Det är förbjudet att skicka godis med flyg.', False,
     'Vissa saker är förbjudna att skicka med flyg, till exempel vissa batterier, men godis går bra.', '{一部|いちぶ}の{電池|でんち}などは{禁止|きんし}されていますが、お{菓子|かし}は{送|おく}ってもかまいません。'),
  ch('q3', 'usage', 'Vad kan Yuki göra eftersom paketet är spårbart?', ['Följa paketet i en app', 'Skicka det billigare', 'Slippa tullen', 'Skicka det inrikes'],
     'Då kan hon följa det i en app hela vägen till Osaka.', '{追跡|ついせき}できる{荷物|にもつ}なので、{大阪|おおさか}に{着|つ}くまでアプリで{追|お}うことができます。'),
  ch('q4', 'detail', 'Vad fick mamma betala?', ['Tullavgift och hanteringsavgift', 'Bara tullavgift', 'Ingenting', 'Pengar för en ny tröja'],
     'Det var både tullavgift och en liten hanteringsavgift.', '{関税|かんぜい}と{少|すこ}しの{手数料|てすうりょう}の{両方|りょうほう}を{払|はら}いました。'),
  tf('q5', 'inference', 'Yuki tänker läsa på om Japans regler nästa gång.', True,
     'Nästa gång ska hon fråga om reglerna i Japan innan hon skickar något.', '{次|つぎ}は{送|おく}る{前|まえ}に{日本|にほん}のきまりについて{聞|き}くつもりです。'),
 ])
conv = ('Ni pratar om att skicka och få paket från andra länder.',
 ['Har du skickat ett paket till ett annat land? Vad skickade du?', 'Har du fått betala något extra för ett paket?', 'Vad tycker du är bäst att skicka till någon i Japan från Sverige?', 'Väljer du alltid spårbara paket? Varför eller varför inte?'])
v2(41, 'skicka-paket-utomlands', 'Skicka paket utomlands', '{海外|かいがい}に{送|おく}る',
   'Lär dig skicka ett paket till ett annat land: fylla i papper för tullen, välja hur det ska skickas och förstå vilka avgifter som kan komma.',
   '{海外|かいがい}に{荷物|にもつ}を{送|おく}る{方法|ほうほう}を{学|まな}びます。{税関|ぜいかん}の{書類|しょるい}に{記入|きにゅう}し、{送|おく}り{方|かた}を{選|えら}び、どんな{料金|りょうきん}がかかるかを{理解|りかい}できるようになります。',
   'B2', reading, conv, tags=['vardag', 'post', 'utlandet'])
