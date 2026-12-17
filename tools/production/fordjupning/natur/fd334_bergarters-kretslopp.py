import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
reading = ('Ett kretslopp i sten', [
 'Geologi är vetenskapen om jorden, om berg och stenar och hur de förändras. Den som arbetar med geologi kallas geolog. En geolog går ofta ut i naturen och tar stenprov med en hammare. Proven undersöks sedan i ett laboratorium. Med hjälp av många prov kan man göra en berggrundskarta, som visar vilka bergarter som finns under marken i ett område.',
 'Jordskorpan ser fast och stilla ut, men den är i ständig förändring. Det går bara så långsamt att vi inte märker det. Geologer talar därför om bergarternas kretslopp: samma material kan bli olika bergarter många gånger under jordens historia.',
 'Kretsloppet har flera stadier. I det första stadiet kommer smält sten upp ur djupet och stelnar. Så bildas magmatiska bergarter, till exempel granit.',
 'I nästa stadium bryts berget ner. Vatten, is och vind nöter på stenen, och små bitar lossnar. Floder och isar transporterar sedan bitarna, ibland mycket långt. Till slut lägger sig sand och lera i lager på botten av sjöar och hav. Under lång tid trycks lagren ihop till nya, sedimentära bergarter, som sandsten.',
 'Om bergarterna sedan hamnar djupt ner i jordskorpan, kan värme och tryck förändra dem till metamorfa bergarter. Och om de smälter, börjar kretsloppet om igen. Ett varv kan ta hundratals miljoner år. Det låter som en mycket lång tid, men med geologiska mått är det inte särskilt långt.'],
 [ch('q1', 'detail', 'Vad visar en berggrundskarta?', ['Vilka bergarter som finns under marken', 'Var vägarna går', 'Hur vädret blir', 'Var det bor människor'],
     'Med hjälp av många prov kan man göra en berggrundskarta, som visar vilka bergarter som finns under marken i ett område.', 'たくさんの{試料|しりょう}をもとに、ある{地域|ちいき}の{地下|ちか}にどんな{岩石|がんせき}があるかを{示|しめ}す{地質図|ちしつず}を{作|つく}ることができます。'),
  ch('q2', 'usage', 'Vad betyder det att jordskorpan är i ständig förändring?', ['Den förändras hela tiden', 'Den förändras aldrig', 'Den förändras bara på vintern', 'Den förändras mycket snabbt'],
     'Jordskorpan ser fast och stilla ut, men den är i ständig förändring.', '{地殻|ちかく}は{固|かた}く{動|うご}かないように{見|み}えますが、{絶|た}えず{変化|へんか}しています。'),
  tf('q3', 'detail', 'Floder och isar kan transportera bitar av sten långt.', True,
     'Floder och isar transporterar sedan bitarna, ibland mycket långt.', '{川|かわ}や{氷河|ひょうが}は、{石|いし}のかけらを{時|とき}にはとても{遠|とお}くまで{運|はこ}びます。'),
  ch('q4', 'inference', 'Hur bildas sandsten?', ['Lager av sand trycks ihop under lång tid', 'Smält sten kommer upp och stelnar', 'Värme och tryck förändrar granit', 'Vinden nöter på berget'],
     'Under lång tid trycks lagren ihop till nya, sedimentära bergarter, som sandsten.', '{長|なが}い{時間|じかん}をかけて{層|そう}が{押|お}し{固|かた}められ、{砂岩|さがん}のような{新|あたら}しい{堆積岩|たいせきがん}になります。'),
  tf('q5', 'inference', 'Ett varv i bergarternas kretslopp tar några tusen år.', False,
     'Ett varv kan ta hundratals miljoner år.', '{岩石|がんせき}の{循環|じゅんかん}の{一周|いっしゅう}には、{何億年|なんおくねん}もかかることがあります。')])
conv = ('Ni pratar om berg och stenar och om hur jorden förändras.',
 ['Har du samlat stenar som barn eller som vuxen? Varför?', 'Vilka spår av jordens förändring kan man se i naturen?',
  'Skulle du vilja arbeta som geolog? Varför eller varför inte?', 'Japan har många vulkaner. Vad vet du om bergarterna där?'])
fd(334, 'bergarters-kretslopp', 'Bergarters kretslopp', '{岩石|がんせき}の{循環|じゅんかん}',
   'Lär dig förklara hur geologer undersöker berget och hur bergarter långsamt bildas, bryts ner och blir nya bergarter i ett kretslopp.',
   '{地質学者|ちしつがくしゃ}が{岩|いわ}をどう{調|しら}べるか、そして{岩石|がんせき}がゆっくりとでき、{壊|こわ}れ、また{新|あたら}しい{岩石|がんせき}になる{循環|じゅんかん}を{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['geologi', 'bergarter'])
