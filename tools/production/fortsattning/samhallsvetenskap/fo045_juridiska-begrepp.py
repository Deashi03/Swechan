import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fo import *
fix('s.EU-rätt.1', defSv='De regler som gäller inom EU och som alla medlemsländer måste följa.',
    defJa='EUの{中|なか}で{適用|てきよう}され、すべての{加盟国|かめいこく}が{守|まも}らなければならない{規則|きそく}。',
    explanation={'sv': 'EU-rätt är de regler som EU har beslutat och som medlemsländerna måste följa. En del av reglerna gäller direkt i Sverige, medan andra först måste bli svensk lag. Om EU-rätten och en svensk lag säger olika saker, är det EU-rätten som gäller.',
                 'ja': '「EU-rätt（EU{法|ほう}）」は、EUが{決|き}めて{加盟国|かめいこく}が{守|まも}らなければならない{規則|きそく}です。スウェーデンでそのまま{適用|てきよう}される{規則|きそく}もあれば、まずスウェーデンの{法律|ほうりつ}にする{必要|ひつよう}がある{規則|きそく}もあります。EU{法|ほう}とスウェーデンの{法律|ほうりつ}の{内容|ないよう}が{違|ちが}うときは、EU{法|ほう}が{適用|てきよう}されます。'})
fix('s.rangordning.1', explanation={
    'sv': 'En rangordning visar vad som är högre och lägre, eller viktigare och mindre viktigt. Man kan göra en rangordning av rättskällor, regler, idrottare eller problem. Bland de svenska författningarna står grundlagarna högst, sedan kommer lagar, förordningar och föreskrifter.',
    'ja': '「rangordning」は、{何|なに}が{上|うえ}で{何|なに}が{下|した}か、{何|なに}がより{重要|じゅうよう}かを{示|しめ}す{順序|じゅんじょ}です。{法源|ほうげん}、{規則|きそく}、スポーツ{選手|せんしゅ}、{問題|もんだい}などに{順位|じゅんい}をつけることができます。スウェーデンの{法令|ほうれい}では、{憲法|けんぽう}がいちばん{上|うえ}で、そのあとに{法律|ほうりつ}、{政令|せいれい}、{官庁|かんちょう}の{規則|きそく}が{続|つづ}きます。'})
fix('s.rättssäkerhet.1', explanation={
    'sv': 'Rättssäkerhet betyder att man kan lita på systemet. Man ska kunna veta i förväg vad som är tillåtet, och lika fall ska behandlas lika. Den som polisen tror har gjort ett brott ska få veta varför och få försvara sig. Adjektivet är rättssäker, till exempel ett rättssäkert beslut.',
    'ja': '「rättssäkerhet」は、しくみを{信頼|しんらい}できることを{意味|いみ}します。{何|なに}が{許|ゆる}されるかを{前|まえ}もって{知|し}ることができ、{同|おな}じような{事件|じけん}は{同|おな}じように{扱|あつか}われるべきです。{警察|けいさつ}に{犯罪|はんざい}を{疑|うたが}われた{人|ひと}は{理由|りゆう}を{知|し}らされ、{自分|じぶん}を{弁護|べんご}できなければなりません。{形容詞|けいようし}は「rättssäker」で、「ett rättssäkert beslut（{法的|ほうてき}に{確|たし}かな{決定|けってい}）」のように{使|つか}います。'})
fix('s.legalitetsprincip.1', explanation={
    'sv': 'Legalitetsprincipen är en av de viktigaste rättsprinciperna. Den skyddar människor mot att staten bestämmer som den vill. Inom straffrätten betyder den att det inte finns något brott och inget straff utan en lag. För myndigheterna betyder den att de måste ha stöd i lag för sina beslut. Ordet används oftast i bestämd form: legalitetsprincipen.',
    'ja': '「legalitetsprincip」は、もっとも{重要|じゅうよう}な{法原則|ほうげんそく}の{一|ひと}つです。{国|くに}が{勝手|かって}に{物事|ものごと}を{決|き}めることから{人|ひと}びとを{守|まも}ります。{刑法|けいほう}では「{法律|ほうりつ}なければ{犯罪|はんざい}なし、{刑罰|けいばつ}なし」という{意味|いみ}で、{役所|やくしょ}にとっては、{決定|けってい}には{法律|ほうりつ}の{根拠|こんきょ}が{必要|ひつよう}だという{意味|いみ}です。たいてい「legalitetsprincipen」と{既知形|きちけい}で{使|つか}います。'})
reading = ('Grunderna i svensk rätt', [
 'Juridik är kunskap om lagar och om hur man använder dem. Den som har studerat juridik kallas jurist. Jurister arbetar till exempel som domare, på myndigheter eller på företag. För att förstå juridik måste man först förstå hur hela rättsordningen hänger ihop, alltså hela systemet av regler i ett land.',
 'Reglerna har en rangordning. Högst står grundlagarna. Sedan kommer de lagar som riksdagen beslutar, och efter dem de regler som regeringen och myndigheterna bestämmer. Om två regler säger olika saker gäller den som står högst. Sedan Sverige gick med i EU år 1995 gäller också EU-rätten. Om den säger något annat än en svensk lag, går EU-rätten före.',
 'Bakom lagarna finns rättsprinciper, alltså grundläggande tankar som lagar och domstolar bygger på. En av de viktigaste är legalitetsprincipen. Den betyder att man bara kan straffas för något som var förbjudet i lag när man gjorde det. En lag om straff får därför aldrig vara retroaktiv. Om något blir förbjudet i dag, kan ingen straffas för att ha gjort det förra året.',
 'Polisen, domstolarna och andra myndigheter som arbetar med brott kallas tillsammans rättsväsendet. Det är viktigt att människor kan lita på rättsväsendet. Därför talar man om rättssäkerhet: lagarna ska vara tydliga, och alla ska behandlas lika och rättvist. Den som anklagas för ett brott ska till exempel få veta varför och få försvara sig.'],
 [ch('q1', 'detail', 'Vad står högst i rangordningen?', ['Grundlagarna', 'Regeringens regler', 'Myndigheternas regler', 'Domstolarnas beslut'],
     'Högst står grundlagarna.', '{一番|いちばん}{上|うえ}にあるのは{憲法|けんぽう}です。'),
  tf('q2', 'detail', 'En svensk lag går alltid före EU-rätten.', False,
     'Om den säger något annat än en svensk lag, går EU-rätten före.', 'EU{法|ほう}とスウェーデンの{法律|ほうりつ}の{内容|ないよう}が{違|ちが}うときは、EU{法|ほう}が{優先|ゆうせん}します。'),
  ch('q3', 'usage', 'Vilket ord passar? Hon har läst juridik och arbetar nu som … på en bank.', ['jurist', 'juridik', 'rättsväsende', 'rättsprincip'],
     'Den som har studerat juridik kallas jurist.', '{法律|ほうりつ}を{学|まな}んだ{人|ひと}は「jurist（{法律家|ほうりつか}）」と{呼|よ}ばれます。'),
  tf('q4', 'inference', 'Om något blir förbjudet i dag kan man straffas för att man gjorde det förra året.', False,
     'Om något blir förbjudet i dag, kan ingen straffas för att ha gjort det förra året.', '{刑罰|けいばつ}の{法律|ほうりつ}はさかのぼって{適用|てきよう}されないので、{去年|きょねん}したことで{罰|ばっ}せられることはありません。'),
  ch('q5', 'inference', 'Varför är rättssäkerhet viktig, enligt texten?', ['För att människor ska kunna lita på rättsväsendet', 'För att domstolarna ska arbeta snabbare', 'För att EU-rätten ska gå före', 'För att fler ska läsa juridik'],
     'Det är viktigt att människor kan lita på rättsväsendet.', '{人|ひと}びとが{司法制度|しほうせいど}を{信頼|しんらい}できることが{大切|たいせつ}だからです。')])
conv = ('Ni jämför rättsordningen i Sverige och i Japan.',
 ['Vilka rättsprinciper tror du är viktigast i ett samhälle?', 'Vad gör en jurist i Japan, och är det ett populärt yrke?',
  'Vad kan hända med rättssäkerheten om lagarna inte är tydliga?', 'Kan du tänka dig något som borde gälla retroaktivt? Varför?'])
fo(45, 'juridiska-begrepp', 'Juridiska begrepp', '{法律|ほうりつ}の{基本概念|きほんがいねん}',
   'Lär dig förklara hur regler i ett land hänger ihop och vilka grundläggande tankar som skyddar människor mot orättvisa straff.',
   '{国|くに}の{決|き}まりがどのようにつながっているか、そして{不当|ふとう}な{罰|ばつ}から{人|ひと}びとを{守|まも}る{基本的|きほんてき}な{考|かんが}え{方|かた}を{説明|せつめい}できるようになります。',
   'C1', reading, conv, tags=['juridik', 'samhälle'])
