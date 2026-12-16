import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
fix('s.riskområde.1',
    defSv='Ett område där det är större risk än vanligt att något farligt händer, till exempel översvämning eller skogsbrand.',
    defJa='{洪水|こうずい}や{森林火災|しんりんかさい}など、{危|あぶ}ないことが{起|お}こる{危険|きけん}がふつうより{高|たか}い{地域|ちいき}。',
    explanation={'sv': 'Ett riskområde är en plats där det är större risk för till exempel översvämning eller skogsbrand. Kommunerna gör kartor över riskområden, så att man inte bygger nya hus där. Man säger riskområde för något.',
                 'ja': '「riskområde」は、{洪水|こうずい}や{森林火災|しんりんかさい}などの{危険|きけん}が{高|たか}い{場所|ばしょ}です。{自治体|じちたい}は{危険区域|きけんくいき}の{地図|ちず}を{作|つく}り、そこに{新|あたら}しい{家|いえ}を{建|た}てないようにします。「riskområde för 〜（〜の{危険区域|きけんくいき}）」と{言|い}います。'})
reading = ('Att räkna på framtidens klimat', [
 'Klimatet har alltid ändrat sig. En del av förändringarna är naturlig variation, som sker av sig själv. Solaktiviteten ändrar sig till exempel lite i perioder på ungefär elva år, och stora vulkanutbrott kan göra jorden kallare under några år. Men den uppvärmning vi ser i dag går mycket snabbare, och den kan inte förklaras med sådana naturliga orsaker.',
 'För att förstå människans påverkan på klimatet använder forskarna klimatmodeller. En klimatmodell är ett datorprogram som delar in jorden, haven och atmosfären i miljontals små rutor. För varje ruta räknar programmet ut temperatur, vind och fukt med hjälp av fysikens lagar. Det kräver så många beräkningar att man måste använda en superdator. I Sverige arbetar SMHI i Norrköping med klimatmodeller.',
 'Resultaten har alltid en viss osäkerhet. Ingen vet exakt hur mycket koldioxid världen kommer att släppa ut, och vissa processer är svåra att räkna på. Ändå är resultaten från olika forskargrupper samstämmiga: jorden blir varmare så länge vi släpper ut mer växthusgaser.',
 'Vissa förändringar är självförstärkande. När isen i Arktis smälter, blir det mer mörkt hav som tar upp solens värme. Då blir det ännu varmare, och mer is smälter.',
 'Havet stiger av två skäl. Is på land smälter och rinner ut i havet, och vattnet tar mer plats när det blir varmare. Den här värmeutvidgningen förklarar en stor del av hur mycket havet har stigit hittills. Med hjälp av modellerna gör kommunerna kartor över riskområden för översvämning, så att man inte bygger nya hus där.'],
 [ch('q1', 'detail', 'Hur långa är solaktivitetens perioder ungefär?', ['Elva år', 'Ett år', 'Hundra år', 'Tusen år'],
     'Solaktiviteten ändrar sig till exempel lite i perioder på ungefär elva år, och stora vulkanutbrott kan göra jorden kallare under några år.', '{太陽活動|たいようかつどう}は、およそ11{年|ねん}の{周期|しゅうき}で{少|すこ}し{変化|へんか}します。'),
  ch('q2', 'usage', 'Varför behöver man en superdator för en klimatmodell?', ['Det krävs väldigt många beräkningar', 'Den kan mäta temperaturen ute', 'Den är billigare än vanliga datorer', 'Den kan se in i framtiden'],
     'Det kräver så många beräkningar att man måste använda en superdator.', '{計算|けいさん}の{量|りょう}がとても{多|おお}いので、スーパーコンピューターを{使|つか}わなければなりません。'),
  tf('q3', 'detail', 'Olika forskargrupper kommer fram till helt olika resultat.', False,
     'Ändå är resultaten från olika forskargrupper samstämmiga: jorden blir varmare så länge vi släpper ut mer växthusgaser.', 'それでも、さまざまな{研究|けんきゅう}グループの{結果|けっか}は{一致|いっち}しています。'),
  tf('q4', 'inference', 'När isen i Arktis smälter, blir uppvärmningen ännu starkare.', True,
     'Då blir det ännu varmare, och mer is smälter.', '{氷|こおり}がとけると{暗|くら}い{海|うみ}が{太陽|たいよう}の{熱|ねつ}を{吸収|きゅうしゅう}し、さらに{暖|あたた}かくなって、もっと{氷|こおり}がとけます。'),
  ch('q5', 'inference', 'Vad är värmeutvidgning, enligt texten?', ['Att vattnet tar mer plats när det blir varmare', 'Att isen på land smälter', 'Att solen ger mer värme', 'Att luften blir fuktigare'],
     'Is på land smälter och rinner ut i havet, och vattnet tar mer plats när det blir varmare.', '{陸|りく}の{氷|こおり}がとけて{海|うみ}に{流|なが}れこみ、また{水|みず}は{暖|あたた}かくなると{体積|たいせき}が{増|ふ}えます。')])
conv = ('Ni pratar om hur man kan veta något om framtidens klimat.',
 ['Litar du på klimatmodeller? Varför eller varför inte?', 'Vilka riskområden finns det där du bor?',
  'Hur märks klimatförändringarna i Japan?', 'Vad borde man göra med hus som redan ligger i ett riskområde?'])
fd(523, 'klimatmodeller', 'Klimatmodeller', '{気候|きこう}モデル',
   'Lär dig förklara hur forskare räknar ut framtidens klimat, varför resultaten är osäkra men ändå pålitliga, och varför havet stiger.',
   '{研究者|けんきゅうしゃ}が{将来|しょうらい}の{気候|きこう}をどう{計算|けいさん}するか、{結果|けっか}が{不確|ふたし}かでも{信頼|しんらい}できる{理由|りゆう}、そして{海面|かいめん}が{上|あ}がる{理由|りゆう}を{説明|せつめい}できるようになります。',
   'C1', reading, conv, tags=['klimat', 'modeller'])
