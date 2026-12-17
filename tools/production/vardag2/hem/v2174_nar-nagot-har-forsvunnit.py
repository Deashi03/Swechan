import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v2 import *

fix('s.tappa-bort.1', frame={'subject': 'Hon', 'complement': 'nycklarna'})
fix('s.försvunnen.1', examples=[{'sv': 'Min mobil är försvunnen.', 'ja': '{携帯|けいたい}がなくなりました。'}])
fix('s.upphittad.1', examples=[
    {'sv': 'Upphittade saker lämnas till polisen.', 'ja': '{拾|ひろ}われた{物|もの}は{警察|けいさつ}に{届|とど}けられます。'},
    {'sv': 'Den upphittade väskan lämnades till polisen.', 'ja': '{拾|ひろ}われたかばんは{警察|けいさつ}に{届|とど}けられました。'}])
fix('s.efterlysa.1', explanation={
    'sv': 'Att efterlysa betyder att man ber många människor om hjälp att hitta någon eller något, till exempel med en lapp på väggen i affären eller på nätet. Även polisen kan efterlysa personer.',
    'ja': '「efterlysa」は、{店|みせ}の{壁|かべ}の{貼|は}り{紙|がみ}やネットなどで、{誰|だれ}かや{何|なに}かを{見|み}つけるのを{大勢|おおぜい}の{人|ひと}に{頼|たの}むことです。{警察|けいさつ}が{人|ひと}を{探|さが}すときにも{使|つか}います。'})

reading = ('Var är väskan?', [
 'Det är måndag morgon, och Simon ska gå till jobbet. Men hans lilla svarta väska är försvunnen. I den har han sina nycklar, sitt busskort och sitt bankkort.',
 'Han letar efter den överallt. Han letar igenom alla jackor i hallen och tittar under sängen. Till slut har han vänt upp och ner på hela lägenheten, men väskan är inte där.',
 '– Tänk efter, säger hans sambo Lena. Var hade du den senast? Simon minns att han hade den på bussen hem i går kväll.',
 'Först ringer han banken och spärrar kortet, så att ingen annan kan använda det. Sedan ringer han till bussbolaget. – Vi har en del upphittade saker här. Vi tittar efter, säger en man.',
 'Efter en stund ringer mannen tillbaka. Väskan låg kvar på bussen, och föraren har lämnat in den. Nycklarna är kvar, och busskortet också.',
 'På vägen hem ser Simon en lapp på en stolpe. Någon efterlyser en grå katt som har sprungit bort. – Jag hoppas att de också hittar igen det de har tappat bort, tänker han.',
 ], [
  ch('q1', 'detail', 'Vad finns i Simons väska?', ['Nycklar och två kort', 'Pengar och en mobil', 'Mat och vatten', 'En bok och en dator'],
     'I den har han sina nycklar, sitt busskort och sitt bankkort.', 'かばんの{中|なか}には{鍵|かぎ}とバスの{定期券|ていきけん}と{銀行|ぎんこう}のカードが{入|はい}っています。'),
  tf('q2', 'detail', 'Simon hittar väskan under sängen.', False,
     'Till slut har han vänt upp och ner på hela lägenheten, men väskan är inte där.', 'アパートじゅうをひっくり{返|かえ}して{探|さが}しましたが、かばんはありませんでした。'),
  ch('q3', 'usage', 'Varför spärrar Simon kortet?', ['Så att ingen annan kan använda det', 'För att det är gammalt', 'För att banken vill det', 'För att han har ett nytt'],
     'Först ringer han banken och spärrar kortet, så att ingen annan kan använda det.', 'ほかの{人|ひと}が{使|つか}えないように、カードを{止|と}めます。'),
  ch('q4', 'inference', 'Var hade Simon tappat bort väskan?', ['På bussen', 'På jobbet', 'I affären', 'Hemma'],
     'Väskan låg kvar på bussen, och föraren har lämnat in den.', 'かばんはバスに{置|お}いたままで、{運転手|うんてんしゅ}が{届|とど}けてくれました。'),
  tf('q5', 'detail', 'Någon har satt upp en lapp om en katt.', True,
     'Någon efterlyser en grå katt som har sprungit bort.', '{誰|だれ}かが、いなくなった{灰色|はいいろ}の{猫|ねこ}を{探|さが}しています。'),
 ])
conv = ('Du har tappat bort något viktigt.',
 ['Vad gör du först när du har tappat bort något?', 'Har du tappat bort något på bussen eller tåget?', 'Vad gör du om du hittar något som någon annan har tappat?', 'Vart går man med upphittade saker i Japan?'])
v2(174, 'nar-nagot-har-forsvunnit', 'När något har försvunnit', '{物|もの}がなくなったとき',
   'Lär dig berätta att du har tappat bort något, fråga om det har hittats och göra det du behöver när kortet är borta.',
   '{物|もの}をなくしたことを{伝|つた}え、{見|み}つかったかどうかを{問|と}い{合|あ}わせ、カードがなくなったときに{必要|ひつよう}なことができるようになります。',
   'B1', reading, conv, tags=['vardag', 'problem', 'kollektivtrafik'])
