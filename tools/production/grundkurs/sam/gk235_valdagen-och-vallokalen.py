import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from gk import *
fix('s.legitimation.1', explanation={
    'sv': 'En legitimation är ett kort med bild som visar vem man är, till exempel ett körkort eller ett pass. Man kan behöva visa legitimation när man hämtar något på posten eller köper vissa varor.',
    'ja': '「legitimation」は、{運転免許証|うんてんめんきょしょう}やパスポートなど、{写真|しゃしん}つきで{自分|じぶん}が{誰|だれ}かを{示|しめ}すカードです。{郵便局|ゆうびんきょく}で{荷物|にもつ}を{受|う}け{取|と}るときや、{一部|いちぶ}の{商品|しょうひん}を{買|か}うときに{見|み}せる{必要|ひつよう}があります。'},
    usageNote={'sv': 'Ett körkort och ett pass är legitimation, och det finns också kort som bara visar vem man är. Man behöver legitimation när man ska hämta något personligen.',
               'ja': '{運転免許証|うんてんめんきょしょう}やパスポートは{身分|みぶん}{証明書|しょうめいしょ}です。{身分|みぶん}を{示|しめ}すためだけのカード（IDカード）もあります。{本人|ほんにん}が{何|なに}かを{受|う}け{取|と}るときに{必要|ひつよう}です。'})
fix('s.valkuvert.1', examples=[
    {'sv': 'Lägg valsedeln i valkuvertet.', 'ja': '{投票用紙|とうひょうようし}を{投票用|とうひょうよう}の{封筒|ふうとう}に{入|い}れてください。'}])

fix('s.dörrknackning.1', examples=[
 {'sv': 'Kandidaten är ute på dörrknackning i vårt område.', 'ja': 'その{候補者|こうほしゃ}は{私|わたし}たちの{地域|ちいき}で{戸別訪問|こべつほうもん}をしています。'},
 {'sv': 'Partiet lägger mycket tid på dörrknackning i år.', 'ja': 'その{政党|せいとう}は{今年|ことし}、{戸別訪問|こべつほうもん}に{多|おお}くの{時間|じかん}をかけています。'}])
reading = ('Valdagen', [
 'Det är september, och om en vecka är det val. Under de senaste veckorna har Anna och hennes vän Kenji från Japan sett politiker överallt. På torget står partiernas valstugor, där man kan få kaffe och ställa frågor. En kväll knackade en kandidat på deras dörr. – I Japan får man inte gå på dörrknackning före ett val, säger Kenji.',
 'På fredagen tittar de på den stora valdebatten på tv. Partiledarna diskuterar skolan, vården och skatterna.',
 'Sedan kommer valdagen, som är en söndag. Några veckor före valet fick Anna sitt röstkort med posten. På kortet står det vilken vallokal hon ska gå till: skolan på hennes gata. Kenji följer med.',
 'I vallokalen finns valsedlar med partiernas namn. – I Japan skriver man själv på papperet när man röstar, säger Kenji. Anna tar några valsedlar och går bakom en valskärm, så att ingen ser vilket parti hon väljer. Där lägger hon valsedeln i ett valkuvert.',
 'Till sist visar Anna sin legitimation vid ett bord, och sedan lämnar hon sin röst. – Det tog bara fem minuter, säger Kenji.'],
 [ch('q1', 'detail', 'Vad står det på Annas röstkort?', ['Vilken vallokal hon ska gå till', 'Vilket parti hon ska rösta på', 'När valdebatten börjar', 'Var valstugorna står'],
     'På kortet står det vilken vallokal hon ska gå till: skolan på hennes gata.', 'カードには、どの{投票所|とうひょうじょ}に{行|い}けばいいか（{近所|きんじょ}の{学校|がっこう}）が{書|か}いてあります。'),
  ch('q2', 'inference', 'Varför går Anna bakom en valskärm?', ['För att ingen ska se vilket parti hon väljer', 'För att hon ska visa sin legitimation', 'För att hon väntar på Kenji', 'För att det är kallt i vallokalen'],
     'Anna tar några valsedlar och går bakom en valskärm, så att ingen ser vilket parti hon väljer.', 'どの{党|とう}を{選|えら}ぶか{誰|だれ}にも{見|み}られないように、{仕切|しき}りの{後|うし}ろに{行|い}きます。'),
  ch('q3', 'usage', 'Vad kan man göra i en valstuga?', ['Få kaffe och ställa frågor', 'Lämna sin röst', 'Hämta sitt röstkort', 'Titta på valdebatten'],
     'På torget står partiernas valstugor, där man kan få kaffe och ställa frågor.', '{広場|ひろば}の{選挙小屋|せんきょごや}では、コーヒーをもらったり{質問|しつもん}したりできます。'),
  tf('q4', 'detail', 'I Japan skriver man själv på papperet när man röstar.', True,
     '– I Japan skriver man själv på papperet när man röstar, säger Kenji.', '{日本|にほん}では、{投票|とうひょう}するとき{自分|じぶん}で{用紙|ようし}に{書|か}きます。'),
  tf('q5', 'detail', 'Valdagen i Sverige är en lördag.', False,
     'Sedan kommer valdagen, som är en söndag.', 'スウェーデンの{投票日|とうひょうび}は{日曜日|にちようび}です。')])
conv = ('Ni jämför hur man röstar i Sverige och i Japan.',
 ['Hur får man veta var man ska rösta i Japan?', 'Vad tycker du om att man tar färdiga valsedlar i Sverige?',
  'Har du sett en valstuga eller varit med om dörrknackning?', 'Vad är bra med att valdagen är en söndag?'])
gk(235, 'valdagen-och-vallokalen', 'Valdagen och vallokalen', '{投票日|とうひょうび}と{投票所|とうひょうじょ}',
   'Lär dig beskriva hur partierna möter väljarna före ett svenskt val, och hur man röstar i vallokalen på valdagen.',
   'スウェーデンの{選挙|せんきょ}の{前|まえ}に{政党|せいとう}がどのように{有権者|ゆうけんしゃ}と{接|せっ}するのか、そして{投票日|とうひょうび}に{投票所|とうひょうじょ}でどのように{投票|とうひょう}するのかを{説明|せつめい}できるようになります。',
   'B1', reading, conv, tags=['politik', 'val'],
   factSources=[('Allmänna val i Sverige hålls på en söndag i september.', 'Vallagen (2005:837) 1 kap. 3 § (riksdagen.se)', 'årligen'),
                ('Väljaren får ett röstkort som visar var vallokalen finns, och tar valsedlar och lägger dem i ett valkuvert bakom en valskärm.', 'Valmyndigheten: Så röstar du (val.se)', 'årligen'),
                ('I Japan skriver väljaren själv kandidatens eller partiets namn på valsedeln, och dörrknackning är förbjuden i valrörelsen.', 'Japans vallag (公職選挙法) 46 och 138 §§', 'årligen')])
