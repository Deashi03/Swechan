import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v3 import *
fix('s.vaccinationsprogram.1', explanation={
    'sv': 'Det svenska vaccinationsprogrammet bestämmer vilka vaccin alla barn i Sverige erbjuds, till exempel mot mässling och stelkramp. Små barn får vaccinen på barnavårdscentralen, och äldre barn får dem av skolsköterskan. Det är frivilligt och gratis, men nästan alla föräldrar tackar ja.',
    'ja': 'スウェーデンの{予防接種|よぼうせっしゅ}プログラムは、はしかや{破傷風|はしょうふう}など、スウェーデンのすべての{子|こ}どもにどのワクチンを{提供|ていきょう}するかを{決|き}めています。{小|ちい}さな{子|こ}どもは{子|こ}ども{保健|ほけん}センターで、{大|おお}きい{子|こ}どもは{学校|がっこう}の{看護師|かんごし}から{接種|せっしゅ}を{受|う}けます。{任意|にんい}で{無料|むりょう}ですが、ほとんどすべての{親|おや}が{受|う}けさせます。'})
fix('s.påfyllnadsdos.1', explanation={
    'sv': 'En påfyllnadsdos är en vaccindos man tar en tid efter de första doserna, för att fylla på skyddet. Skyddet från vissa vaccin blir svagare med åren. Det gäller till exempel stelkramp.',
    'ja': '「påfyllnadsdos」は、{最初|さいしょ}の{接種|せっしゅ}からしばらくたってから、{予防効果|よぼうこうか}を{補|おぎな}うために{受|う}けるワクチンです。ワクチンによっては、{年|とし}とともに{効果|こうか}が{弱|よわ}くなるものがあります。たとえば{破傷風|はしょうふう}がそうです。'})
fix('s.TBE.1', synonyms=[{'senseId': 's.borrelia.1', 'relation': 'related'}], explanation={
    'sv': 'TBE är en virussjukdom som sprids av fästingar, framför allt i delar av Sverige vid kusten och runt stora sjöar. Den kan ge feber och en farlig inflammation i hjärnan. Det finns ingen medicin som tar bort viruset, men det finns ett vaccin. Det ingår inte i det vanliga programmet, så man får betala själv i många regioner.',
    'ja': 'TBEはダニが{広|ひろ}げるウイルスの{病気|びょうき}で、おもにスウェーデンの{海岸|かいがん}{沿|ぞ}いや{大|おお}きな{湖|みずうみ}のまわりで{見|み}られます。{熱|ねつ}が{出|で}たり、{危険|きけん}な{脳|のう}の{炎症|えんしょう}を{起|お}こしたりすることがあります。ウイルスをなくす{薬|くすり}はありませんが、ワクチンはあります。ふつうの{予防接種|よぼうせっしゅ}プログラムには{含|ふく}まれていないので、{多|おお}くの{地域|ちいき}では{自分|じぶん}で{費用|ひよう}を{払|はら}います。'})
reading = ('Hiroshi och sprutorna', [
 'Hiroshi är spruträdd. Redan när han ser en nål blir han blek. Men den här våren behöver han flera sprutor.',
 'Först ska hans dotter Saki få vaccin. Hon är fem år, och enligt det svenska vaccinationsprogrammet är det dags för en ny dos. Hiroshi följer med till barnavårdscentralen. Sjuksköterskan ska ge en spruta i armen. Saki är inte alls lika rädd som pappa. – Det kändes bara lite, säger hon efteråt.',
 'Sedan är det Hiroshis tur. Familjen har köpt ett sommarhus i Stockholms skärgård, där det finns många fästingar. – Ni bör vaccinera er mot TBE, säger sköterskan. Det behövs tre doser första året. Hiroshi får också en påfyllnadsdos mot stelkramp, eftersom det var länge sedan han fick den.',
 'Hiroshi sitter stilla och tittar bort. Han tänker på sin kollega som har diabetes och måste injicera insulin flera gånger om dagen. Hon tar en injektion varje dag, så då klarar han en. Vaccinationen tar bara en minut. – Det var inte så farligt, säger han och ler lite.',
 'På kvällen berättar han för Saki om när han var liten i Japan. Han var sjuk och låg på sjukhuset och fick dropp i flera dagar. – Sedan dess tycker jag inte om nålar, säger han. Saki klappar honom på armen. – Men nu var du modig, pappa.',
 ], [
  ch('q1', 'detail', 'Hur reagerar Hiroshi när han ser en nål?', ['Han blir blek.', 'Han skrattar.', 'Han blir arg.', 'Han somnar.'],
     'Redan när han ser en nål blir han blek.', '{針|はり}を{見|み}ただけで{顔|かお}が{青|あお}ざめます。'),
  tf('q2', 'detail', 'Saki är mer rädd än sin pappa.', False,
     'Saki är inte alls lika rädd som pappa.', 'サキはお{父|とう}さんほど{怖|こわ}がっていません。'),
  ch('q3', 'usage', 'Varför ska familjen vaccinera sig mot TBE?', ['De har ett sommarhus där det finns många fästingar.', 'De ska resa till Japan.', 'Saki har varit sjuk.', 'Det ingår i skolans program.'],
     'Familjen har köpt ett sommarhus i Stockholms skärgård, där det finns många fästingar.', '{別荘|べっそう}のある{群島|ぐんとう}にはダニが{多|おお}いからです。'),
  tf('q4', 'inference', 'Hiroshis skydd mot stelkramp hade blivit svagt.', True,
     'Hiroshi får också en påfyllnadsdos mot stelkramp, eftersom det var länge sedan han fick den.', '{前|まえ}の{接種|せっしゅ}からずいぶんたったので、{追加接種|ついかせっしゅ}が{必要|ひつよう}でした。'),
  ch('q5', 'detail', 'Vad hände när Hiroshi var liten?', ['Han fick dropp på sjukhuset i flera dagar.', 'Han flyttade till Sverige.', 'Han blev biten av en fästing.', 'Han arbetade på ett sjukhus.'],
     'Han var sjuk och låg på sjukhuset och fick dropp i flera dagar.', '{病気|びょうき}で{入院|にゅういん}し、{何日|なんにち}も{点滴|てんてき}を{受|う}けました。'),
 ])
conv = ('Ni pratar om vaccin och sprutor.',
 ['Är du spruträdd? Vad gör du för att det ska kännas bättre?', 'Vilka vaccin har du fått som vuxen?', 'Har du vaccinerat dig mot TBE?', 'Hur ser vaccinationsprogrammet ut för barn i Japan?'])
v3(264, 'vaccination-och-injektion', 'Vaccination och injektion', '{予防接種|よぼうせっしゅ}と{注射|ちゅうしゃ}',
   'Lär dig prata om vaccin och sprutor, förstå hur barn och vuxna vaccineras i Sverige och berätta om att vara rädd för nålar.',
   'ワクチンや{注射|ちゅうしゃ}について{話|はな}し、スウェーデンで{子|こ}どもや{大人|おとな}がどのように{予防接種|よぼうせっしゅ}を{受|う}けるかを{理解|りかい}し、{針|はり}が{怖|こわ}いことについて{話|はな}せるようになります。',
   'B1', reading, conv, tags=['hälsa', 'vaccin', 'vård'])
