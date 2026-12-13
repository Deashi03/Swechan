import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fo import *
fix('s.förvaltningsrätt.1', defSv='En domstol som tar ställning när personer och myndigheter, till exempel kommuner, inte är överens.',
    defJa='{個人|こじん}と{自治体|じちたい}などの{役所|やくしょ}の{意見|いけん}が{合|あ}わないときに{判断|はんだん}する{裁判所|さいばんしょ}。')
fix('s.folkrätt.1', examples=[
    {'sv': 'Ett land som skriver under ett fördrag måste följa det enligt folkrätten.', 'ja': '{条約|じょうやく}に{署名|しょめい}した{国|くに}は、{国際法|こくさいほう}によりそれを{守|まも}らなければなりません。'},
    {'sv': 'Kriget var ett brott mot folkrätten.', 'ja': 'その{戦争|せんそう}は{国際法|こくさいほう}{違反|いはん}でした。'}])
fix('s.brott.2', examples=[
    {'sv': 'Efter brottet ser man i mikroskopet var materialet gick sönder.', 'ja': '{破断|はだん}のあと、{材料|ざいりょう}がどこで{壊|こわ}れたかが{顕微鏡|けんびきょう}で{見|み}えます。'},
    {'sv': 'Ett rörbrott i källaren gjorde golvet blött.', 'ja': '{地下室|ちかしつ}で{管|くだ}が{破裂|はれつ}して、{床|ゆか}がぬれました。'}])
reading = ('En karta över juridiken', [
 'Juridiken kan delas in i offentlig rätt och privaträtt. Skillnaden syns i rättsförhållandet, alltså förhållandet mellan två parter där lagen ger dem rättigheter och skyldigheter mot varandra. I privaträtten är parterna jämbördiga. En köpare och en säljare har lika mycket makt, och ingen kan bestämma över den andra.',
 'I den offentliga rätten är det allmänna däremot överordnat. Staten eller kommunen kan fatta beslut som människor måste följa. Den offentliga rätten har flera delar. Statsrätten handlar om hur staten styrs, till exempel om grundlagarna, riksdagen och regeringen. Förvaltningsrätten handlar om myndigheternas arbete och beslut, till exempel när kommunen säger nej till att någon får bygga ett hus.',
 'Straffrätten är också en del av den offentliga rätten. Den säger vad som är ett brott och vilka straff som kan följa. Ett brott är en handling som är förbjuden i lag och som man kan få straff för. Den som begår ett brott straffas av staten, inte av den som har drabbats.',
 'Processrätten handlar inte om vem som har rätt, utan om hur domstolen ska arbeta för att komma fram till det. Den säger till exempel i vilken ordning parterna får tala och hur man kan överklaga.',
 'Till sist finns folkrätten, som gäller mellan länder. Den bygger på avtal mellan stater och på regler om till exempel krig och mänskliga rättigheter. Här finns ingen stat som är överordnad de andra, och därför är det ofta svårt att få länder att följa reglerna.'],
 [ch('q1', 'detail', 'Vad handlar statsrätten om?', ['Hur staten styrs', 'Myndigheternas beslut', 'Brott och straff', 'Regler mellan länder'],
     'Statsrätten handlar om hur staten styrs, till exempel om grundlagarna, riksdagen och regeringen.', '{国法|こくほう}は、{憲法|けんぽう}、{国会|こっかい}、{政府|せいふ}など、{国|くに}の{治|おさ}め{方|かた}を{扱|あつか}います。'),
  tf('q2', 'detail', 'I privaträtten kan säljaren bestämma över köparen.', False,
     'I privaträtten är parterna jämbördiga.', '{私法|しほう}では{当事者|とうじしゃ}は{対等|たいとう}なので、どちらも{相手|あいて}について{決|き}めることはできません。'),
  ch('q3', 'usage', 'Vilket ord passar? Han hade aldrig … något brott förut.', ['begått', 'straffat', 'styrt', 'överklagat'],
     'Den som begår ett brott straffas av staten, inte av den som har drabbats.', '「{犯罪|はんざい}を{犯|おか}す」は「begå ett brott」と{言|い}います。'),
  tf('q4', 'inference', 'Straffrätten hör till den offentliga rätten, eftersom det är staten som straffar.', True,
     'Den som begår ett brott straffas av staten, inte av den som har drabbats.', '{罰|ばっ}するのは{被害者|ひがいしゃ}ではなく{国|くに}なので、{刑法|けいほう}は{公法|こうほう}の{一部|いちぶ}です。'),
  ch('q5', 'inference', 'Varför är det ofta svårt att få länder att följa folkrätten?', ['Ingen stat är överordnad de andra', 'Folkrätten har inga regler om krig', 'Det finns ingen processrätt', 'Länderna följer bara statsrätten'],
     'Här finns ingen stat som är överordnad de andra, och därför är det ofta svårt att få länder att följa reglerna.', '{国際法|こくさいほう}では、ほかの{国|くに}の{上|うえ}に{立|た}つ{国|くに}がないので、{規則|きそく}を{守|まも}らせるのが{難|むずか}しいのです。')])
conv = ('Ni pratar om vilka delar av juridiken ni har hört talas om.',
 ['Vilket rättsområde tror du är mest intressant att studera? Varför?', 'Är det viktigt att parterna är jämbördiga i ett avtal? Ge ett exempel.',
  'Varför tror du att straffrätten hör till den offentliga rätten?', 'Hur kan världen få länder att följa folkrätten?'])
fo(70, 'rattens-olika-omraden', 'Rättens olika områden', '{法|ほう}のさまざまな{分野|ぶんや}',
   'Lär dig beskriva de viktigaste delarna av juridiken och förklara vem som har makt över vem i varje del.',
   '{法律|ほうりつ}の{主|おも}な{分野|ぶんや}を{説明|せつめい}し、それぞれの{分野|ぶんや}でだれがだれに{対|たい}して{力|ちから}をもつかを{説明|せつめい}できるようになります。',
   'C1', reading, conv, tags=['juridik'])
