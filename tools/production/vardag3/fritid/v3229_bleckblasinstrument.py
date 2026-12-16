import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v3 import *
fix('s.fanfar.1', defSv='En kort, stark och glad melodi som spelas av trumpeter, till exempel när något viktigt ska börja.',
    defJa='{何|なに}か{大切|たいせつ}なことが{始|はじ}まるときなどに、トランペットで{演奏|えんそう}する{短|みじか}くて{力強|ちからづよ}い、{明|あか}るい{曲|きょく}。')
reading = ('En dag med musikkåren', [
 'Den sjätte juni går Kenji och hans kollega Lisa till Skansen för att fira nationaldagen. Redan vid entrén hör de en fanfar. Det är en musikkår i blå uniformer som marscherar förbi.',
 'Kenji ser trumpeter, tromboner, valthorn och två stora tubor. Allt glänser av mässing. – Bleckblåsinstrument är tunga, säger Lisa. Hennes pappa spelade trumpet i en blåsorkester i trettio år.',
 'Efter musiken får publiken titta närmare på instrumenten. En trumpetare visar hur ventilerna fungerar. – När jag trycker ner en ventil går luften en längre väg, och tonen blir lägre, förklarar hon. Den som spelar trombon har inga ventiler. Han drar i stället röret fram och tillbaka.',
 'Sedan sätter trumpetaren en sordin i trumpeten. Den dämpar ljudet, som blir mjukt och lite hest. Kenji tycker att det låter som jazz.',
 'På vägen hem går de förbi en gammal gård från Dalarna. Där blåser en kvinna i ett långt horn av trä. – Förr kallade man på korna så, säger Lisa.'],
 [ch('q1', 'detail', 'Vad hör Kenji och Lisa redan vid entrén?', ['En fanfar', 'En kör', 'En radio', 'Ett horn av trä'],
     'Redan vid entrén hör de en fanfar.', '{入|い}り{口|ぐち}でもうファンファーレが{聞|き}こえます。'),
  ch('q2', 'detail', 'Vad händer när trumpetaren trycker ner en ventil?', ['Luften går en längre väg och tonen blir lägre', 'Tonen blir högre', 'Ljudet blir svagare', 'Trumpeten slutar låta'],
     '– När jag trycker ner en ventil går luften en längre väg, och tonen blir lägre, förklarar hon.', '{息|いき}が{長|なが}い{道|みち}を{通|とお}り、{音|おと}が{低|ひく}くなります。'),
  ch('q3', 'usage', 'Vad gör en sordin med ljudet?', ['Den gör det svagare och mjukare', 'Den gör det starkare', 'Den gör tonen högre', 'Den gör att man kan spela två toner'],
     'Den dämpar ljudet, som blir mjukt och lite hest.', 'ミュートは{音|おと}を{弱|よわ}め、やわらかく{少|すこ}しかすれた{音|おと}にします。'),
  tf('q4', 'detail', 'Trombonen har tre ventiler.', False,
     'Den som spelar trombon har inga ventiler.', 'トロンボーンにはバルブがなく、{管|くだ}を{前後|ぜんご}に{動|うご}かします。'),
  tf('q5', 'inference', 'Lisas pappa har spelat ett bleckblåsinstrument.', True,
     'Hennes pappa spelade trumpet i en blåsorkester i trettio år.', 'リサのお{父|とう}さんは{吹奏楽団|すいそうがくだん}でトランペットを{吹|ふ}いていました。')])
conv = ('Ni pratar om bleckblåsinstrument, musikkårer och blåsorkestrar.',
 ['Har du spelat i en blåsorkester, till exempel i skolan?', 'Var har du hört en musikkår spela?',
  'Vilket bleckblåsinstrument tycker du låter bäst?', 'Vid vilka tillfällen spelar man fanfarer i Japan?'])
v3(229, 'bleckblasinstrument', 'Bleckblåsinstrument', '{金管楽器|きんかんがっき}',
   'Lär dig prata om trumpeter och andra bleckblåsinstrument: vad de heter, hur tonen ändras och var man hör dem, från musikkåren på nationaldagen till blåsorkestern i skolan.',
   'トランペットなどの{金管楽器|きんかんがっき}について、{楽器|がっき}の{名前|なまえ}、{音|おと}の{高|たか}さの{変|か}え{方|かた}、そして{建国記念日|けんこくきねんび}の{音楽隊|おんがくたい}から{学校|がっこう}の{吹奏楽部|すいそうがくぶ}まで、どこで{聞|き}けるかを{話|はな}せるようになります。',
   'B1', reading, conv, tags=['musik', 'instrument', 'kultur'])
