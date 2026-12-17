import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
fix('s.åklagare.1', explanation={
    'sv': 'Åklagaren leder ofta utredningen av svårare brott och bestämmer om den misstänkta personen ska ställas inför rätta. I rättegången berättar åklagaren vad den tilltalade ska ha gjort och visar bevisen. Åklagaren ska vara objektiv och också ta upp sådant som talar för den som är misstänkt.',
    'ja': '{検察官|けんさつかん}は、{重|おも}い{犯罪|はんざい}の{捜査|そうさ}を{指揮|しき}することが{多|おお}く、{容疑者|ようぎしゃ}を{裁判|さいばん}にかけるかどうかを{決|き}めます。{裁判|さいばん}では、{被告人|ひこくにん}が{何|なに}をしたとされるかを{説明|せつめい}し、{証拠|しょうこ}を{示|しめ}します。{検察官|けんさつかん}は{客観的|きゃっかんてき}でなければならず、{容疑者|ようぎしゃ}に{有利|ゆうり}なことも{取|と}り{上|あ}げます。'})
fix('s.försvarsadvokat.1', examples=[
    {'sv': 'Den misstänkta mannen fick träffa sin försvarsadvokat i häktet.', 'ja': '{容疑者|ようぎしゃ}の{男|おとこ}は{拘置所|こうちしょ}で{自分|じぶん}の{弁護人|べんごにん}に{会|あ}うことができました。'},
    {'sv': 'Enligt hennes försvarsadvokat kommer domen att överklagas.', 'ja': '{彼女|かのじょ}の{弁護人|べんごにん}によれば、{判決|はんけつ}は{控訴|こうそ}される{見込|みこ}みです。'}],
    explanation={'sv': 'En försvarsadvokat arbetar för den som är misstänkt. Advokaten ska se till att personens rättigheter respekteras och lyfta fram allt som talar för personen. Ibland är det domstolen som har utsett advokaten.',
                 'ja': '「försvarsadvokat」は、{容疑者|ようぎしゃ}のために{働|はたら}く{弁護士|べんごし}です。その{人|ひと}の{権利|けんり}が{守|まも}られるようにし、その{人|ひと}に{有利|ゆうり}なことをすべて{示|しめ}します。{裁判所|さいばんしょ}が{弁護士|べんごし}を{選|えら}ぶこともあります。'})
fix('s.offentlig-försvarare.1', examples=[
    {'sv': 'Den misstänkta kvinnan fick en offentlig försvarare direkt.', 'ja': '{容疑者|ようぎしゃ}の{女性|じょせい}にはすぐに{国選弁護人|こくせんべんごにん}がつきました。'},
    {'sv': 'Han bad att få en viss advokat som offentlig försvarare.', 'ja': '{彼|かれ}は、ある{特定|とくてい}の{弁護士|べんごし}を{国選弁護人|こくせんべんごにん}にしてほしいと{頼|たの}みました。'}])
reading = ('Rollerna i rättssalen', [
 'I en rättegång i ett brottmål har flera personer olika roller. Åklagaren är en jurist som arbetar för staten. Hen berättar vad den tilltalade ska ha gjort och visar bevisen. Åklagaren ska vara objektiv, vilket betyder att hen också ska ta upp sådant som talar för den som är misstänkt.',
 'På andra sidan sitter den misstänkta personen och hens försvarsadvokat. Försvarsadvokaten arbetar för sin klient och ska lyfta fram allt som talar för hen. Den som är misstänkt för ett allvarligt brott eller sitter häktad har rätt till en offentlig försvarare. Det är domstolen som förordnar advokaten, men den misstänkta personen får ofta själv välja vem hen vill ha.',
 'Många försvarsadvokater arbetar på en advokatbyrå. Bara den som är medlem i en särskild förening för advokater får kalla sig advokat. Andra jurister kan också ge råd, men de får inte använda det ordet om sig själva.',
 'De som dömer sitter framme vid ett bord. I tingsrätten är det oftast en domare och tre nämndemän. Nämndemännen är lekmän, alltså inte jurister, men de röstar på samma sätt som domaren. Tanken är att vanliga människors syn på rätt och fel ska finnas med när domstolen dömer.',
 'Ingen som dömer får vara jävig. Om en domare eller en nämndeman till exempel är släkt med någon i målet får hen inte vara med, eftersom man då inte kan lita på att hen dömer rättvist.'],
 [ch('q1', 'detail', 'Vem förordnar en offentlig försvarare?', ['Domstolen', 'Åklagaren', 'Polisen', 'Advokatbyrån'],
     'Det är domstolen som förordnar advokaten, men den misstänkta personen får ofta själv välja vem hen vill ha.', '{国選弁護人|こくせんべんごにん}を{選任|せんにん}するのは{裁判所|さいばんしょ}です。'),
  tf('q2', 'inference', 'Åklagaren ska bara ta upp sådant som talar emot den misstänkta personen.', False,
     'Åklagaren ska vara objektiv, vilket betyder att hen också ska ta upp sådant som talar för den som är misstänkt.', '{検察官|けんさつかん}は{客観的|きゃっかんてき}でなければならず、{容疑者|ようぎしゃ}に{有利|ゆうり}なことも{取|と}り{上|あ}げます。'),
  ch('q3', 'usage', 'Vilket ord passar? En person som inte är jurist men ändå dömer i tingsrätten är en …', ['lekman', 'klient', 'åklagare', 'advokat'],
     'Nämndemännen är lekmän, alltså inte jurister, men de röstar på samma sätt som domaren.', '{参審員|さんしんいん}は{法律家|ほうりつか}ではない「lekman（{素人|しろうと}）」です。'),
  ch('q4', 'detail', 'Hur många nämndemän dömer oftast i tingsrätten?', ['Tre', 'En', 'Fem', 'Tio'],
     'I tingsrätten är det oftast en domare och tre nämndemän.', '{地方裁判所|ちほうさいばんしょ}では、ふつう{裁判官|さいばんかん}{一人|ひとり}と{参審員|さんしんいん}{三人|さんにん}が{裁判|さいばん}をします。'),
  tf('q5', 'inference', 'En domare som är släkt med den tilltalade får inte döma i målet.', True,
     'Om en domare eller en nämndeman till exempel är släkt med någon i målet får hen inte vara med, eftersom man då inte kan lita på att hen dömer rättvist.', '{関係者|かんけいしゃ}と{親戚|しんせき}である{裁判官|さいばんかん}は、{公正|こうせい}に{判断|はんだん}できるか{疑|うたが}われるので、その{裁判|さいばん}に{加|くわ}われません。')])
conv = ('Ni pratar om de olika rollerna i en rättegång.',
 ['Vilken roll i rättssalen skulle du helst vilja ha, och varför?', 'Varför tror du att lekmän är med och dömer?',
  'Japan har också vanliga medborgare som dömer i vissa mål. Vad vet du om det?', 'Varför är det viktigt att alla misstänkta får en försvarsadvokat?'])
fd(91, 'aklagare-och-forsvarare', 'Åklagare och försvarare', '{検察官|けんさつかん}と{弁護人|べんごにん}',
   'Lär dig förklara vilka roller åklagaren, försvarsadvokaten och nämndemännen har i en rättegång och varför ingen som dömer får vara jävig.',
   '{裁判|さいばん}で{検察官|けんさつかん}、{弁護人|べんごにん}、{参審員|さんしんいん}がそれぞれどんな{役割|やくわり}を{持|も}つか、そしてなぜ{裁|さば}く{人|ひと}に{利害関係|りがいかんけい}があってはいけないのかを{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['juridik', 'domstol'])
