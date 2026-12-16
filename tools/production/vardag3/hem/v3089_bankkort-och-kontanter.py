import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v3 import *
reading = ('Mamma i Sverige', [
 'Aikos mamma hälsar på från Japan. Hon har med sig många kontanter, men i Sverige betalar de flesta med bankkort eller mobilen.',
 'På ett kafé står det: ”Vi är kontantfria.” Man kan inte betala kontant, eftersom kaféet bara vill ta emot kort. – Tar ni betalkort? frågar mamma. Hon har ett japanskt kreditkort.',
 'Hon håller kortet mot kortterminalen. Hennes kort är kontaktlöst. Men sedan nekar maskinen kortet. – Knappa in din pinkod, säger personalen.',
 'Mamma har glömt sin pinkod. Aiko betalar i stället. – Det kanske inte finns täckning på kortet, säger Erik på skämt.',
 'Nästa dag vill mamma ta ut pengar. Det tar lång tid att hitta en uttagsautomat. – Förr fanns det en på nästan varje gata, säger Erik.',
 '– Och ge aldrig ditt kortnummer till någon i telefon, säger Aiko. Inte här och inte i Japan.'],
 [ch('q1', 'detail', 'Vad har mamma med sig?', ['Många kontanter', 'Inga pengar', 'Ett svenskt bankkort', 'Bara mobilen'],
     'Hon har med sig många kontanter, men i Sverige betalar de flesta med bankkort eller mobilen.', 'お{母|かあ}さんは{現金|げんきん}をたくさん{持|も}ってきました。'),
  tf('q2', 'detail', 'Kaféet tar emot kontanter.', False,
     'Man kan inte betala kontant, eftersom kaféet bara vill ta emot kort.', 'そのカフェはカードしか{受|う}け{付|つ}けないので、{現金|げんきん}は{使|つか}えません。'),
  ch('q3', 'usage', 'Vad betyder det att maskinen nekar kortet?', ['Den säger nej, och betalningen går inte igenom.', 'Den tar emot kortet utan kod.', 'Den ger mamma pengar.', 'Den skriver ut ett kvitto.'],
     'Men sedan nekar maskinen kortet.', '「neka」は「{断|ことわ}る」という{意味|いみ}で、{機械|きかい}がカードを{受|う}け{付|つ}けず、{支払|しはら}いができません。'),
  ch('q4', 'detail', 'Vad är svårt nästa dag?', ['Att hitta en uttagsautomat', 'Att hitta ett kafé', 'Att knappa in koden', 'Att ringa banken'],
     'Det tar lång tid att hitta en uttagsautomat.', '{次|つぎ}の{日|ひ}、ATMを{見|み}つけるのに{時間|じかん}がかかります。'),
  tf('q5', 'inference', 'Erik menar på allvar att det inte finns täckning på kortet.', False,
     '– Det kanske inte finns täckning på kortet, säger Erik på skämt.', 'エリックは{冗談|じょうだん}を{言|い}っているだけで、{本気|ほんき}ではありません。')])
conv = ('Ni pratar om bankkort och kontanter: hur ni betalar, om ni har kontanter med er och hur det är i Sverige jämfört med Japan.',
 ['Har du kontanter i plånboken just nu?', 'Betalar du oftast kontaktlöst eller med pinkod?', 'Var tar du ut pengar?', 'Är Japan på väg att bli kontantfritt?'])
v3(89, 'bankkort-och-kontanter', 'Bankkort och kontanter', 'カードと{現金|げんきん}',
   'Lär dig betala med kort och kontanter i Sverige, ta ut pengar och förstå vad som händer när kortet inte fungerar eller kontanter inte tas emot.',
   'スウェーデンでカードや{現金|げんきん}で{払|はら}い、お{金|かね}を{引|ひ}き{出|だ}し、カードが{使|つか}えないときや{現金|げんきん}が{使|つか}えないときに{何|なに}が{起|お}きているかがわかるようになります。',
   'B1', reading, conv, tags=['handel', 'pengar'],
   factSources=[{'text': 'De flesta i Sverige betalar med kort eller mobil; bara 5 procent betalade kontant senast de handlade i en butik.', 'source': 'Riksbanken, Betalningsrapport 2026', 'checked': '2026-12-02', 'recheck': 'årligen'}, {'text': 'En butik eller ett kafé får i de flesta fall själv bestämma om den tar emot kontanter (avtalsfrihet).', 'source': 'Konsumenternas Bank- och finansbyrå, ”Rättigheter och skyldigheter om kontanter”', 'checked': '2026-12-02', 'recheck': 'årligen'}])
