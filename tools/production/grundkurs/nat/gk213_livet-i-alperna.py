import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from gk import *
fix('s.alpin.1', explanation={
    'sv': 'Alpin betyder att något hör till höga berg, och ordet kommer från Alperna. Man talar om ett alpint landskap och alpina växter, och den som åker skidor nerför branta backar åker alpint. Ordet används också om höga berg i andra delar av världen.',
    'ja': '「alpin」は、{高|たか}い{山|やま}に{関係|かんけい}があるという{意味|いみ}で、アルプス（Alperna）から{来|き}た{言葉|ことば}です。「ett alpint landskap（{高山|こうざん}の{景色|けしき}）」「alpina växter（{高山植物|こうざんしょくぶつ}）」のように{使|つか}い、{急|きゅう}な{坂|さか}をスキーで{滑|すべ}り{降|お}りることを「åka alpint（アルペンスキーをする）」と{言|い}います。アルプス{以外|いがい}の{高|たか}い{山|やま}についても{使|つか}います。'})
fix('s.lavin.2', examples=[{'sv': 'Efter beslutet kom en lavin av arga brev.', 'ja': 'その{決定|けってい}のあと、{怒|おこ}った{手紙|てがみ}が{殺到|さっとう}しました。'}])
fix('s.linbana.1', defSv='Små vagnar som hänger i en tjock kabel och åker upp och ner för en sluttning.')
fix('s.bestiga.1',
    examples=[{'sv': 'Den förste som besteg väggen fick en belöning.', 'ja': '{最初|さいしょ}に{城壁|じょうへき}を{登|のぼ}りきった{者|もの}は{褒美|ほうび}をもらいました。'},
              {'sv': 'De besteg berget på tre dagar.', 'ja': '{彼|かれ}らは{三日|みっか}でその{山|やま}に{登|のぼ}りました。'}],
    explanation={'sv': 'Att bestiga något betyder att klättra upp till toppen, ofta av något stort som ett berg eller ett torn. Man bestiger ett berg, en topp eller en vägg. Ordet är lite formellt. Det används också bildligt: att bestiga tronen betyder att bli kung.',
                 'ja': '「bestiga」は、{山|やま}や{塔|とう}のような{大|おお}きなものの{頂上|ちょうじょう}まで{登|のぼ}ることです。{山|やま}や{頂上|ちょうじょう}、{壁|かべ}を「bestiga」します。{少|すこ}しかたい{言葉|ことば}です。たとえ{話|ばなし}でも{使|つか}い、「bestiga tronen（{王位|おうい}につく）」は{王|おう}になることを{意味|いみ}します。'},
    frame={'subject': 'Soldaten', 'complement': 'väggen'})
reading = ('Livet i bergen', [
 'Alperna är ett alpint landskap med höga berg, branta sluttningar och djupa dalar. Längst ner i dalarna finns åkrar och små städer. Högre upp på sluttningarna växer skog, men ovanför trädgränsen finns bara gräs, små blommor och sten. Högst upp ligger snö och is hela året.',
 'Förr levde människorna i bergsbyarna mest av sina djur. På sommaren tog man korna högt upp på bergen, där det fanns mycket gräs. På hösten gick man ner till dalen igen. Vintern var lång, och byarna kunde vara ensamma i flera månader.',
 'För att resa mellan dalarna fick man gå över ett pass, alltså ett lägre ställe mellan två berg. Många pass var stängda på vintern på grund av snön. I dag går långa tunnlar genom bergen, men många vägar över passen är fortfarande stängda på vintern.',
 'Nu för tiden kommer många turister till Alperna. På vintern blir många bergsbyar skidorter. Turisterna åker linbana upp på berget och skidor ner. På sommaren går de på stigar, och några vill bestiga de högsta topparna.',
 'Men bergen kan vara farliga. Efter mycket snö, eller när det plötsligt blir varmt, kan det gå en lavin. Därför finns det varningar för laviner, och man ska inte åka skidor utanför backarna när risken är stor.'],
 [ch('q1', 'detail', 'Vad växer ovanför trädgränsen?', ['Bara gräs och små blommor', 'Stora skogar', 'Åkrar', 'Ingenting alls'],
     'Högre upp på sluttningarna växer skog, men ovanför trädgränsen finns bara gräs, små blommor och sten.', '{森林限界|しんりんげんかい}より{上|うえ}には、{草|くさ}と{小|ちい}さな{花|はな}と{石|いし}しかありません。'),
  tf('q2', 'inference', 'Förr var det lätt att resa mellan dalarna på vintern.', False,
     'Många pass var stängda på vintern på grund av snön.', '{冬|ふゆ}は{雪|ゆき}で{多|おお}くの{峠|とうげ}が{閉|と}ざされていたので、{移動|いどう}は{大変|たいへん}でした。'),
  ch('q3', 'usage', 'Vilket ord passar? ”En liten by uppe i bergen kallas en …”', ['bergsby', 'skidort', 'linbana', 'lavin'],
     'Förr levde människorna i bergsbyarna mest av sina djur.', '{山|やま}の{中|なか}の{小|ちい}さな{村|むら}は「bergsby（{山村|さんそん}）」です。'),
  ch('q4', 'detail', 'Varför tog man korna högt upp på bergen på sommaren?', ['Där fanns det mycket gräs', 'Där var det varmare', 'Där fanns det inga turister', 'Där var det lättare att gå'],
     'På sommaren tog man korna högt upp på bergen, där det fanns mycket gräs.', '{山|やま}の{高|たか}いところには{草|くさ}がたくさんあったからです。'),
  tf('q5', 'inference', 'Risken för lavin kan vara stor när det plötsligt blir varmt.', True,
     'Efter mycket snö, eller när det plötsligt blir varmt, kan det gå en lavin.', '{急|きゅう}に{暖|あたた}かくなると、{雪崩|なだれ}が{起|お}こることがあります。')])
conv = ('Ni pratar om berg, vintersport och liv i bergen.',
 ['Har du varit i en skidort? Hur var det?', 'Skulle du vilja bo i en bergsby? Varför eller varför inte?',
  'Har du åkt linbana? Var det läskigt?', 'Vilket berg skulle du vilja bestiga, i Japan eller i Europa?'])
facts = [
 ('I Alperna förde man traditionellt korna till högt belägna betesmarker på sommaren och ner till dalen på hösten (transhumans, ”Alpabzug”).', 'Nationalencyklopedin, uppslagen ”Alperna” och ”transhumans”', 'aldrig'),
 ('Flera alpina passvägar, till exempel över Gotthardpasset och Grimselpasset, är stängda på vintern på grund av snö, medan järnvägs- och vägtunnlar håller trafiken igång.', 'Schweiziska vägverket (ASTRA), uppgifter om passvägar', 'årligen'),
 ('Laviner utlöses ofta efter kraftigt snöfall eller vid snabb uppvärmning; lavinvarningar ges i en femgradig europeisk skala.', 'European Avalanche Warning Services (EAWS); SLF Davos', 'aldrig'),
]
gk(213, 'livet-i-alperna', 'Livet i Alperna', 'アルプスの{暮|く}らし',
   'Lär dig beskriva ett alpint landskap och hur livet i bergen har förändrats, från bönder och kor till skidturister.',
   '{高山|こうざん}の{景色|けしき}を{説明|せつめい}し、{山|やま}の{暮|く}らしが、{牛|うし}を{飼|か}う{農民|のうみん}の{時代|じだい}からスキー{客|きゃく}の{時代|じだい}へとどう{変|か}わったかを{学|まな}びます。',
   'B1', reading, conv, tags=['natur', 'geografi', 'europa'], factSources=facts)
