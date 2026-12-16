import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
# Lästexten från den gamla modulen behålls; ett stycke om Anderna läggs till.
reading = ('Mellan två hav', [
 'Centralamerika är den smala delen av Amerika mellan Mexiko och Colombia. Hela området är ett långt näs mellan Nordamerika och Sydamerika. På ena sidan ligger Stilla havet och på den andra Atlanten.',
 'Längs kusten mot Stilla havet finns en lång rad vulkaner. Jorden runt vulkanerna är bra att odla i, och i bergen finns många kaffeodlingar. Högt uppe i bergen växer molnskog. Där är luften sval och fuktig, och molnen ligger ofta mellan träden. I skogarna lever färgglada fåglar, till exempel tukaner.',
 'I norr ligger Yucatanhalvön. Den är platt och har nästan inga floder. Vattnet rinner i stället under marken, och på många ställen har marken rasat ner så att det har blivit slukhål.',
 'Det smalaste stället är i Panama. Där byggde man Panamakanalen, som öppnade 1914. I kanalen finns slussar. De lyfter fartygen ungefär 26 meter upp till en sjö och sänker dem sedan igen på andra sidan. Så slipper fartygen åka runt hela Sydamerika.',
 'Söder om Panama börjar Sydamerika, och längs hela västkusten går Anderna. Det är världens längsta bergskedja på land, ungefär 7 000 kilometer lång. Det högsta berget är Aconcagua i Argentina, nästan 7 000 meter högt. Högt uppe mellan Peru och Bolivia ligger Titicacasjön, cirka 3 800 meter över havet. Den som reser dit direkt från kusten kan lätt få höjdsjuka, eftersom luften har mindre syre så högt upp.'],
 [ch('q1', 'detail', 'Vad finns det många av i bergen i Centralamerika?', ['Kaffeodlingar', 'Slukhål', 'Slussar', 'Korallrev'],
     'Jorden runt vulkanerna är bra att odla i, och i bergen finns många kaffeodlingar.', '{山|やま}にはコーヒー{農園|のうえん}がたくさんあります。'),
  tf('q2', 'detail', 'Det finns många stora floder på Yucatanhalvön.', False,
     'Den är platt och har nästan inga floder.', 'ユカタン{半島|はんとう}には{川|かわ}がほとんどありません。'),
  ch('q3', 'inference', 'Varför är Panamakanalen viktig för fartygen?', ['De slipper åka runt hela Sydamerika.', 'De kan åka upp på vulkanerna.', 'De kan se tukaner i molnskogen.', 'De kan åka till Titicacasjön.'],
     'Så slipper fartygen åka runt hela Sydamerika.', '{船|ふね}は{南|みなみ}アメリカをぐるっと{回|まわ}らなくてもよくなります。'),
  ch('q4', 'usage', 'Vad gör slussarna i Panamakanalen?', ['De lyfter fartygen upp till en sjö och sänker dem igen.', 'De stoppar vattnet från havet för alltid.', 'De gör kanalen bredare.', 'De ger fartygen el.'],
     'De lyfter fartygen ungefär 26 meter upp till en sjö och sänker dem sedan igen på andra sidan.', '{閘門|こうもん}は{船|ふね}を{湖|みずうみ}まで{持|も}ち{上|あ}げ、{反対側|はんたいがわ}でまた{下|さ}げます。'),
  tf('q5', 'inference', 'Man kan få höjdsjuka vid Titicacasjön.', True,
     'Den som reser dit direkt från kusten kan lätt få höjdsjuka, eftersom luften har mindre syre så högt upp.', '{海岸|かいがん}からすぐにチチカカ{湖|こ}へ{行|い}くと、{高山病|こうざんびょう}になりやすいです。')])
conv = ('Ni pratar om Central- och Sydamerika.',
 ['Vilket ställe i texten skulle du helst vilja besöka? Varför?', 'Har du druckit kaffe från Centralamerika?',
  'Har du varit högt uppe på ett berg, till exempel Fuji? Hur mådde du?', 'Vilka likheter finns det mellan Centralamerika och Japan?'])
F = [('Panamakanalen öppnade 1914. Slussarna lyfter fartygen omkring 26 meter upp till Gatúnsjön.', 'Panama Canal Authority; Encyclopaedia Britannica, ”Panama Canal”', 'aldrig'),
     ('Yucatanhalvön består av kalksten och har nästan inga ytvattendrag; vattnet rinner under jord, och ras i kalkstenen bildar cenoter (slukhål).', 'Encyclopaedia Britannica, ”Yucatán Peninsula”, ”cenote”', 'aldrig'),
     ('Anderna är omkring 7 000 km lång. Aconcagua i Argentina är 6 961 m hög. Titicacasjön ligger omkring 3 810 m över havet.', 'Encyclopaedia Britannica, ”Andes Mountains”, ”Aconcagua”, ”Lake Titicaca”', 'aldrig')]
fd(467, 'centralamerikas-geografi', 'Centralamerikas geografi', '{中央|ちゅうおう}アメリカの{地理|ちり}',
   'Lär dig om naturen i Centralamerika, från vulkaner och molnskog till Panamakanalen, och om Anderna längre söderut.',
   '{火山|かざん}や{雲霧林|うんむりん}からパナマ{運河|うんが}まで、{中央|ちゅうおう}アメリカの{自然|しぜん}と、さらに{南|みなみ}のアンデス{山脈|さんみゃく}について{学|まな}びます。',
   'B1', reading, conv, tags=['geografi', 'Amerika', 'Centralamerika'], factSources=F)
