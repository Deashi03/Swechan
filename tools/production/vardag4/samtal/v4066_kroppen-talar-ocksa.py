import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v4 import *
reading = ('Intervjun', [
 'Takeshi ska på en anställningsintervju på ett stort företag. Han kommer tidigt och väntar utanför med händerna i fickorna. Han är nervös.',
 'Inne i rummet sitter två personer. Chefen Anders lutar sig tillbaka i stolen och ser lugn ut. Den andra, Lisa, frågar varför Takeshi vill ha jobbet. Takeshi skruvar på sig och vill helst göra sig liten.',
 'Men sedan säger Anders med glimten i ögat: – Vi är inte farliga! Han blinkar åt Takeshi, och Takeshi skrattar. Nu känns allt lättare, och han svarar lugnt på resten av frågorna.',
 'När intervjun är slut ser Takeshi i ögonvrån att Lisa ler mot Anders. Det är nog ett gott tecken.',
 'På vägen hem tänker han på vad hans vän Simon sa i går. Man ska inte stå bredbent med händerna i sidorna på en intervju, för då ser man arg ut. Och vissa gester, som att peka på någon, kan vara stötande. Det har Takeshi i alla fall inte gjort.'],
 [ch('q1', 'detail', 'Hur väntar Takeshi utanför?', ['Med händerna i fickorna', 'Med händerna i sidorna', 'Bredbent', 'På en stol inne i rummet'],
     'Han kommer tidigt och väntar utanför med händerna i fickorna.', 'タケシは、ポケットに{手|て}を{入|い}れて{外|そと}で{待|ま}っています。'),
  tf('q2', 'inference', 'Takeshi känner sig osäker när Lisa frågar varför han vill ha jobbet.', True,
     'Takeshi skruvar på sig och vill helst göra sig liten.', 'タケシはもじもじして、できれば{目立|めだ}たないようにしたいと{思|おも}っているので、{不安|ふあん}なのだとわかります。'),
  ch('q3', 'usage', 'Vad betyder det att Anders säger något med glimten i ögat?', ['Han skojar.', 'Han är arg.', 'Han är ledsen.', 'Han menar allvar.'],
     'Men sedan säger Anders med glimten i ögat: – Vi är inte farliga!', 'アンデシュはいたずらっぽく{言|い}っているので、{冗談|じょうだん}だとわかります。'),
  tf('q4', 'detail', 'Takeshi ser att Lisa ler mot Anders.', True,
     'När intervjun är slut ser Takeshi i ögonvrån att Lisa ler mot Anders.', '{面接|めんせつ}の{後|あと}、タケシは{目|め}の{端|はし}で、リサがアンデシュにほほえむのを{見|み}ます。'),
  ch('q5', 'detail', 'Varför ska man inte stå bredbent med händerna i sidorna på en intervju, enligt Simon?', ['Då ser man arg ut.', 'Då ser man blyg ut.', 'Då ser man trött ut.', 'Det är för gammaldags.'],
     'Man ska inte stå bredbent med händerna i sidorna på en intervju, för då ser man arg ut.', 'シモンによると、{足|あし}を{広|ひろ}げて{腰|こし}に{手|て}を{当|あ}てて{立|た}つと、{怒|おこ}っているように{見|み}えるからです。')])
conv = ('Du pratar med en vän om kroppsspråk på en intervju eller ett möte.',
 ['Hur sitter och står du när du är nervös?', 'Vad gör en person som får dig att känna dig lugn?',
  'Vilka gester kan vara stötande i Japan men inte i Sverige?', 'Hur visar man att man skojar utan att säga det?'])
v4(66, 'kroppen-talar-ocksa', 'Kroppen talar också', '{体|からだ}も{語|かた}る',
   'Lär dig beskriva hur människor står, sitter och använder ögonen, och vad det kan säga om hur de känner sig.',
   '{人|ひと}の{立|た}ち{方|かた}、{座|すわ}り{方|かた}、{目|め}の{使|つか}い{方|かた}を{説明|せつめい}し、そこから{気持|きも}ちがどう{読|よ}み{取|と}れるかを{話|はな}せるようになります。',
   'B2', reading, conv, tags=['samtal', 'kroppsspråk'])
