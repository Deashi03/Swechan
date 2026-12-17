import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
reading = ('Civilrätt i vardagen', [
 'Civilrätt är de delar av lagen som handlar om förhållandet mellan människor, inte om brott och straff. Två viktiga områden är skadestånd och familjerätt.',
 'Den som har drabbats av en skada kallas i lagen den skadelidande. Man skiljer mellan personskador, alltså skador på en människas kropp eller hälsa, och sakskador, alltså skador på saker. Vid en personskada kan man få ersättning för vård, förlorad lön och smärta. Vid en sakskada får man pengar för att laga saken eller köpa en ny. Den som har drabbats av ett brott, till exempel blivit slagen, kan dessutom få kränkningsersättning. Den ska ersätta rädsla och skam, alltså skador som inte syns.',
 'Huvudregeln är att man bara behöver betala om man inte har varit försiktig. Men för vissa saker gäller strikt ansvar. Den som har en hund måste till exempel betala om hunden biter någon, även om ägaren har varit försiktig. Å andra sidan kan skadeståndet bli lägre om den skadelidande själv har tagit risker. Det kallas medvållande. En cyklist som kör utan lampa i mörkret kan alltså få mindre pengar.',
 'Många skadestånd betalas inte av personen själv, utan av en försäkring. En ansvarsförsäkring betalar om man blir skyldig att betala skadestånd till någon annan. I Sverige ingår den oftast i hemförsäkringen.',
 'Familjerätt är lagarna om äktenskap, barn och arv. Den viktigaste lagen för gifta par är äktenskapsbalken från 1987. Den gäller på samma sätt för par av olika kön och av samma kön. I Sverige kan man skilja sig utan att säga varför. Men om bara den ena vill skilja sig, eller om det finns barn under 16 år hemma, måste paret först ha sex månaders betänketid. Föräldrar som ska separera kan också få hjälp att komma överens om barnen av familjerätten i kommunen.'],
 [ch('q1', 'detail', 'Vad ska kränkningsersättning ersätta?', ['Rädsla och skam efter ett brott', 'En trasig bil', 'Förlorad lön', 'Kostnader för läkare'],
     'Den ska ersätta rädsla och skam, alltså skador som inte syns.', '{恐怖|きょうふ}や{恥|はじ}など、{目|め}に{見|み}えない{損害|そんがい}を{償|つぐな}うものです。'),
  tf('q2', 'detail', 'En ansvarsförsäkring ingår oftast i hemförsäkringen.', True,
     'I Sverige ingår den oftast i hemförsäkringen.', 'スウェーデンでは、たいてい{家財保険|かざいほけん}に{含|ふく}まれています。'),
  ch('q3', 'usage', 'En telefon går sönder när någon tappar den på golvet i en butik. Vad är det för skada?', ['Sakskada', 'Personskada', 'Medvållande', 'Betänketid'],
     'Man skiljer mellan personskador, alltså skador på en människas kropp eller hälsa, och sakskador, alltså skador på saker.', '{物|もの}が{壊|こわ}れるのは「sakskada（{物損|ぶっそん}）」です。'),
  ch('q4', 'inference', 'Ett par med en son på tio år vill skilja sig. Vad gäller?', ['De måste ha sex månaders betänketid', 'De får inte skilja sig', 'De måste säga varför', 'De kan skilja sig samma dag'],
     'Men om bara den ena vill skilja sig, eller om det finns barn under 16 år hemma, måste paret först ha sex månaders betänketid.', '16{歳未満|さいみまん}の{子|こ}どもがいるので、6か{月|げつ}の{熟慮期間|じゅくりょきかん}が{必要|ひつよう}です。'),
  tf('q5', 'inference', 'En hundägare som har varit mycket försiktig behöver aldrig betala om hunden biter någon.', False,
     'Den som har en hund måste till exempel betala om hunden biter någon, även om ägaren har varit försiktig.', '{犬|いぬ}の{飼|か}い{主|ぬし}は、{注意|ちゅうい}していても、{犬|いぬ}が{人|ひと}をかめば{賠償|ばいしょう}しなければなりません。')])
conv = ('Ni pratar om ansvar för skador och om familjens lagar.',
 ['Har du en försäkring som skulle betala om du förstörde någon annans sak?', 'Är det rätt att en cyklist utan lampa får mindre pengar efter en olycka?',
  'Vad tycker du om att man i Sverige kan skilja sig utan att säga varför?', 'Hur skiljer sig reglerna om skilsmässa i Japan från de svenska?'])
fd(187, 'skadestand-och-familjeratt', 'Skadestånd och familjerätt', '{損害賠償|そんがいばいしょう}と{家族法|かぞくほう}',
   'Lär dig förstå vilka skador man kan få ersättning för och när man själv måste betala, och vad lagen säger om äktenskap och skilsmässa.',
   'どんな{損害|そんがい}について{賠償|ばいしょう}を{受|う}けられるか、いつ{自分|じぶん}が{払|はら}わなければならないか、そして{結婚|けっこん}と{離婚|りこん}について{法律|ほうりつ}が{何|なに}を{定|さだ}めているかを{理解|りかい}できるようになります。',
   'C1', reading, conv, tags=['samhälle', 'juridik'])
