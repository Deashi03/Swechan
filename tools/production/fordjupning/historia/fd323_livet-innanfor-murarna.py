import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
reading = ('Människorna i borgen', [
 'En borg anlade man inte var som helst. Den skulle ligga på en strategisk plats, till exempel vid en flod, vid en gräns eller vid en knutpunkt där flera vägar möttes. Den som hade en borg där kunde kontrollera vem som reste förbi och ta betalt av köpmännen.',
 'Den som bestämde i borgen var borgherren. Han ägde eller styrde borgen och skulle försvara den om fienden kom. Under honom fanns många människor med olika uppgifter. Tjänarna lagade mat, städade och bar in vatten. En ung väpnare hjälpte en riddare med häst, vapen och rustning, och lärde sig samtidigt själv att slåss.',
 'Livet i borgen var ofta kallt och mörkt. Stenväggarna var tjocka, och fönstren var små. För att få ljus i gångar och trappor bar man en fackla. På väggarna i salen hängde stora bonader med bilder. De gjorde rummet finare, men de höll också kylan borta.',
 'Ibland bjöd borgherren in till gästabud. Då kom många gäster, och man åt och drack i flera timmar, ibland i flera dagar. Det fanns musik och underhållning. Ett gästabud var ett sätt att visa att man var rik och hade makt.',
 'En annan stor fest var tornerspelet. Två riddare red mot varandra i full fart och försökte stöta ner den andra från hästen med ett långt spjut av trä. Det var farligt, men alla i borgen kom för att titta. Samtidigt var det en övning inför krig.',
 ], [
  ch('q1', 'detail', 'Var ville man helst anlägga en borg?', ['På en strategisk plats, till exempel vid en knutpunkt', 'Långt från alla vägar', 'Mitt i en skog', 'På en plats utan vatten'],
     'Den skulle ligga på en strategisk plats, till exempel vid en flod, vid en gräns eller vid en knutpunkt där flera vägar möttes.', '{城|しろ}は、{川|かわ}のそば、{国境|こっきょう}、いくつもの{道|みち}が{出会|であ}う{交通|こうつう}の{要所|ようしょ}など、{戦略上|せんりゃくじょう}{重要|じゅうよう}な{場所|ばしょ}に{築|きず}かれました。'),
  ch('q2', 'usage', 'Vad gjorde en väpnare?', ['Han hjälpte en riddare och lärde sig själv att slåss', 'Han lagade mat i köket', 'Han ägde borgen', 'Han gjorde bonader'],
     'En ung väpnare hjälpte en riddare med häst, vapen och rustning, och lärde sig samtidigt själv att slåss.', '{若|わか}い{従者|じゅうしゃ}は{騎士|きし}の{馬|うま}や{武器|ぶき}、{鎧|よろい}の{世話|せわ}をし、{同時|どうじ}に{自分|じぶん}も{戦|たたか}い{方|かた}を{学|まな}びました。'),
  tf('q3', 'detail', 'Bonaderna i borgen användes bara för att göra rummet finare.', False,
     'De gjorde rummet finare, men de höll också kylan borta.', 'タペストリーは{部屋|へや}を{美|うつく}しくしただけでなく、{寒|さむ}さも{防|ふせ}ぎました。'),
  ch('q4', 'inference', 'Varför bjöd borgherren till gästabud?', ['För att visa att han var rik och hade makt', 'För att han inte hade någon mat', 'För att öva inför krig', 'För att tjänarna ville ha fest'],
     'Ett gästabud var ett sätt att visa att man var rik och hade makt.', '{宴|うたげ}は、{主人|しゅじん}が{豊|ゆた}かで{力|ちから}があることを{示|しめ}す{方法|ほうほう}でした。'),
  tf('q5', 'detail', 'Ett tornerspel var både en fest och en övning inför krig.', True,
     'Samtidigt var det en övning inför krig.', '{馬上槍試合|ばじょうやりじあい}は、{同時|どうじ}に{戦争|せんそう}に{備|そな}える{練習|れんしゅう}でもありました。'),
 ])
conv = ('Ni pratar om livet i en medeltida borg.',
 ['Vem i borgen skulle du helst vilja vara? Varför?', 'Hur tror du att det var att bo i en kall borg på vintern?', 'Finns det fester i Japans historia som liknar ett gästabud eller ett tornerspel?', 'Vilka platser i Japan skulle ha varit strategiska för ett slott?'])
fd(323, 'livet-innanfor-murarna', 'Livet innanför murarna', '{城壁|じょうへき}の{内側|うちがわ}の{暮|く}らし',
   'Lär dig berätta om människorna som bodde och arbetade i en medeltida borg och om deras fester. Du kan också förklara på svenska varför man byggde borgar på vissa platser.',
   '{中世|ちゅうせい}の{城|しろ}で{暮|く}らし、{働|はたら}いていた{人々|ひとびと}と、その{祝|いわ}い{事|ごと}について{説明|せつめい}できるようになります。また、{城|しろ}が{特定|とくてい}の{場所|ばしょ}に{築|きず}かれた{理由|りゆう}を、スウェーデン{語|ご}で{話|はな}せるようになります。',
   'B2', reading, conv, tags=['historia', 'medeltid', 'borgar'])
