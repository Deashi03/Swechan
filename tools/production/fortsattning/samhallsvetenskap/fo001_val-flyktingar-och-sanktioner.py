import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fo import *
fix('s.hjälporganisation.1', defSv='En organisation som hjälper människor som har det svårt, till exempel efter en stor olycka eller i ett krig.',
    defJa='{大|おお}きな{事故|じこ}の{後|あと}や{戦争|せんそう}などで{困|こま}っている{人|ひと}を{助|たす}ける{団体|だんたい}。')
fix('s.sanktion.1', explanation={
    'sv': 'Sanktioner används när länder vill straffa eller pressa ett annat land utan att använda våld. Det kan till exempel betyda att man inte får handla med landet, resa dit eller flytta pengar dit. Ordet används oftast i plural: sanktioner. FN:s säkerhetsråd och EU kan besluta om sanktioner.',
    'ja': '{制裁|せいさい}は、{武力|ぶりょく}を{使|つか}わずにほかの{国|くに}を{罰|ばっ}したり{圧力|あつりょく}をかけたりしたいときに{使|つか}われます。たとえば、その{国|くに}と{貿易|ぼうえき}をしたり、そこへ{行|い}ったり、お{金|かね}を{移|うつ}したりできなくなります。ふつうは{複数形|ふくすうけい}の「sanktioner」で{使|つか}います。{国連|こくれん}の{安全保障理事会|あんぜんほしょうりじかい}やEUが{制裁|せいさい}を{決|き}めることができます。'})
fix('s.exportförbud.1', defSv='Ett beslut att man inte får sälja vissa varor till ett annat land.',
    defJa='{特定|とくてい}の{品物|しなもの}をほかの{国|くに}に{売|う}ってはいけないという{決定|けってい}。')
reading = ('Val hemma och politik ute i världen', [
 'I en demokrati bestämmer medborgarna genom att rösta. I Sverige är det val till riksdagen vart fjärde år. Den som får rösta står i röstlängden, en lista över alla som får rösta i ett visst område. När man kommer till vallokalen letar någon upp ens namn i listan. På så sätt kan ingen rösta två gånger.',
 'Det finns flera sätt att rösta. Den som inte kan komma på valdagen kan förtidsrösta under några veckor före valet, till exempel i ett köpcentrum. Den som är sjuk eller gammal kan i stället lämna en budröst. Då tar en annan person, till exempel en släkting, med rösten till vallokalen. Man kan också rösta blankt. Då lämnar man en röst utan namnet på något parti. En blank röst räknas, men den hjälper inget parti.',
 'Rösträkningen börjar när vallokalerna stänger på kvällen. Många sitter uppe hela valnatten och följer siffrorna på tv. Men resultatet den natten är inte helt säkert. Några dagar senare räknas alla röster en gång till, och först då vet man exakt hur många platser varje parti får.',
 'Politik handlar inte bara om det egna landet. Om ett land bryter mot internationella regler kan andra länder bestämma om sanktioner mot det. En vanlig sanktion är ett exportförbud. Då får man inte sälja vissa varor, till exempel vapen eller teknik, till landet. Tanken är att pressa landet att ändra sig utan att använda våld.',
 'Under ett krig måste många människor lämna sina hem. En flykting är en person som har lämnat sitt land för att hon inte är trygg där. Hjälporganisationer, till exempel Röda korset, ger flyktingar mat, vatten och en plats att sova på. Många flyktingar stannar först i ett grannland och hoppas kunna åka hem igen.'],
 [ch('q1', 'detail', 'Vad står i röstlängden?', ['Alla som får rösta i ett visst område', 'Alla partier som finns i valet', 'Alla röster som har räknats', 'Alla vallokaler i landet'],
     'Den som får rösta står i röstlängden, en lista över alla som får rösta i ett visst område.', '{選挙人名簿|せんきょにんめいぼ}には、ある{地域|ちいき}で{投票|とうひょう}できる{人|ひと}が{全員|ぜんいん}{載|の}っています。'),
  tf('q2', 'detail', 'En blank röst hjälper det största partiet.', False,
     'En blank röst räknas, men den hjälper inget parti.', '{白票|はくひょう}は{数|かぞ}えられますが、どの{党|とう}の{得|とく}にもなりません。'),
  ch('q3', 'usage', 'Vad kan man göra om man ska resa bort på valdagen?', ['Förtidsrösta', 'Rösta blankt', 'Vänta till valnatten', 'Stryka sitt namn i röstlängden'],
     'Den som inte kan komma på valdagen kan förtidsrösta under några veckor före valet, till exempel i ett köpcentrum.', '{投票日|とうひょうび}に{行|い}けない{人|ひと}は、{選挙|せんきょ}の{数週間前|すうしゅうかんまえ}から{期日前投票|きじつぜんとうひょう}ができます。'),
  tf('q4', 'inference', 'Siffrorna på valnatten kan ändras lite några dagar senare.', True,
     'Men resultatet den natten är inte helt säkert.', '{開票|かいひょう}の{夜|よる}の{結果|けっか}は{確定|かくてい}ではなく、{数日後|すうじつご}にもう{一度|いちど}{数|かぞ}え{直|なお}されます。'),
  ch('q5', 'inference', 'Varför bestämmer länder om sanktioner, enligt texten?', ['För att pressa ett land utan att använda våld', 'För att hjälpa flyktingar i landet', 'För att sälja mer teknik', 'För att räkna rösterna snabbare'],
     'Tanken är att pressa landet att ändra sig utan att använda våld.', '{武力|ぶりょく}を{使|つか}わずに、その{国|くに}が{考|かんが}えを{変|か}えるよう{圧力|あつりょく}をかけるためです。')])
conv = ('Ni jämför hur man röstar i Sverige och i Japan.',
 ['Hur röstar man i förväg i Japan, och hur skiljer det sig från att förtidsrösta i Sverige?', 'Varför tror du att en del människor röstar blankt?',
  'Brukar du följa valnatten på tv eller på nätet? Varför eller varför inte?', 'Tror du att sanktioner kan få ett land att ändra sig?'])
fo(1, 'val-flyktingar-och-sanktioner', 'Val, flyktingar och sanktioner', '{選挙|せんきょ}、{難民|なんみん}、{制裁|せいさい}',
   'Lär dig förklara hur ett val går till, från röstlängden till rösträkningen, och hur länder kan pressa ett annat land utan våld.',
   '{選挙人名簿|せんきょにんめいぼ}から{開票|かいひょう}まで、{選挙|せんきょ}の{流|なが}れを{説明|せつめい}し、{国|くに}が{武力|ぶりょく}を{使|つか}わずにほかの{国|くに}に{圧力|あつりょく}をかける{方法|ほうほう}を{理解|りかい}できるようになります。',
   'B2', reading, conv, tags=['samhälle', 'val', 'internationell politik'])
