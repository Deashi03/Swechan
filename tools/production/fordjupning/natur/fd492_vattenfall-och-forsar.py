import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
reading = ('En älvs väg från fjäll till hav', [
 'De stora älvarna i norra Sverige rinner upp i fjällen, där snö och is smälter på våren. Därifrån rinner de mot sydost, genom skogar och sjöar, ner till Östersjön. På vägen får de vatten från många mindre bäckar och åar. Ett sådant vattendrag kallas ett tillflöde.',
 'När en älv rinner genom en sjö, har sjön både tillflöden och ett utlopp. Utloppet är det ställe där vattnet rinner ut ur sjön igen. Vänern, Sveriges största sjö, har många tillflöden, men bara ett utlopp: Göta älv, som rinner ner till Göteborg.',
 'Där marken lutar mycket, forsar vattnet fram mellan stenarna. Om det finns en brant klippa, störtar vattnet ner och blir ett vattenfall. Ett stort vattenfall dånar så högt att man inte kan höra vad någon säger bredvid. Många turister kommer för att titta, och på vissa forsar kan man åka forsränning i gummibåt.',
 'På våren kommer islossningen. Isen på älven går sönder i stora block som strömmen för med sig. Ibland fastnar isen och bildar en damm, och då kan vattnet stiga snabbt och översvämma marken runt omkring.',
 'Många älvar har byggts ut med kraftverk som ger el. Dammarna stoppar laxen, som vill simma uppströms för att lägga ägg. Därför bygger man en laxtrappa vid dammen, en väg med små steg där fisken kan ta sig förbi. Där en flod når havet, kan den dela sig i flera flodarmar och bilda ett delta. Sådana deltan finns också i Sverige, där några av de stora älvarna når havet.'],
 [ch('q1', 'detail', 'Var rinner de stora älvarna i norra Sverige upp?', ['I fjällen', 'I Östersjön', 'I Vänern', 'I Göteborg'],
     'De stora älvarna i norra Sverige rinner upp i fjällen, där snö och is smälter på våren.', 'スウェーデン{北部|ほくぶ}の{大|おお}きな{川|かわ}は、{山地|さんち}に{源|みなもと}を{発|はっ}しています。'),
  tf('q2', 'detail', 'Vänern har många utlopp.', False,
     'Vänern, Sveriges största sjö, har många tillflöden, men bara ett utlopp: Göta älv, som rinner ner till Göteborg.', 'ヴェーネルン{湖|こ}には{流|なが}れ{込|こ}む{川|かわ}がたくさんありますが、{流|なが}れ{出|で}る{川|かわ}はイェータ{川|がわ}{一|ひと}つだけです。'),
  ch('q3', 'usage', 'Vad gör vattnet när det finns en brant klippa?', ['Det störtar ner', 'Det stannar', 'Det fryser', 'Det rinner uppströms'],
     'Om det finns en brant klippa, störtar vattnet ner och blir ett vattenfall.', '{急|きゅう}な{崖|がけ}があると、{水|みず}は{真|ま}っ{逆|さか}さまに{落|お}ちて{滝|たき}になります。'),
  ch('q4', 'inference', 'Varför kan det bli översvämning vid islossningen?', ['Isen fastnar och bildar en damm', 'Snön slutar smälta', 'Laxen simmar uppströms', 'Kraftverken stängs'],
     'Ibland fastnar isen och bildar en damm, och då kan vattnet stiga snabbt och översvämma marken runt omkring.', '{氷|こおり}が{引|ひ}っかかってせきのようになると、{水位|すいい}が{急|きゅう}に{上|あ}がり、まわりの{土地|とち}が{水|みず}につかることがあります。'),
  tf('q5', 'detail', 'En laxtrappa hjälper fisken förbi en damm.', True,
     'Därför bygger man en laxtrappa vid dammen, en väg med små steg där fisken kan ta sig förbi.', 'ダムのそばに{魚道|ぎょどう}をつくり、{魚|さかな}が{通|とお}れるようにします。')])
conv = ('Ni pratar om älvar, forsar och vattenfall.',
 ['Vilket är det största vattenfall du har sett?', 'Skulle du vilja åka forsränning? Varför eller varför inte?',
  'Är det rätt att bygga kraftverk i älvarna, när det skadar fisken?', 'Vilka kända floder och vattenfall finns det i Japan?'])
fd(492, 'vattenfall-och-forsar', 'Vattenfall och forsar', '{滝|たき}と{急流|きゅうりゅう}',
   'Lär dig beskriva en älvs väg från fjället till havet och förklara vad som händer med vattnet i forsar, vattenfall och vid islossningen.',
   '{川|かわ}が{山地|さんち}から{海|うみ}まで{流|なが}れる{道|みち}すじを{説明|せつめい}し、{急流|きゅうりゅう}や{滝|たき}、{解氷|かいひょう}のときに{水|みず}に{何|なに}が{起|お}きるかを{説明|せつめい}できるようになります。',
   'C1', reading, conv, tags=['geografi', 'vatten'])
