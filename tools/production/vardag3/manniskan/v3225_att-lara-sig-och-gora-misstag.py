import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v3 import *
reading = ('Morfar och Nils lär sig', [
 'Nils är nio år och bor på landet. Varje morgon tar han sin skolväska och åker skolskjuts till skolan, som ligger två mil bort. På eftermiddagen hämtar morfar Olle honom vid bussen.',
 'Olle är åttio men mycket vital. Han går långa promenader och har just börjat lära sig att använda en surfplatta. Nils förstår sig på datorer och vill gärna hjälpa honom.',
 'En dag ska Olle skicka en bild till sin syster. Han trycker och trycker, men ingenting händer. – Jag går bet, säger han till slut. Nils skrattar. – Morfar, man kan prova sig fram. Det är så man lär sig. Efter tio minuter går bilden iväg.',
 'Samtidigt har Nils fått bakläxa på en text i svenska. Han hade skrivit för snabbt och slarvigt. Han är ledsen och arg på sig själv. – Alla gör fel ibland, säger Olle. Man måste kunna förlåta sig själv. Jag gör fel varje dag med den här plattan!',
 'Olle är prestigelös och skrattar åt sina egna misstag. Det tycker Nils om. Nu sitter de ofta vid köksbordet tillsammans, Nils med sin text och Olle med sin surfplatta. De har båda fått en ny upptäckarglädje.',
 ], [
  ch('q1', 'detail', 'Hur tar sig Nils till skolan?', ['Han åker skolskjuts.', 'Han cyklar.', 'Morfar kör honom.', 'Han går.'],
     'Varje morgon tar han sin skolväska och åker skolskjuts till skolan, som ligger två mil bort.', '{毎朝|まいあさ}スクールバスで{学校|がっこう}に{行|い}きます。'),
  ch('q2', 'usage', 'Vad menar Olle när han säger ”Jag går bet”?', ['Han klarar inte att skicka bilden.', 'Han vill gå ut.', 'Han är hungrig.', 'Han vill vila.'],
     '– Jag går bet, säger han till slut.', '「gå bet」は、{難|むずか}しすぎてできない、お{手上|てあ}げだ、という{意味|いみ}です。'),
  tf('q3', 'detail', 'Nils fick bakläxa på en text i matte.', False,
     'Samtidigt har Nils fått bakläxa på en text i svenska.', 'やり{直|なお}しになったのは、スウェーデン{語|ご}の{作文|さくぶん}です。'),
  tf('q4', 'inference', 'Olle tycker inte att det är farligt att göra fel.', True,
     '– Alla gör fel ibland, säger Olle.', 'オッレは、{誰|だれ}でも{間違|まちが}えることがあると{言|い}っています。'),
  ch('q5', 'detail', 'Vad gör Olle och Nils nu vid köksbordet?', ['Nils skriver sin text och Olle övar på surfplattan.', 'De spelar kort.', 'De äter middag.', 'De tittar på tv.'],
     'Nu sitter de ofta vid köksbordet tillsammans, Nils med sin text och Olle med sin surfplatta.', 'ニルスは{作文|さくぶん}、オッレはタブレットに{取|と}り{組|く}んでいます。'),
 ])
conv = ('Ni pratar om att lära sig nya saker och om att göra misstag.',
 ['Vad har du lärt dig nyligen? Hur gick det?', 'Hur känns det när du går bet på något?', 'Är det lätt för dig att förlåta dig själv när du gör fel?', 'Hur ser man på misstag i skolan i Japan och i Sverige?'])
v3(225, 'att-lara-sig-och-gora-misstag', 'Att lära sig och göra misstag', '{学|まな}ぶことと{間違|まちが}えること',
   'Lär dig prata om hur man lär sig något nytt, om att inte klara något och få göra om, och om att se på sina misstag med ett leende.',
   '{新|あたら}しいことをどう{学|まな}ぶか、できなくてやり{直|なお}すこと、{自分|じぶん}の{間違|まちが}いを{笑|わら}って{受|う}け{止|と}めることについて{話|はな}せるようになります。',
   'B1', reading, conv, tags=['lärande', 'skola', 'människan'])
