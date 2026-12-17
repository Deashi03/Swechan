import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v3 import *
reading = ('Sommaren med konfirmationen', [
 'Jonas är femton år, och i sommar är det dags för hans konfirmation. Han är inte säker på att han tror på Gud. – Jag är nog agnostiker, säger han. Jag vet inte, och jag tror inte att någon kan veta. Hans storasyster Hanna är ateist, men hon var ändå med på konfirmationen, mest för att hennes vänner gjorde det.',
 'På lägret pratar de mycket om livsfrågor: Varför finns vi? Vad gör en människa lycklig? Prästen säger att alla har en livsåskådning, alltså ett sätt att se på livet och världen, och att den inte måste vara religiös.',
 'Varje söndag är det gudstjänst, och gruppen ska sjunga. Jonas har målbrott, och ibland går rösten upp och ner mitt i en sång. Alla skrattar, men på ett snällt sätt.',
 'Han har också fått en stor finne på näsan, precis före fotot med hela gruppen. – Ingen ser den, säger Hanna. Men Jonas ser den.',
 'Efter lägret spelar han fotboll igen med sitt lag. Han har inte spelat på en månad och känner sig ringrostig, och dagsformen är inte den bästa. Men han har fått en egen livsfilosofi: att vara snäll mot andra och göra det bästa av varje dag.'],
 [ch('q1', 'detail', 'Vad säger Jonas om sin tro?', ['Han vet inte om det finns en gud', 'Han är säker på att Gud finns', 'Han är säker på att det inte finns någon gud', 'Han vill bli präst'],
     'Jag vet inte, och jag tror inte att någon kan veta.', 'ヨナスは、{神|かみ}がいるかどうかわからないし、だれにもわからないと{考|かんが}えています。'),
  ch('q2', 'usage', 'Vad är en livsåskådning enligt prästen?', ['Ett sätt att se på livet och världen', 'En bok om Gud', 'En sorts gudstjänst', 'En fest efter konfirmationen'],
     'Prästen säger att alla har en livsåskådning, alltså ett sätt att se på livet och världen, och att den inte måste vara religiös.', '「livsåskådning」は{人生観|じんせいかん}・{世界観|せかいかん}のことで、{宗教的|しゅうきょうてき}でなくてもかまいません。'),
  tf('q3', 'detail', 'Jonas röst går ibland upp och ner när han sjunger.', True,
     'Jonas har målbrott, och ibland går rösten upp och ner mitt i en sång.', 'ヨナスは{声変|こえが}わり{中|ちゅう}なので、{歌|うた}っている{途中|とちゅう}で{声|こえ}が{上|あ}がったり{下|さ}がったりします。'),
  ch('q4', 'inference', 'Varför spelar Jonas sämre fotboll efter lägret?', ['Han har inte spelat på en månad', 'Han har ont i foten', 'Han tycker inte om fotboll längre', 'Han har en finne'],
     'Han har inte spelat på en månad och känner sig ringrostig, och dagsformen är inte den bästa.', '1か{月|げつ}サッカーをしていなかったので{腕|うで}がなまっていて、その{日|ひ}の{調子|ちょうし}もよくありません。'),
  tf('q5', 'inference', 'Hanna tror på Gud.', False,
     'Hans storasyster Hanna är ateist, men hon var ändå med på konfirmationen, mest för att hennes vänner gjorde det.', 'ハンナは{無神論者|むしんろんしゃ}なので、{神|かみ}を{信|しん}じていません。')])
conv = ('Ni pratar om tro, livsfrågor och om att vara tonåring.',
 ['Har du en livsfilosofi?', 'Vilka livsfrågor tänker du ofta på?', 'Finns det något som liknar konfirmationen i Japan?',
  'Vad har du blivit ringrostig på?'])
v3(138, 'livsaskadning', 'Livsåskådning och tonår', '{人生観|じんせいかん}と10{代|だい}',
   'Lär dig prata om tro och livsåskådning på ett respektfullt sätt, och om saker som händer med kroppen och formen när man är tonåring.',
   '{信仰|しんこう}や{人生観|じんせいかん}について{相手|あいて}を{尊重|そんちょう}しながら{話|はな}し、10{代|だい}の{体|からだ}の{変化|へんか}や{調子|ちょうし}についても{話|はな}せるようになります。',
   'B2', reading, conv, tags=['livsåskådning', 'tonår'])
