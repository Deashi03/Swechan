import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
fix('s.landström.1', examples=[
 {'sv': 'Färjan får landström när den ligger vid kajen.', 'ja': 'フェリーは{岸壁|がんぺき}に{着|つ}いている{間|あいだ}、{陸上電力|りくじょうでんりょく}を{受|う}けます。'},
 {'sv': 'Hamnen ska bygga landström för de stora färjorna.', 'ja': '{港|みなと}は{大|おお}きなフェリーのために{陸上電力|りくじょうでんりょく}の{設備|せつび}を{造|つく}る{予定|よてい}です。'}],
 explanation={
 'sv': 'Ett fartyg behöver el även när det ligger stilla i hamnen. Utan landström måste det köra sina hjälpmotorer, som bullrar och släpper ut avgaser mitt i staden. Med landström drar man en tjock kabel från kajen till fartyget och stänger av motorerna. Allt fler hamnar erbjuder landström till färjor och andra stora fartyg.',
 'ja': '{船|ふね}は{港|みなと}に{止|と}まっているときも{電気|でんき}が{必要|ひつよう}です。{陸上電力|りくじょうでんりょく}がなければ{補機|ほき}を{動|うご}かさなければならず、{町|まち}の{真|ま}ん{中|なか}で{騒音|そうおん}や{排|はい}ガスが{出|で}ます。{陸上電力|りくじょうでんりょく}を{使|つか}うときは、{岸壁|がんぺき}から{船|ふね}まで{太|ふと}いケーブルをつなぎ、エンジンを{止|と}めます。フェリーやほかの{大|おお}きな{船|ふね}に{陸上電力|りくじょうでんりょく}を{提供|ていきょう}する{港|みなと}は、どんどん{増|ふ}えています。'})
fix('s.bunkra.1', explanation={
 'sv': 'Att bunkra betyder att ett fartyg tankar. Det görs i hamnen, antingen från en tankbil på kajen eller från ett mindre fartyg som lägger sig bredvid och pumpar över bränslet. Ordet används nästan bara om fartyg; om bilar säger man tanka.',
 'ja': '「bunkra」は、{船|ふね}が{燃料|ねんりょう}を{入|い}れることです。{港|みなと}で、{岸壁|がんぺき}のタンクローリーから、または{横|よこ}に{来|き}た{小|ちい}さな{船|ふね}からポンプで{燃料|ねんりょう}を{移|うつ}して{行|おこな}います。この{言葉|ことば}はほとんど{船|ふね}にだけ{使|つか}い、{車|くるま}の{場合|ばあい}は「tanka」と{言|い}います。'})
fix('s.kölvatten.1', explanation={
 'sv': 'Kölvattnet är det vita spåret av skum som fartyget lämnar efter sig på vattnet. Ju fortare fartyget går, desto större blir vågorna. Snabba båtar måste ibland sakta ner nära stranden, så att kölvattnet inte skadar bryggor och båtar.',
 'ja': '{航跡|こうせき}は、{船|ふね}が{水|みず}の{上|うえ}に{残|のこ}していく{白|しろ}い{泡|あわ}の{跡|あと}です。{船|ふね}が{速|はや}いほど、{波|なみ}は{大|おお}きくなります。{速|はや}いボートは、{航跡|こうせき}の{波|なみ}で{桟橋|さんばし}やボートを{傷|いた}めないように、{岸|きし}の{近|ちか}くでは{速度|そくど}を{落|お}とさなければならないことがあります。'})
reading = ('Att styra ett stort fartyg', [
 'Ett fartyg drivs av en propeller längst bak. Motorn får propellern att snurra genom en propelleraxel, en lång axel som går genom skrovet. På stora fartyg kan den vara flera tiotals meter lång. Bakom propellern sitter rodret, som styr fartyget.',
 'På bryggan är det styrmannen som navigerar och leder arbetet, närmast under kaptenen. Vid ratten står rorsmannen. Rorsmannen bestämmer inte själv vart fartyget ska, utan följer order. När styrmannen säger ”tio grader styrbord” upprepar rorsmannen ordern och vrider ratten, och fartyget girar.',
 'Ett roder fungerar bara när fartyget har fart framåt. Bakom fartyget syns då ett långt, vitt kölvatten, spåret av vågor och skum som det lämnar efter sig. I hamnen går fartyget mycket långsamt, och då hjälper rodret inte mycket. Därför har många färjor en bogpropeller, en liten propeller i ett rör genom fören. Den kan skjuta fören åt sidan, så att fartyget kan lägga till vid kajen.',
 'Stora fartyg utan bogpropeller får hjälp av bogserbåtar. De är små men mycket starka och kan knuffa eller bogsera ett fartyg som är hundra gånger större än de själva. Bogserbåtar hjälper också fartyg vars motor har gått sönder.',
 'När fartyget ligger vid kajen ska det bunkra, alltså fylla på bränsle, inför nästa resa. Förr fick hjälpmotorerna gå hela tiden i hamnen för att ge el. I dag kan allt fler fartyg i stället koppla in landström, el från land, och stänga av motorerna. Då blir det tystare i hamnen, och luften i staden blir renare.'],
 [ch('q1', 'detail', 'Vad gör propelleraxeln?', ['Får propellern att snurra', 'Styr fartyget åt sidan', 'Ger el i hamnen', 'Drar andra fartyg'],
     'Motorn får propellern att snurra genom en propelleraxel, en lång axel som går genom skrovet.', 'エンジンはプロペラ{軸|じく}を{通|とお}してプロペラを{回|まわ}します。'),
  ch('q2', 'usage', 'Vem står vid ratten och följer order?', ['Rorsmannen', 'Styrmannen', 'Kaptenen', 'Bogserbåten'],
     'Vid ratten står rorsmannen.', '{舵輪|だりん}のところには{操舵手|そうだしゅ}が{立|た}っています。'),
  tf('q3', 'inference', 'Rodret hjälper mycket när fartyget nästan står still.', False,
     'Ett roder fungerar bara när fartyget har fart framåt.', '{舵|かじ}は、{船|ふね}が{前|まえ}に{進|すす}んでいるときにしか{効|き}きません。'),
  tf('q4', 'detail', 'En bogpropeller kan skjuta fören åt sidan.', True,
     'Den kan skjuta fören åt sidan, så att fartyget kan lägga till vid kajen.', 'バウスラスターは{船首|せんしゅ}を{横|よこ}に{動|うご}かすことができます。'),
  ch('q5', 'inference', 'Varför blir luften renare när fartyg använder landström?', ['Fartyget kan stänga av motorerna', 'Fartyget får mer bränsle', 'Fartyget går fortare', 'Bogserbåtarna behövs inte'],
     'I dag kan allt fler fartyg i stället koppla in landström, el från land, och stänga av motorerna.', '{陸上電力|りくじょうでんりょく}を{使|つか}えば、エンジンを{止|と}められるからです。')])
conv = ('Ni pratar om att resa med båt och om arbetet ombord.',
 ['Har du sett en bogserbåt arbeta i en hamn? Hur såg det ut?', 'Skulle du vilja arbeta som styrman eller rorsman? Varför?',
  'Vad tycker du om att stora fartyg ligger mitt i staden?', 'Hur reser man med båt i Japan?'])
fd(393, 'propellrar-och-roder', 'Propellrar och roder', 'プロペラと{舵|かじ}',
   'Lär dig förklara hur ett stort fartyg drivs och styrs, vem som gör vad på bryggan och hur fartyget får hjälp i hamnen.',
   '{大|おお}きな{船|ふね}がどのように{進|すす}み、{操縦|そうじゅう}されるか、ブリッジで{誰|だれ}が{何|なに}をするか、そして{港|みなと}で{船|ふね}がどんな{助|たす}けを{受|う}けるかを{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['sjöfart', 'teknik'])
