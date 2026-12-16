import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
reading = ('Storstäder långt hemifrån', [
 'I Nordamerika och Sydamerika finns några av världens största städer. De har vuxit snabbt de senaste hundra åren, när människor har flyttat från landet för att hitta arbete. Städerna är rika på kultur, men skillnaden mellan rika och fattiga är ofta stor.',
 'Brasilien är det största landet i Sydamerika, och de flesta brasilianare bor i städer. Språket är portugisiska, eftersom landet en gång var en koloni under Portugal. I Rio de Janeiro bor många människor i favelor, fattiga bostadsområden som ofta är byggda på branta bergssluttningar runt staden. Varje år i februari eller mars firar staden karneval, med musik, dans och färgglada dräkter på gatorna.',
 'Los Angeles i USA är känt för sin filmindustri. I stadsdelen Hollywood har man gjort filmer i mer än hundra år, och filmerna säljs över hela världen och ger landet många miljarder dollar. Längre söderut, vid gränsen mot Mexiko, ligger flera gränsstäder. Där korsar varje dag många människor gränsen för att arbeta, handla eller hälsa på släktingar. På husen i sådana städer ser man ofta stora väggmålningar, som berättar om människornas historia och liv.',
 'På andra sidan Stilla havet ligger Australien, som både är ett land och en egen kontinent. Nästan alla människor i landet bor i städer längs kusterna, till exempel Sydney och Melbourne. Det mesta av landet är torrt och nästan tomt på människor.',
 'Mitt i Australien står Uluru, ett stort, rött berg som reser sig ensamt över en platt slätt. Berget är heligt för de folk som har levt i området i tusentals år. Sedan 2019 är det förbjudet för turister att klättra upp på berget.'],
 [ch('q1', 'detail', 'Varför talar man portugisiska i Brasilien?', ['Landet var en gång en koloni under Portugal', 'Det ligger nära Portugal', 'Många turister kommer från Portugal', 'Det är samma språk som spanska'],
     'Språket är portugisiska, eftersom landet en gång var en koloni under Portugal.', 'ブラジルはかつてポルトガルの{植民地|しょくみんち}だったので、ポルトガル{語|ご}が{話|はな}されています。'),
  ch('q2', 'usage', 'Vad är en favela?', ['Ett fattigt bostadsområde', 'En stor fest', 'En målning på en vägg', 'Ett berg i Australien'],
     'I Rio de Janeiro bor många människor i favelor, fattiga bostadsområden som ofta är byggda på branta bergssluttningar runt staden.', 'ファベーラとは、{町|まち}のまわりの{急|きゅう}な{斜面|しゃめん}によく{建|た}てられた{貧|まず}しい{住宅地|じゅうたくち}です。'),
  tf('q3', 'detail', 'Hollywood är en stadsdel i Los Angeles.', True,
     'I stadsdelen Hollywood har man gjort filmer i mer än hundra år, och filmerna säljs över hela världen och ger landet många miljarder dollar.', 'ロサンゼルスのハリウッド{地区|ちく}では、100{年|ねん}{以上|いじょう}{前|まえ}から{映画|えいが}がつくられています。'),
  ch('q4', 'inference', 'Varför är det tomt på människor i det mesta av Australien?', ['Landet är torrt', 'Det är för kallt', 'Det är förbjudet att bo där', 'Det finns för många berg'],
     'Det mesta av landet är torrt och nästan tomt på människor.', 'オーストラリアの{大部分|だいぶぶん}は{乾燥|かんそう}していて、ほとんど{人|ひと}が{住|す}んでいません。'),
  tf('q5', 'detail', 'Turister får klättra upp på Uluru.', False,
     'Sedan 2019 är det förbjudet för turister att klättra upp på berget.', '2019{年|ねん}から、{観光客|かんこうきゃく}がウルルに{登|のぼ}ることは{禁止|きんし}されています。')])
conv = ('Ni pratar om storstäder och kända platser i Amerika och Australien.',
 ['Vilken stad i Amerika eller Australien skulle du helst vilja besöka?', 'Har du sett en karneval eller en stor fest på gatorna?',
  'Finns det fina väggmålningar i din stad?', 'Vad tycker du om att det är förbjudet att klättra på Uluru?'])
fd(499, 'stader-i-amerika-och-australien', 'Storstäder i Amerika och Australien', 'アメリカ{大陸|たいりく}とオーストラリアの{大都市|だいとし}',
   'Lär dig beskriva livet i några stora städer i Amerika och Australien, med deras språk, kultur och skillnader mellan rika och fattiga.',
   'アメリカ{大陸|たいりく}とオーストラリアのいくつかの{大都市|だいとし}の{暮|く}らしを、その{言語|げんご}や{文化|ぶんか}、{貧富|ひんぷ}の{差|さ}とともに{説明|せつめい}できるようになります。',
   'B1', reading, conv, tags=['geografi', 'städer'],
   factSources=[('Sedan 2019 är det förbjudet att klättra upp på Uluru.', 'Parks Australia, Uluru-Kata Tjuta National Park', 'aldrig')])
