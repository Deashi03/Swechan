import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from gk import *
fix('s.överklaga.1', explanation={
    'sv': 'Att överklaga betyder att man tycker att ett beslut är fel och ber någon annan att titta på det igen. Man kan överklaga ett beslut från en domstol eller från en myndighet. Då ska man göra det inom en viss tid, ofta tre veckor.',
    'ja': '「överklaga」は、{決定|けってい}が{間違|まちが}っていると{思|おも}い、ほかの{機関|きかん}にもう{一度|いちど}{判断|はんだん}してもらうよう{求|もと}めることです。{裁判所|さいばんしょ}の{判決|はんけつ}や{役所|やくしょ}の{決定|けってい}に{対|たい}して{行|おこな}えます。{決|き}められた{期間|きかん}、たいてい3{週間|しゅうかん}{以内|いない}にしなければなりません。'})
fix('s.politik.2', examples=[
    {'sv': 'Det är inte företagets politik att sänka priserna för vissa kunder.', 'ja': '{一部|いちぶ}のお{客|きゃく}さんにだけ{値段|ねだん}を{下|さ}げることはしない、というのがその{会社|かいしゃ}の{方針|ほうしん}です。'}])
fix('s.kammare.1', defSv='Ett av de två stora rummen längst ner i hjärtat, som skickar ut blodet.',
    examples=[{'sv': 'Vänster kammare skickar ut blodet i kroppen.', 'ja': '{左心室|さしんしつ}が{血|ち}を{全身|ぜんしん}に{送|おく}り{出|だ}します。'},
              {'sv': 'Hjärtats kamrar drar ihop sig när hjärtat slår.', 'ja': '{心臓|しんぞう}が{打|う}つとき、{心室|しんしつ}が{縮|ちぢ}みます。'}])
fix('s.talman.1', defSv='Den person som har ansvar för arbetet i riksdagen och styr mötena i kammaren.',
    examples=[{'sv': 'Talmannen styr mötet i kammaren.', 'ja': '{国会議長|こっかいぎちょう}が{議場|ぎじょう}での{会議|かいぎ}を{進|すす}めます。'},
              {'sv': 'Riksdagen valde en ny talman.', 'ja': '{国会|こっかい}は{新|あたら}しい{議長|ぎちょう}を{選|えら}びました。'}],
    explanation={
    'sv': 'Talmannen väljs av riksdagsledamöterna och har ansvar för riksdagens arbete. Talmannen ska vara neutral och röstar inte. Efter ett val har talmannen en viktig roll, eftersom det är talmannen som föreslår vem som ska bli chef för den nya regeringen. Ordet används för både män och kvinnor.',
    'ja': '「talman」は{国会議員|こっかいぎいん}によって{選|えら}ばれ、{国会|こっかい}の{仕事|しごと}に{責任|せきにん}を{持|も}ちます。{中立|ちゅうりつ}の{立場|たちば}で、{投票|とうひょう}はしません。{選挙|せんきょ}の{後|あと}には、{新|あたら}しい{政府|せいふ}を{率|ひき}いる{人|ひと}を{提案|ていあん}するという{大切|たいせつ}な{役割|やくわり}があります。{男性|だんせい}にも{女性|じょせい}にも{使|つか}う{言葉|ことば}です。'})

reading = ('Riksdagen, regeringen och ombudsmannen', [
 'Politik handlar om hur ett land ska styras och vad gemensamma pengar ska användas till. I Sverige fattas de största besluten i riksdagen, landets parlament. Riksdagshuset ligger mitt i Stockholm.',
 'Riksdagen har 349 riksdagsledamöter. Folket väljer dem vart fjärde år, och de kommer från olika partier. Många länder har ett parlament med två kamrar, men Sveriges riksdag har bara en kammare. Där sitter alla riksdagsledamöter när de röstar, och talmannen styr mötena.',
 'Den viktigaste uppgiften för riksdagen är att stifta lagar. Riksdagen bestämmer också om skatter och om hur statens pengar ska användas. Regeringen styr landet varje dag och ser till att riksdagens beslut blir gjorda. Den lägger också fram förslag till nya lagar, men det är riksdagen som beslutar.',
 'Myndigheterna arbetar under regeringen. Men vad kan man göra om en myndighet har behandlat en fel? Ofta kan man överklaga beslutet. Då ber man en domstol att titta på det igen. Man kan också skriva till en ombudsman, som ska se till att myndigheterna följer lagen.',
 'Ordet ombudsman kommer från svenska. Riksdagen fick sin första ombudsman redan 1809, och i dag används ordet på många språk.'],
 [ch('q1', 'detail', 'Hur ofta väljer folket riksdagsledamöterna?', ['Vart fjärde år', 'Varje år', 'Vart annat år', 'Vart sjätte år'],
     'Folket väljer dem vart fjärde år, och de kommer från olika partier.', '{国民|こくみん}は4{年|ねん}ごとに{国会議員|こっかいぎいん}を{選|えら}びます。'),
  ch('q2', 'detail', 'Vem styr mötena i kammaren?', ['Talmannen', 'Regeringen', 'Ombudsmannen', 'Domstolen'],
     'Där sitter alla riksdagsledamöter när de röstar, och talmannen styr mötena.', '{議場|ぎじょう}での{会議|かいぎ}を{進|すす}めるのは{国会議長|こっかいぎちょう}です。'),
  tf('q3', 'inference', 'Regeringen kan själv bestämma nya lagar.', False,
     'Den lägger också fram förslag till nya lagar, men det är riksdagen som beslutar.', '{政府|せいふ}は{法律|ほうりつ}の{案|あん}を{出|だ}しますが、{決|き}めるのは{国会|こっかい}です。'),
  ch('q4', 'usage', 'Vad gör man när man överklagar ett beslut?', ['Man ber en domstol att titta på beslutet igen', 'Man röstar om beslutet i kammaren', 'Man skriver ett nytt beslut själv', 'Man betalar för beslutet'],
     'Då ber man en domstol att titta på det igen.', '{裁判所|さいばんしょ}に、その{決定|けってい}をもう{一度|いちど}{見|み}てもらうよう{頼|たの}みます。'),
  tf('q5', 'detail', 'Ordet ombudsman kommer från svenska.', True,
     'Ordet ombudsman kommer från svenska.', '「ombudsman」はスウェーデン{語|ご}から{来|き}た{言葉|ことば}です。')])
conv = ('Ni jämför hur länder styrs.',
 ['Hur många kammare har parlamentet i Japan, och vad gör de?', 'Vad skulle du vilja fråga en riksdagsledamot om?',
  'Har du någon gång velat överklaga ett beslut? Vad hände?', 'Finns det något som liknar en ombudsman i Japan?'])
gk(148, 'riksdag-och-regering', 'Riksdag och regering', '{国会|こっかい}と{政府|せいふ}',
   'Lär dig förklara vad riksdagen och regeringen gör i Sverige, och vad man kan göra om en myndighet har fattat fel beslut.',
   'スウェーデンの{国会|こっかい}と{政府|せいふ}がそれぞれ{何|なに}をするのか、そして{役所|やくしょ}が{間違|まちが}った{決定|けってい}をしたときにどうすればよいのかを{説明|せつめい}できるようになります。',
   'B1', reading, conv, tags=['politik', 'riksdag', 'demokrati'],
   factSources=[('Riksdagen består av en kammare med 349 ledamöter som väljs vart fjärde år.', 'Regeringsformen 3 kap. 1–3 §§ (riksdagen.se)', 'årligen'),
                ('Riksdagen stiftar lag och beslutar om skatt och om hur statens medel ska användas.', 'Regeringsformen 1 kap. 4 § (riksdagen.se)', 'årligen'),
                ('Riksdagen fick sin första justitieombudsman 1809.', 'Riksdagens ombudsmän, JO: Historik (jo.se)', 'aldrig')])
