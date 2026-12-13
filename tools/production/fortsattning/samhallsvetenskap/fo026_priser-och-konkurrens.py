import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fo import *
fix('s.konkurrens.2', examples=[{'sv': 'Det är hård konkurrens om platserna på utbildningen till läkare.', 'ja': '{医師|いし}になるための{教育|きょういく}の{席|せき}をめぐって、{激|はげ}しい{競争|きょうそう}があります。'}])
reading = ('När företag vill ha samma kunder', [
 'När flera företag säljer samma sorts varor blir det konkurrens. Varje företag vill ha kunderna, och därför försöker det vara bättre eller billigare än sina konkurrenter. Tänk dig en liten stad med en enda matbutik. Butiken kan ta höga priser, eftersom kunderna inte har något annat ställe att handla på.',
 'Om en ny butik öppnar bredvid börjar de två butikerna konkurrera. Den nya butiken kanske säljer mat till lågpris för att få kunder. Då måste den gamla butiken sänka sina priser eller erbjuda något annat, till exempel bättre kvalitet. Ett företag som klarar sig bra mot andra kallas konkurrenskraftigt.',
 'För konsumenterna är konkurrens oftast bra. Den ger lägre priser och valfrihet, alltså möjlighet att själv välja var man handlar. Många gör en prisjämförelse på nätet innan de köper något dyrt. Ibland är prisskillnaden mellan två butiker flera hundra kronor för samma vara.',
 'I en planekonomi fungerar det på ett annat sätt. Där bestämmer staten vad som ska tillverkas och vad det ska kosta, och företagen konkurrerar inte med varandra. Ett vanligt problem är att det blir brist på varor som många vill ha. Så var det till exempel i Sovjetunionen, där människor ofta fick stå i långa köer.',
 'Brist kan också uppstå i en marknadsekonomi, om många blir rädda att en vara ska ta slut. Då börjar de hamstra, alltså köpa mycket mer än de behöver. Hyllorna blir tomma, fast det egentligen hade räckt till alla.'],
 [ch('q1', 'detail', 'Varför kan en ensam butik i en liten stad ta höga priser?', ['Kunderna har inget annat ställe att handla på', 'Staten bestämmer priserna', 'Butiken säljer till lågpris', 'Kunderna hamstrar mat'],
     'Butiken kan ta höga priser, eftersom kunderna inte har något annat ställe att handla på.', '{客|きゃく}にはほかに{買|か}い{物|もの}をする{場所|ばしょ}がないので、{店|みせ}は{高|たか}い{値段|ねだん}をつけられます。'),
  tf('q2', 'detail', 'I en planekonomi konkurrerar företagen hårt med varandra.', False,
     'Där bestämmer staten vad som ska tillverkas och vad det ska kosta, och företagen konkurrerar inte med varandra.', '{計画経済|けいかくけいざい}では{国|くに}が{生産|せいさん}と{値段|ねだん}を{決|き}めるので、{企業|きぎょう}どうしは{競争|きょうそう}しません。'),
  ch('q3', 'usage', 'Vilket ord passar? Innan jag köper en ny dator gör jag en …', ['prisjämförelse', 'planekonomi', 'konkurrent', 'valfrihet'],
     'Många gör en prisjämförelse på nätet innan de köper något dyrt.', '{高|たか}いものを{買|か}う{前|まえ}には、「prisjämförelse（{価格比較|かかくひかく}）」をします。'),
  tf('q4', 'inference', 'När människor hamstrar kan butiken bli tom, fast det finns nog för alla.', True,
     'Hyllorna blir tomma, fast det egentligen hade räckt till alla.', '{本当|ほんとう}は{全員|ぜんいん}に{足|た}りる{量|りょう}があったのに、{買|か}いだめで{棚|たな}が{空|から}になります。'),
  ch('q5', 'inference', 'Vad kan den gamla butiken göra när en konkurrent öppnar?', ['Sänka priserna eller ge bättre kvalitet', 'Höja priserna', 'Be staten bestämma priset', 'Hamstra varor'],
     'Då måste den gamla butiken sänka sina priser eller erbjuda något annat, till exempel bättre kvalitet.', '{古|ふる}い{店|みせ}は{値段|ねだん}を{下|さ}げるか、よりよい{品質|ひんしつ}など{別|べつ}のものを{提供|ていきょう}しなければなりません。')])
conv = ('Ni pratar om hur ni handlar och jämför priser.',
 ['Brukar du göra en prisjämförelse innan du köper något? Hur gör du?', 'Finns det en vara där konkurrensen är hård i Japan? Vilken?',
  'Är lågpris alltid bra för konsumenterna? Varför eller varför inte?', 'Har du sett människor hamstra något? Vad hände då?'])
fo(26, 'priser-och-konkurrens', 'Priser och konkurrens', '{価格|かかく}と{競争|きょうそう}',
   'Lär dig förklara hur konkurrens mellan företag påverkar priser och valfrihet, och vad som händer när staten bestämmer i stället.',
   '{企業|きぎょう}どうしの{競争|きょうそう}が{値段|ねだん}や{選択|せんたく}の{自由|じゆう}にどう{影響|えいきょう}するか、そして{国|くに}が{代|か}わりに{決|き}めるとどうなるかを{説明|せつめい}できるようになります。',
   'B1', reading, conv, tags=['ekonomi', 'marknad'])
