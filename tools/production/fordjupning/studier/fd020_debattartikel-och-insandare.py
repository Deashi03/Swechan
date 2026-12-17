import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *

reading = ('Insändaren om biblioteket', [
 'Kommunen vill stänga biblioteket i Brobyn för att spara pengar. Ingrid, 72 år, blir arg när hon läser om det i lokaltidningen. Hon bestämmer sig för att tycka till och skriver en insändare.',
 'Först skriver hon två sidor, men tidningen refuserar texten. En redaktör förklarar att en insändare ska vara kort, högst 2 000 tecken. Ingrid stryker hälften och skickar in texten igen. Nu publicerar tidningen den på debattsidan. Hon skriver under med sitt eget namn, för hon vill inte vara anonym.',
 'Insändaren väcker debatt. Många läsare håller med Ingrid. En lärare skriver en längre debattartikel om hur viktigt biblioteket är för barnen. Skribenten uppmanar politikerna att tänka om.',
 'Kommunalrådet svarar med en replik. Han skriver att kommunen måste spara och att böcker också finns på nätet. Men hans argumentation har en svag punkt: många äldre och många barn har inga egna datorer. Läraren slår hål på hans argument i en ny text med siffror från biblioteket.',
 'Några dagar senare skriver tidningen om saken i en ledare. Ledarskribenten tycker att biblioteket väger tyngre än de pengar som kommunen kan spara. En opinionsmätning som tidningen har gjort visar också att de flesta i kommunen vill behålla biblioteket.',
 'Till och med tidningens krönikör skriver om saken. I sin krönika berättar hon med humor om när hon lånade sin första bok i Brobyn. Ingrid läser allt och ler. Hon har blivit en lokal debattör.',
 ], [
  ch('q1', 'detail', 'Varför skriver Ingrid en insändare?', ['Kommunen vill stänga biblioteket', 'Hon vill sälja böcker', 'Tidningen ber henne skriva', 'Biblioteket ska få nya böcker'],
     'Kommunen vill stänga biblioteket i Brobyn för att spara pengar.', '{市|し}が{図書館|としょかん}を{閉|し}めようとしているからです。'),
  ch('q2', 'detail', 'Varför refuserar tidningen hennes första text?', ['Den är för lång', 'Den är anonym', 'Den innehåller fel', 'Den handlar om fel kommun'],
     'En redaktör förklarar att en insändare ska vara kort, högst 2 000 tecken.', '{原稿|げんこう}が{長|なが}すぎたからです。'),
  ch('q3', 'usage', 'Vem skriver en replik?', ['Kommunalrådet', 'Läraren', 'Krönikören', 'Ingrid'],
     'Kommunalrådet svarar med en replik.', '{市|し}の{幹部|かんぶ}{議員|ぎいん}が{反論|はんろん}{記事|きじ}を{書|か}きます。'),
  tf('q4', 'detail', 'Ingrid skriver under insändaren med sitt eget namn.', True,
     'Hon skriver under med sitt eget namn, för hon vill inte vara anonym.', '{匿名|とくめい}ではなく、{自分|じぶん}の{名前|なまえ}で{署名|しょめい}します。'),
  tf('q5', 'inference', 'Ledarskribenten håller med kommunalrådet.', False,
     'Ledarskribenten tycker att biblioteket väger tyngre än de pengar som kommunen kan spara.', '{論説委員|ろんせついいん}は、{節約|せつやく}できるお{金|かね}より{図書館|としょかん}のほうが{大切|たいせつ}だと{考|かんが}えています。'),
 ])
conv = ('Ni pratar om insändare, debattartiklar och krönikor.',
 ['Läser du debattsidan eller insändare i någon tidning?', 'Om du skrev en insändare, vad skulle den handla om?', 'Är det bättre att skriva under med sitt namn eller att vara anonym?', 'Vad är skillnaden mellan en krönika och en nyhetsartikel?'])
fd(20, 'debattartikel-och-insandare', 'Debattartikel och insändare', '{意見|いけん}{記事|きじ}と{投書|とうしょ}',
   'Lär dig hur man säger sin åsikt i en tidning, hur en debatt går fram och tillbaka och hur man bedömer argumenten.',
   '{新聞|しんぶん}で{自分|じぶん}の{意見|いけん}を{述|の}べる{方法|ほうほう}、{議論|ぎろん}がどのようにやりとりされるか、そして{論拠|ろんきょ}をどう{評価|ひょうか}するかがわかるようになります。',
   'B2', reading, conv, tags=['medier', 'debatt', 'åsikter'])
