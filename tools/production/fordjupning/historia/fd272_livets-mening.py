import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
reading = ('Vad gör ett liv meningsfullt?', [
 'Alla människor är dödliga, och vi vet om det. Därför har människor i alla tider frågat vad livet är till för. Döden gör frågan viktig: om livet tar slut, vad ska vi då göra med den tid vi har?',
 'Redan Aristoteles skrev om det goda livet. Han menade att lycka inte bara är att må bra för stunden. Ett gott liv är ett liv där man använder sina förmågor väl, har goda vänner och är en god människa. Lyckan är alltså något man gör, inte bara något man känner.',
 'På 1900-talet skrev många filosofer om meningslöshet. Om det inte finns någon Gud som har en plan för oss, då har livet ingen mening från början, menade de. Men det betyder inte att livet måste vara tomt. Vi kan själva ge mening åt våra liv, genom de val vi gör och de människor vi lever med.',
 'Vad som ger mening skiljer sig mellan människor. En del har ett tydligt livsmål, till exempel att bli läkare eller att skriva en bok. Andra hittar en livsuppgift som de arbetar med under hela livet med stor hängivenhet, till exempel att ta hand om andra eller kämpa för något de tror på. På japanska finns ordet ikigai, som ungefär betyder att man har något att leva för.',
 'Forskaren Aaron Antonovsky ville förstå varför vissa människor klarar svåra saker bättre än andra. Han kallade det en känsla av sammanhang. Den som har en stark sådan känsla tycker att livet går att förstå, att man kan klara det och att det är meningsfullt. Begreppet används i dag mycket i svensk vård och skola.',
 ], [
  ch('q1', 'detail', 'Vad är ett gott liv enligt Aristoteles?', ['Ett liv där man använder sina förmågor väl och har goda vänner', 'Ett liv utan arbete', 'Ett liv med mycket pengar', 'Ett liv där man aldrig blir ledsen'],
     'Ett gott liv är ett liv där man använder sina förmågor väl, har goda vänner och är en god människa.', 'よい{人生|じんせい}とは、{自分|じぶん}の{能力|のうりょく}をよく{使|つか}い、よい{友|とも}だちがいて、よい{人間|にんげん}であるような{人生|じんせい}です。'),
  tf('q2', 'inference', 'Filosoferna som skrev om meningslöshet menade att livet måste vara tomt.', False,
     'Men det betyder inte att livet måste vara tomt.', 'しかし、だからといって{人生|じんせい}が{空|むな}しいものでなければならないわけではありません。'),
  ch('q3', 'usage', 'Vad är skillnaden mellan ett livsmål och en livsuppgift i texten?', ['Ett livsmål vill man nå, en livsuppgift arbetar man med hela livet', 'Det finns ingen skillnad', 'En livsuppgift är kortare', 'Ett livsmål handlar bara om arbete'],
     'Andra hittar en livsuppgift som de arbetar med under hela livet med stor hängivenhet, till exempel att ta hand om andra eller kämpa för något de tror på.', '{人生|じんせい}の{目標|もくひょう}は{達成|たっせい}したいもので、ライフワークは{一生|いっしょう}{打|う}ち{込|こ}んで{続|つづ}けていくものです。'),
  ch('q4', 'detail', 'Vad betyder det japanska ordet ikigai enligt texten?', ['Att man har något att leva för', 'Att man är dödlig', 'Att livet är meningslöst', 'Att man har ett yrke'],
     'På japanska finns ordet ikigai, som ungefär betyder att man har något att leva för.', '{日本語|にほんご}の「{生|い}きがい」は、{生|い}きるための{何|なに}かがあることを{意味|いみ}します。'),
  tf('q5', 'detail', 'Antonovskys begrepp används i dag i svensk vård och skola.', True,
     'Begreppet används i dag mycket i svensk vård och skola.', 'その{概念|がいねん}は、{今|いま}スウェーデンの{医療|いりょう}や{学校|がっこう}でよく{使|つか}われています。'),
 ])
conv = ('Ni pratar om vad som gör livet meningsfullt.',
 ['Vad ger mening åt din vardag?', 'Har du ett livsmål? Vill du berätta om det?', 'Hur skulle du förklara ordet ikigai för en svensk?', 'Tycker du att det är lättare eller svårare att hitta mening i livet i dag än förr? Varför?'])
fd(272, 'livets-mening', 'Livets mening', '{人生|じんせい}の{意味|いみ}',
   'Lär dig tala om hur filosofer och forskare har tänkt om vad som gör ett liv gott och meningsfullt. Du kan också berätta på svenska vad som ger mening åt ditt eget liv.',
   '{哲学者|てつがくしゃ}や{研究者|けんきゅうしゃ}が、{何|なに}が{人生|じんせい}をよく{意味|いみ}のあるものにするとどう{考|かんが}えてきたかを{話|はな}せるようになります。また、{自分|じぶん}の{人生|じんせい}に{意味|いみ}を{与|あた}えているものを、スウェーデン{語|ご}で{話|はな}せるようになります。',
   'B2', reading, conv, tags=['historia', 'filosofi', 'livsfrågor'])
