import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from vd import *
fix('s.midnattssol.1',
    examples=[{'sv': 'I Kiruna kan man se midnattssolen.', 'ja': 'キルナでは{白夜|びゃくや}の{太陽|たいよう}が{見|み}られます。'},
              {'sv': 'Midnattssolen syns bara på sommaren.', 'ja': '{白夜|びゃくや}の{太陽|たいよう}は{夏|なつ}にしか{見|み}えません。'}],
    explanation={'sv': 'Midnattssol är när solen inte går ner alls på natten, utan syns hela natten och hela dagen. Det händer på sommaren långt i norr, till exempel i Kiruna. Många reser dit för att se den.',
                 'ja': '「midnattssol」は、{夜|よる}も{太陽|たいよう}が{沈|しず}まず、{一晩中|ひとばんじゅう}も{一日中|いちにちじゅう}も{見|み}える{現象|げんしょう}です。キルナなど{北|きた}の{遠|とお}いところで{夏|なつ}に{起|お}こります。それを{見|み}に{行|い}く{人|ひと}も{多|おお}いです。'})
reading = ('En lång dag i Kiruna', [
 'Johan och hans dotter Elsa ska resa till Kiruna i juni. De vill se midnattssolen. Tåget från Stockholm går fem i sex på kvällen, så de måste vara där i tid.',
 '– Vad är klockan? frågar Elsa på morgonen innan de åker. – Klockan är kvart över tio, säger Johan. Vi har gott om tid.',
 'Men på eftermiddagen blir det bråttom. Johan tittar på klockan. – Nu är den kvart i fem! Vi måste gå. De kommer fram till tåget fem över halv sex och hinner precis.',
 'Nästa dag kommer de fram till Kiruna. Där är det ljust hela tiden. Elsa vill äta lunch, men hon vet inte vilken tidpunkt det är. – Är det morgon eller kväll? skrattar hon. – Det är halv tre, säger Johan.',
 'På kvällen går de ut. Vid midnatt står solen fortfarande på himlen. – Här betyder klockslag inte så mycket på sommaren, säger Johan. Elsa somnar först klockan två.'],
 [ch('q1', 'detail', 'När går tåget från Stockholm?', ['Fem i sex', 'Fem över sex', 'Kvart i fem', 'Halv sex'],
     'Tåget från Stockholm går fem i sex på kvällen, så de måste vara där i tid.', '{列車|れっしゃ}は{夕方|ゆうがた}の5{時|じ}55{分|ふん}に{出|で}ます。'),
  tf('q2', 'detail', 'På morgonen har Johan och Elsa bråttom.', False,
     '– Klockan är kvart över tio, säger Johan. Vi har gott om tid.', '{朝|あさ}はまだ10{時|じ}15{分|ふん}で、{時間|じかん}は{十分|じゅうぶん}にあります。'),
  ch('q3', 'usage', 'Johan säger ”halv tre”. Vilken tid är det?', ['14.30', '15.30', '13.30', '14.15'],
     '– Det är halv tre, säger Johan.', '「halv tre」は2{時半|じはん}、つまり14{時|じ}30{分|ぷん}です。「halv」のあとに{次|つぎ}の{時|じ}を{言|い}います。'),
  ch('q4', 'inference', 'Varför vet Elsa inte om det är morgon eller kväll?', ['Det är ljust hela tiden.', 'Hon har ingen klocka.', 'Hon har sovit länge.', 'Det är mörkt ute.'],
     'Där är det ljust hela tiden.', 'キルナは{一日中|いちにちじゅう}{明|あか}るいので、{朝|あさ}か{夜|よる}かわからなくなります。'),
  tf('q5', 'detail', 'Vid midnatt kan de se solen.', True,
     'Vid midnatt står solen fortfarande på himlen.', '{夜|よる}の12{時|じ}でも、{太陽|たいよう}はまだ{空|そら}にあります。')])
conv = ('Ni pratar om tider och klockslag: när du gör saker under en vanlig dag, och om ljusa och mörka tider på året.',
 ['När går du upp och när lägger du dig en vanlig dag?', 'Säger man tider på samma sätt i Japan, till exempel ”halv tre”?',
  'Skulle du vilja se midnattssolen? Varför?', 'Vilken tidpunkt på dagen tycker du bäst om?'])
vd(26, 'vad-ar-klockan', 'Vad är klockan?', '{今|いま}、{何時|なんじ}？',
   'Lär dig fråga och säga vad klockan är på svenskt sätt, med kvart, halv och fem i och över.',
   'スウェーデン{語|ご}の{言|い}い{方|かた}で、「15{分|ふん}」「{半|はん}」「5{分前|ふんまえ}・5{分過|ふんす}ぎ」などを{使|つか}って{時刻|じこく}を{聞|き}いたり{言|い}ったりできるようになります。',
   'A2', reading, conv, tags=['tid', 'vardag'])
