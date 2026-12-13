import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from gk import *
fix('s.returnera.2',
    examples=[{'sv': 'Den här delen av koden returnerar det största av två tal.', 'ja': 'コードのこの{部分|ぶぶん}は、{二|ふた}つの{数|かず}のうち{大|おお}きいほうを{返|かえ}します。'},
              {'sv': 'Vad returnerade koden?', 'ja': 'そのコードは{何|なに}を{返|かえ}しましたか。'}],
    explanation={'sv': 'När en funktion är klar, returnerar den ofta ett värde, till exempel ett tal, en text eller sant eller falskt. Resten av koden kan sedan använda värdet. Det är skillnad mellan att returnera ett värde och att bara visa det på skärmen: det som returneras kan koden arbeta vidare med.',
                 'ja': '{関数|かんすう}は{終|お}わると、たいてい{値|あたい}を{返|かえ}します。たとえば{数|かず}、テキスト、または{真|しん}か{偽|ぎ}です。コードの{残|のこ}りの{部分|ぶぶん}は、その{値|あたい}を{使|つか}うことができます。{値|あたい}を{返|かえ}すことと、{画面|がめん}に{表示|ひょうじ}するだけのことは{違|ちが}います。{返|かえ}された{値|あたい}は、コードがその{後|あと}も{使|つか}い{続|つづ}けられるのです。'})
fix('s.utdata.1', defSv='Det som datorn eller en funktion ger tillbaka eller visar när den har arbetat klart.',
    defJa='コンピューターや{関数|かんすう}が{処理|しょり}を{終|お}えたときに{返|かえ}したり{表示|ひょうじ}したりするもの。',
    examples=[{'sv': 'Appen visar utdata på skärmen.', 'ja': 'アプリは{出力|しゅつりょく}データを{画面|がめん}に{表示|ひょうじ}します。'},
              {'sv': 'Kenji kontrollerar att utdatan stämmer.', 'ja': 'ケンジは{出力|しゅつりょく}データが{正|ただ}しいかどうか{確認|かくにん}します。'}],
    explanation={'sv': 'Utdata är det som kommer ut ur koden, till exempel en lista, ett tal eller en bild. Indata är tvärtom: det som man ger koden att arbeta med. Man kan tänka på koden som en maskin där indata går in på ena sidan och utdata kommer ut på den andra.',
                 'ja': '「utdata（{出力|しゅつりょく}データ）」は、コードから{出|で}てくるものです。たとえばリスト、{数|かず}、{画像|がぞう}などです。「indata（{入力|にゅうりょく}データ）」はその{反対|はんたい}で、コードに{処理|しょり}させるために{与|あた}えるものです。コードを、{片側|かたがわ}から{入力|にゅうりょく}データが{入|はい}り、{反対側|はんたいがわ}から{出力|しゅつりょく}データが{出|で}てくる{機械|きかい}だと{考|かんが}えることができます。'})
fix('s.återanvända.1', examples=[{'sv': 'Jag återanvänder gamla påsar.', 'ja': '{私|わたし}は{古|ふる}い{袋|ふくろ}を{再利用|さいりよう}しています。'}],
    usageNote={'sv': 'Återanvända betyder att man använder samma sak igen. Man gör alltså inget nytt material av den gamla saken.',
               'ja': '「återanvända」は、{同|おな}じものをもう{一度|いちど}{使|つか}うことです。{古|ふる}いものから{新|あたら}しい{材料|ざいりょう}を{作|つく}るわけではありません。'})
fix('s.lista.2', defSv='Flera värden i en viss ordning som datorn sparar under ett och samma namn.',
    defJa='コンピューターが{一|ひと}つの{名前|なまえ}でまとめて{保存|ほぞん}する、{順番|じゅんばん}の{決|き}まった{複数|ふくすう}の{値|あたい}。')
fix('s.tom.1', examples=[{'sv': 'Kylskåpet är nästan tomt.', 'ja': '{冷蔵庫|れいぞうこ}はほとんど{空|から}です。'},
                         {'sv': 'Listan är tom från början.', 'ja': 'リストは{最初|さいしょ}は{空|から}です。'}])
fix('s.lägga-till.1', defSv='Om en båt: stanna vid land i en hamn.', defJa='{船|ふね}について：{港|みなと}で{岸|きし}に{着|つ}く。',
    examples=[{'sv': 'Båten lägger till i hamnen.', 'ja': '{船|ふね}が{港|みなと}に{着|つ}きます。'}])
fix('s.position.1', explanation={
    'sv': 'Ordet används mycket om båtar, flygplan och mobiler, som kan skicka sin position. En position kan man till exempel visa med två tal på en karta.',
    'ja': '{船|ふね}や{飛行機|ひこうき}、{携帯電話|けいたいでんわ}についてよく{使|つか}います。これらは{自分|じぶん}の{位置|いち}を{送|おく}ることができます。{位置|いち}は、たとえば{地図|ちず}の{上|うえ}の{二|ふた}つの{数|かず}で{表|あらわ}します。'})

reading = ('Listor i koden', [
 'Ofta behöver koden spara många värden av samma sort, till exempel namnen på alla elever i en klass. Då använder man en lista. En lista är flera värden i en viss ordning, sparade under ett och samma namn. Varje värde i listan kallas ett element.',
 'Varje element har en position i listan. Positionen visas med ett nummer som kallas index. I de flesta programmeringsspråk börjar man räkna på noll. Det första elementet har alltså index 0, det andra har index 1 och så vidare.',
 'En lista kan vara tom från början. Sedan kan koden lägga till ett element i taget, till exempel varje gång en ny elev börjar.',
 'Många programmeringsspråk har inbyggda funktioner för listor. Det finns till exempel en som räknar hur många element listan har, och en som sorterar elementen. De funktionerna har någon annan redan skrivit, så man kan återanvända dem i stället för att skriva allt själv.',
 'När en funktion är klar returnerar den ofta ett värde. En funktion som letar efter det största talet i en lista returnerar just det talet. Det som kommer ut ur koden kallas utdata. Det kan visas på skärmen eller användas av en annan del av koden.'],
 [ch('q1', 'detail', 'Vilket index har det första elementet i de flesta programmeringsspråk?', ['0', '1', '2', '10'],
     'Det första elementet har alltså index 0, det andra har index 1 och så vidare.', 'ほとんどのプログラミング{言語|げんご}では、{最初|さいしょ}の{要素|ようそ}のインデックスは0です。'),
  tf('q2', 'detail', 'En lista måste ha minst ett element från början.', False,
     'En lista kan vara tom från början.', 'リストは{最初|さいしょ}は{空|から}でもかまいません。'),
  ch('q3', 'usage', 'Vilket ord passar? ”Funktionen finns redan i språket. Den är …”', ['inbyggd', 'tom', 'lång', 'falsk'],
     'Många programmeringsspråk har inbyggda funktioner för listor.', '{言語|げんご}に{最初|さいしょ}から{入|はい}っている{関数|かんすう}は「inbyggd（{組|く}み{込|こ}みの）」です。'),
  tf('q4', 'inference', 'I en lista med fem element har det sista elementet index 4.', True,
     'Det första elementet har alltså index 0, det andra har index 1 och så vidare.', '0から{数|かぞ}えるので、5{番目|ばんめ}の{要素|ようそ}のインデックスは4です。'),
  ch('q5', 'inference', 'Varför är det bra att använda inbyggda funktioner?', ['Man behöver inte skriva allt själv', 'De gör listan tom', 'De har inget index', 'De returnerar aldrig något'],
     'De funktionerna har någon annan redan skrivit, så man kan återanvända dem i stället för att skriva allt själv.', 'すでにだれかが{書|か}いた{関数|かんすう}なので、{全部|ぜんぶ}{自分|じぶん}で{書|か}かずに{再利用|さいりよう}できます。')])
conv = ('Ni pratar om listor i vardagen och i koden.',
 ['Vilka listor använder du i vardagen, på papper eller i mobilen?', 'Varför tror du att många programmeringsspråk börjar räkna på noll?',
  'Vad återanvänder du hemma i stället för att slänga?', 'Om du skulle skriva en app med en lista, vad skulle listan innehålla?'])
gk(91, 'listor-och-index', 'Listor och index', 'リストとインデックス',
   'Lär dig förklara hur koden sparar många värden i en lista, hur man hittar ett värde med dess nummer och vad en funktion ger tillbaka när den är klar.',
   'コードがリストにたくさんの{値|あたい}をどう{保存|ほぞん}するか、{番号|ばんごう}を{使|つか}って{値|あたい}をどう{見|み}つけるか、そして{関数|かんすう}が{終|お}わったときに{何|なに}を{返|かえ}すかを{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['programmering', 'teknik', 'datorer'])
