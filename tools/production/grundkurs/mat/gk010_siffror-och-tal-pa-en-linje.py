import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from gk import *
# s.oändlig.1 (från m.algoritmer-och-floden): exemplet och förklaringen utan flöde, inlägg, rymden, överdriver.
fix('s.oändlig.1',
    examples=[{'sv': 'De naturliga talen är oändligt många. Det finns alltid ett tal som är större.',
               'ja': '{自然数|しぜんすう}は{無限|むげん}にあります。いつでもそれより{大|おお}きい{数|かず}があります。'}],
    explanation={'sv': 'Oändlig används om något som aldrig tar slut, till exempel tiden eller de naturliga talen. I vardagen säger man ofta oändlig om något som bara är mycket långt: en oändlig kö är en mycket lång kö.',
                 'ja': '「oändlig」は、{時間|じかん}や{自然数|しぜんすう}のように、{終|お}わりがないものに{使|つか}います。{日常|にちじょう}では、ただとても{長|なが}いものにもよく{使|つか}います。「en oändlig kö」は、とても{長|なが}い{列|れつ}のことです。'})
# s.negativt-tal.1: exemplet utan termometern.
fix('s.negativt-tal.1',
    examples=[{'sv': 'På vintern är temperaturen ofta ett negativt tal, till exempel −10 grader.',
               'ja': '{冬|ふゆ}には、{気温|きおん}がよく−10{度|ど}のような{負|ふ}の{数|かず}になります。'}])
reading = ('Siffror och tal på en linje', [
 'Vi skriver tal i ett positionssystem. Det betyder att en siffras värde beror på var den står. I talet 52 betyder 5 fem tiotal, men i talet 25 betyder 5 bara fem ental. Ett tal med en siffra, som 7, är ensiffrigt. Ett tal med två siffror, som 23, är tvåsiffrigt.',
 'I Rom för länge sedan skrev man tal på ett annat sätt. En romersk siffra har alltid samma värde, var den än står: I är ett, V är fem och X är tio. Talet 12 skriver man XII, alltså tio och ett och ett. Det fanns ingen siffra för noll. I dag ser man romerska siffror till exempel på gamla klockor.',
 'En talföljd är tal som kommer i en bestämd ordning. I talföljden 2, 4, 6, 8 blir varje tal två större. Talföljden kan fortsätta hur länge som helst. De naturliga talen är en oändlig talföljd: det finns alltid ett tal som är större.',
 'Man kan visa talen på en tallinje. Till höger om nollan ligger de positiva talen: 1, 2, 3 och så vidare. Till vänster om nollan ligger de negativa talen: −1, −2, −3. Ett negativt tal är alltså mindre än noll. Noll är varken ett positivt eller ett negativt tal.',
 'När man räknar baklänges, går man åt vänster på tallinjen: 3, 2, 1, 0. Men man behöver inte stanna vid noll. Nästa tal är −1. Om det är 2 grader ute och blir 5 grader kallare, blir det −3 grader. Det ser man om man räknar baklänges fem steg från 2.'],
 [ch('q1', 'detail', 'Vad betyder 5 i talet 25?', ['Fem ental', 'Fem tiotal', 'Fem hundratal', 'Femtio'],
     'I talet 52 betyder 5 fem tiotal, men i talet 25 betyder 5 bara fem ental.', '25の5は{一|いち}の{位|くらい}なので、{一|いち}が5つという{意味|いみ}です。'),
  tf('q2', 'detail', 'Det fanns en romersk siffra för noll.', False,
     'Det fanns ingen siffra för noll.', 'ローマ{数字|すうじ}には0を{表|あらわ}す{数字|すうじ}がありませんでした。'),
  ch('q3', 'usage', 'Vilket ord passar? ”Talet 23 är …”', ['tvåsiffrigt', 'ensiffrigt', 'negativt', 'oändligt'],
     'Ett tal med två siffror, som 23, är tvåsiffrigt.', '23は{数字|すうじ}が2つあるので、2{桁|けた}の{数|かず}です。'),
  ch('q4', 'inference', 'Vilket tal kommer efter 0 när man räknar baklänges?', ['−1', '1', '10', '0'],
     'Men man behöver inte stanna vid noll. Nästa tal är −1.', '0で{止|と}まる{必要|ひつよう}はなく、{次|つぎ}は−1です。'),
  tf('q5', 'inference', 'Talföljden 2, 4, 6, 8 måste ta slut efter 8.', False,
     'Talföljden kan fortsätta hur länge som helst.', 'この{数列|すうれつ}はいつまでも{続|つづ}けることができます。')])
conv = ('Ni pratar om hur man skriver och använder tal i olika länder och i vardagen.',
 ['Var har du sett romerska siffror?', 'När räknar man baklänges, till exempel vid en start eller på nyårsafton?',
  'När har du sett negativa tal, till exempel på vintern eller i en bank?', 'Kan du hitta på en talföljd och låta de andra gissa nästa tal?'])
gk(10, 'siffror-och-tal-pa-en-linje', 'Siffror och tal på en linje', '{数字|すうじ}と{数直線|すうちょくせん}の{上|うえ}の{数|かず}',
   'Lär dig förklara hur en siffras plats ger dess värde, hur tal kan följa en regel och var positiva och negativa tal ligger på en tallinje.',
   '{数字|すうじ}の{位置|いち}によって{値|あたい}が{決|き}まる{仕組|しく}み、{決|き}まりに{従|したが}って{並|なら}ぶ{数|かず}、そして{正|せい}の{数|かず}と{負|ふ}の{数|かず}が{数直線|すうちょくせん}のどこにあるかを{説明|せつめい}できるようになります。',
   'B1', reading, conv, tags=['matematik', 'tal'])
