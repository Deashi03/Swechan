import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v4 import *
fix('s.astmamedicin.1',
    defSv='Medicin för den som har en sjukdom i luftvägarna och lätt får svårt att andas, ofta i en inhalator.',
    defJa='{気道|きどう}の{病気|びょうき}があって{息|いき}が{苦|くる}しくなりやすい{人|ひと}のための{薬|くすり}。たいてい{吸入器|きゅうにゅうき}に{入|はい}っている。')
fix('s.inhalera.1',
    explanation={'sv': 'Att inhalera betyder att andas in något djupt, oftast medicin i form av en fin dimma eller ett pulver. Det är vanligt vid sjukdomar i luftvägarna, eftersom medicinen då kommer direkt ner i luftrören och lungorna. Det är viktigt att andas in på rätt sätt, och personalen på vårdcentralen kan visa hur man gör.',
                 'ja': '「inhalera」は、たいてい{細|こま}かい{霧|きり}や{粉|こな}になった{薬|くすり}を、{深|ふか}く{吸|す}い{込|こ}むことです。{薬|くすり}が{直接|ちょくせつ}{気管|きかん}や{肺|はい}に{届|とど}くので、{気道|きどう}の{病気|びょうき}によく{使|つか}われます。{正|ただ}しい{吸|す}い{方|かた}が{大切|たいせつ}で、{診療所|しんりょうじょ}のスタッフがやり{方|かた}を{教|おし}えてくれます。'},
    usageNote={'sv': 'Att inhalera är att andas in. Astmamedicin är en medicin som man ofta inhalerar från en inhalator.',
               'ja': 'inhalera は{吸|す}い{込|こ}むことです。astmamedicin は、{吸入器|きゅうにゅうき}から{吸入|きゅうにゅう}することが{多|おお}い{薬|くすり}です。'})
reading = ('Oskar flyttar', [
 'Oskar är tjugotvå år och fortfarande hemmaboende i Västerås. – Han bor på hotell mamma, skämtar hans syster Lisa. Mamma lagar maten och tvättar hans kläder.',
 'Men nu ska det bli ändring. När Oskar var liten ställde pappa honom i bostadskön, och nu har han så lång kötid att han kan få en etta nära centrum. Han har också sökt bostadsbidrag, eftersom han är ung och inte har så hög lön.',
 'Innan han flyttar ska han tågluffa i Europa i en månad med två vänner. Mamma är lite orolig. – Har du packat din astmamedicin? Kom ihåg att inhalera varje morgon. – Ja, mamma, svarar Oskar. Jag har varit på kollo, jag klarar mig.',
 'I augusti flyttar han in. Första veckan ringer han hem nästan varje kväll och frågar hur man tvättar ull och hur länge potatis ska koka. När han betalar sin första hyra i tid skickar han ett meddelande till Lisa: ”Tio vuxenpoäng till mig!”',
 'Hemma är det plötsligt tyst. – Nu har alla barnen flugit ur boet, säger mamma. Det är skönt, men lite tomt.'],
 [ch('q1', 'usage', 'Vad menar Lisa med att Oskar ”bor på hotell mamma”?', ['Mamma gör allt arbete hemma åt honom.', 'Oskar bor på ett hotell.', 'Mamma arbetar på ett hotell.', 'Oskar betalar mamma för att bo hemma.'],
     '– Han bor på hotell mamma, skämtar hans syster Lisa.', '{親|おや}に{料理|りょうり}や{洗濯|せんたく}をしてもらって{実家|じっか}で{暮|く}らしている、という{冗談|じょうだん}です。'),
  ch('q2', 'detail', 'Varför kan Oskar få en lägenhet?', ['Han har stått länge i bostadskön.', 'Han har köpt den.', 'Han har fått den av pappa.', 'Han har mycket hög lön.'],
     'När Oskar var liten ställde pappa honom i bostadskön, och nu har han så lång kötid att han kan få en etta nära centrum.', '{子|こ}どものころから{順番待|じゅんばんま}ちに{登録|とうろく}していたので、{待|ま}ち{期間|きかん}が{長|なが}く、アパートを{借|か}りられます。'),
  tf('q3', 'detail', 'Oskar ska resa med tåg i Europa innan han flyttar.', True,
     'Innan han flyttar ska han tågluffa i Europa i en månad med två vänner.', '{引|ひ}っ{越|こ}す{前|まえ}に、{友達|ともだち}{二人|ふたり}と1か{月|げつ}ヨーロッパを{列車|れっしゃ}で{旅|たび}します。'),
  tf('q4', 'inference', 'Oskar vet redan allt om att tvätta och laga mat.', False,
     'Första veckan ringer han hem nästan varje kväll och frågar hur man tvättar ull och hur länge potatis ska koka.', 'オスカルは{毎晩|まいばん}のように{家|いえ}に{電話|でんわ}して、{洗濯|せんたく}や{料理|りょうり}のことを{聞|き}いています。'),
  ch('q5', 'inference', 'Hur känner sig mamma när alla barnen har flyttat?', ['Det är skönt men lite tomt.', 'Hon är bara glad.', 'Hon är arg på Oskar.', 'Hon vill också flytta.'],
     'Det är skönt, men lite tomt.', '{子|こ}どもたちが{巣立|すだ}って、ほっとしていますが、{少|すこ}し{寂|さび}しいです。')])
conv = ('Ni pratar om att flytta hemifrån och om att bli vuxen.',
 ['Hur gammal var du när du flyttade hemifrån?', 'När fick du vuxenpoäng senast? Vad gjorde du?',
  'Är det vanligt att unga i Japan bor hemma länge?', 'Skulle du vilja tågluffa? Vart?'])
v4(191, 'flytta-hemifran', 'Flytta hemifrån', '{実家|じっか}を{出|で}る',
   'Lär dig prata om att flytta hemifrån, om att hitta en bostad i Sverige och om att klara sig själv.',
   '{実家|じっか}を{出|で}ること、スウェーデンで{住|す}まいを{探|さが}すこと、{自分|じぶん}でやっていくことについて{話|はな}せるようになります。',
   'B2', reading, conv, tags=['vardag', 'boende', 'familj'])
