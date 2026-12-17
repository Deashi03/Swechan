import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v3 import *
reading = ('Att säga nej utan att såra', [
 'I Japan var det svårt för Aiko att säga nej. Hon kände sig tvungen att tacka ja till nästan allt, även när hon var trött. I Sverige märker hon att folk tackar nej mycket oftare, och att ingen verkar bli arg för det.',
 'En kollega bjuder in henne att gå ut och dansa på fredag. Aiko vill avböja, men hur? Hon slår ner blicken en stund. Sedan säger hon: – Tack, men dans är inte min grej. Kanske en annan gång? Kollegan ler och säger: – Inga problem!',
 'På lördag är hon bjuden på fest hos grannen, men hon är mycket trött efter en lång vecka. Först vill hon hitta på en ursäkt, kanske en nödlögn om att hon är sjuk. Men hennes vän Sara säger att det räcker att skriva: ”Tyvärr, jag har förhinder.” Då kan man lämna återbud utan att förklara mer.',
 'På jobbet frågar chefen om Aiko kan arbeta extra på söndag. Aiko är upptagen, så hon säger nej, vänligt men bestämt. Hon svarar utan att titta bort. Chefen frågar flera gånger, men hon vill inte ge med sig.',
 'Hennes kollega Jonas har ett annat problem. Han tackar ja till allt och måste sedan dra sig ur i sista minuten. När Aiko frågar varför, ger han ett undvikande svar. Kanske är han rädd att folk ska titta snett på honom om han säger nej. Aiko tycker att det är bättre att tacka nej direkt. När grannen frågar om hon vill ha mer kaffe säger hon nu: – Nej tack, men tackar som frågar!'],
 [ch('q1', 'detail', 'Hur avböjer Aiko kollegans fråga om att dansa?', ['Hon säger att dans inte är hennes grej.', 'Hon säger att hon är sjuk.', 'Hon säger ingenting.', 'Hon säger att hon har förhinder.'],
     'Sedan säger hon: – Tack, men dans är inte min grej.', 'ダンスは{性|しょう}に{合|あ}わないと{言|い}いました。'),
  ch('q2', 'inference', 'Varför behöver Aiko inte hitta på en ursäkt till grannen?', ['Det räcker att skriva att hon har förhinder.', 'Grannen är hennes vän.', 'Festen är inställd.', 'Hon vill gå på festen.'],
     'Då kan man lämna återbud utan att förklara mer.', '「あいにく{都合|つごう}が{悪|わる}い」と{書|か}けば、{理由|りゆう}を{説明|せつめい}しなくても{断|ことわ}れるからです。'),
  ch('q3', 'usage', 'Vad betyder det att Jonas ger ett undvikande svar?', ['Han svarar inte riktigt på frågan.', 'Han svarar mycket ärligt.', 'Han svarar med en fråga.', 'Han svarar på japanska.'],
     'När Aiko frågar varför, ger han ett undvikande svar.', '「undvikande svar」は、{質問|しつもん}にきちんと{答|こた}えない、はぐらかすような{答|こた}えです。'),
  tf('q4', 'detail', 'Aiko arbetade extra på söndagen eftersom chefen frågade flera gånger.', False,
     'Chefen frågar flera gånger, men hon vill inte ge med sig.', '{上司|じょうし}に{何度|なんど}{頼|たの}まれても、アイコは{折|お}れませんでした。'),
  tf('q5', 'inference', 'Aiko har blivit bättre på att säga nej sedan hon kom till Sverige.', True,
     'I Japan var det svårt för Aiko att säga nej.', '{日本|にほん}では{断|ことわ}るのが{苦手|にがて}でしたが、{今|いま}は{上手|じょうず}に{断|ことわ}れるようになりました。')])
conv = ('En vän bjuder dig på något som du inte vill eller inte kan. Tacka nej på ett vänligt sätt.',
 ['Är det lätt eller svårt för dig att säga nej?', 'Hur avböjer man en inbjudan i ditt land?',
  'Är en nödlögn okej ibland? När?', 'Var tittar du när du säger nej till någon?'])
v3(161, 'avboja-vanligt', 'Avböja vänligt', '{丁寧|ていねい}に{断|ことわ}る',
   'Lär dig tacka nej till inbjudningar och frågor på ett vänligt och ärligt sätt, och förstå vad blicken säger när någon svarar.',
   '{誘|さそ}いや{頼|たの}みごとを、{親切|しんせつ}に{正直|しょうじき}に{断|ことわ}る{言|い}い{方|かた}と、{答|こた}えるときの{視線|しせん}が{伝|つた}えることを{学|まな}びます。',
   'B2', reading, conv, tags=['vardag', 'artighet', 'avböja'])
