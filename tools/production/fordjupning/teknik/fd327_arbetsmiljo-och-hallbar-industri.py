import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
reading = ('Tryggare jobb och renare stål', [
 'I industrin finns det två sorters risker för kroppen. Den första är arbetsolyckor, som händer plötsligt: någon faller, får något tungt över sig eller klämmer handen. Den andra sorten kommer långsamt. En belastningsskada i rygg, axlar eller händer kan växa fram under flera år, utan att man märker det i början.',
 'Klämrisk finns överallt där delar rör sig mot varandra, till exempel i en press eller mellan en gaffeltruck och en vägg. Därför sitter det maskinskydd på maskinerna: lock eller staket som gör att man inte kan komma åt de rörliga delarna. Ofta stannar maskinen om någon öppnar skyddet. Man får aldrig ta bort ett maskinskydd för att arbetet ska gå snabbare.',
 'Belastningsskador har ofta sin orsak i ensidigt arbete, där man gör samma rörelse om och om igen hela dagen. Här hjälper ergonomi, alltså kunskap om hur en arbetsplats ska vara för att kroppen inte ska ta skada. Det kan handla om rätt höjd på bordet, verktyg som är lätta att hålla eller hjälp med tunga lyft. Att byta arbetsuppgift varje timme är också bra.',
 'Samtidigt förändras industrin av allt högre miljökrav. Kunder, kommuner och lagar kräver att produkterna ska skada miljön så lite som möjligt. Ett viktigt svar är elektrifiering: maskiner, bilar och ugnar som drivs med el i stället för olja eller gas.',
 'Ett svenskt exempel är fossilfritt stål. Vanligt stål görs med hjälp av kol, och då bildas mycket koldioxid. I de nya verken ersätter man kolet med vätgas, som görs med el. Då bildas vatten i stället. Det nya arbetet kräver andra kunskaper än det gamla, och många som har jobbat länge i industrin behöver omskola sig.'],
 [ch('q1', 'detail', 'Hur skiljer sig en belastningsskada från en arbetsolycka?', ['Den kommer långsamt', 'Den händer plötsligt', 'Den finns bara på kontor', 'Den beror på maskinskydd'],
     'En belastningsskada i rygg, axlar eller händer kan växa fram under flera år, utan att man märker det i början.', '{負担|ふたん}による{障害|しょうがい}は{突然|とつぜん}ではなく、{何年|なんねん}もかけてゆっくり{起|お}こります。'),
  tf('q2', 'detail', 'Det är tillåtet att ta bort maskinskyddet om man har bråttom.', False,
     'Man får aldrig ta bort ett maskinskydd för att arbetet ska gå snabbare.', '{作業|さぎょう}を{速|はや}くするために{安全|あんぜん}カバーを{外|はず}すことは、{決|けっ}して{許|ゆる}されません。'),
  ch('q3', 'usage', 'Vilket av följande är ett exempel på god ergonomi?', ['Ett bord med rätt höjd', 'Att lyfta tunga saker själv', 'Att göra samma rörelse hela dagen', 'Att jobba utan pauser'],
     'Det kan handla om rätt höjd på bordet, verktyg som är lätta att hålla eller hjälp med tunga lyft.', '{机|つくえ}の{高|たか}さを{正|ただ}しくすることは、{人間工学|にんげんこうがく}の{例|れい}です。'),
  ch('q4', 'detail', 'Vad ersätter man kolet med när man gör fossilfritt stål?', ['Vätgas', 'Olja', 'Gas', 'Vatten'],
     'I de nya verken ersätter man kolet med vätgas, som görs med el.', '{新|あたら}しい{製鉄所|せいてつじょ}では、{石炭|せきたん}の{代|か}わりに{水素|すいそ}を{使|つか}います。'),
  tf('q5', 'inference', 'Omställningen till fossilfritt stål påverkar vad de anställda behöver kunna.', True,
     'Det nya arbetet kräver andra kunskaper än det gamla, och många som har jobbat länge i industrin behöver omskola sig.', '{新|あたら}しい{仕事|しごと}には{別|べつ}の{知識|ちしき}が{必要|ひつよう}なので、{多|おお}くの{人|ひと}が{学|まな}び{直|なお}す{必要|ひつよう}があります。')])
conv = ('Ni pratar om arbetsmiljö och om hur industrin förändras.',
 ['Har du haft ett arbete med ensidiga rörelser? Hur kändes det i kroppen?', 'Hur ser ergonomin ut där du studerar eller arbetar?',
  'Skulle du kunna tänka dig att omskola dig till ett helt annat yrke?', 'Vilka miljökrav tycker du att man ska ställa på industrin?'])
fd(327, 'arbetsmiljo-och-hallbar-industri', 'Arbetsmiljö och hållbar industri', '{労働環境|ろうどうかんきょう}と{持続可能|じぞくかのう}な{産業|さんぎょう}',
   'Lär dig förklara vilka risker det finns för kroppen i industrin, hur man skyddar sig mot dem och hur miljökraven förändrar arbetet.',
   '{産業|さんぎょう}の{現場|げんば}で{体|からだ}にどんな{危険|きけん}があるか、どう{身|み}を{守|まも}るか、そして{環境|かんきょう}への{要求|ようきゅう}が{仕事|しごと}をどう{変|か}えるかを{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['industri', 'arbetsmiljö', 'miljö'])
