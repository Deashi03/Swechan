import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fo import *

fix('s.hov.1', explanation={'sv': 'Ett hov består av kungafamiljen och alla som finns runt den: adelsmän, kockar, musiker och män som ger kungen råd. Vid hovet bestämdes mycket av landets politik. Att leva vid hovet kallas hovliv. I dag finns det fortfarande ett hov i Sverige.',
    'ja': '{宮廷|きゅうてい}は、{王|おう}の{家族|かぞく}とそのまわりにいる{人々|ひとびと}、つまり{貴族|きぞく}、{料理人|りょうりにん}、{音楽家|おんがくか}、{王|おう}に{助言|じょげん}する{人|ひと}たちから{成|な}り{立|た}っています。{宮廷|きゅうてい}では、{国|くに}の{政治|せいじ}の{多|おお}くが{決|き}められました。{宮廷|きゅうてい}での{暮|く}らしは「hovliv」と{言|い}います。スウェーデンには{今|いま}も{宮廷|きゅうてい}があります。'})
fix('s.audiens.1', examples=[{'sv': 'Hon fick audiens hos kungen.', 'ja': '{彼女|かのじょ}は{王|おう}に{謁見|えっけん}を{許|ゆる}されました。'},
    {'sv': 'Biskopen fick audiens hos påven.', 'ja': '{司教|しきょう}はローマ{教皇|きょうこう}に{謁見|えっけん}しました。'}],
    explanation={'sv': 'Det var mycket fint att få audiens hos kungen. Man fick bara komma om kungen ville, och man måste följa etiketten noga, till exempel buga och vänta tills kungen talade. I dag kan till exempel den som ska representera ett annat land i Sverige få audiens hos kungen.',
    'ja': '{王|おう}に{謁見|えっけん}できるのは、とても{名誉|めいよ}なことでした。{王|おう}が{望|のぞ}んだときにしか{会|あ}えず、お{辞儀|じぎ}をする、{王|おう}が{話|はな}すまで{待|ま}つなど、{作法|さほう}をきちんと{守|まも}らなければなりませんでした。{今|いま}でも、たとえばスウェーデンで{外国|がいこく}を{代表|だいひょう}する{人|ひと}が{国王|こくおう}に{謁見|えっけん}することがあります。'})
fix('s.självständighetsförklaring.1', explanation={'sv': 'USA:s självständighetsförklaring skrevs till största delen av Thomas Jefferson. I den står det att alla människor är skapade jämlika och har rätt till liv, frihet och lycka. Den 4 juli är därför en stor högtid i USA.',
    'ja': 'アメリカの{独立宣言|どくりつせんげん}は、{大部分|だいぶぶん}をトーマス・ジェファーソンが{書|か}きました。そこには、すべての{人間|にんげん}は{平等|びょうどう}に{造|つく}られ、{生命|せいめい}、{自由|じゆう}、{幸福|こうふく}の{権利|けんり}を{持|も}つと{書|か}かれています。そのため、7{月|がつ}4{日|か}はアメリカの{大|おお}きな{祝日|しゅくじつ}です。'})

reading = ('Livet vid hovet', [
 'På 1600- och 1700-talet var många kungar i Europa enväldiga. En sådan monark styrde ensam och behövde inte fråga någon. Ett känt exempel är Ludvig XIV i Frankrike, som regerade i 72 år.',
 'Ludvig lät bygga ett stort slott i Versailles utanför Paris. Där bodde hela hovet, alltså kungafamiljen och tusentals människor runt den. Många av hovmännen var adelsmän som ville vara nära kungen. Det kunde ge dem pengar, fina uppdrag och makt.',
 'Slottet var mycket praktfullt, med guld, stora speglar och vackra trädgårdar. Prakten var inte bara till för att vara vacker. Den visade alla gäster hur rik och stark kungen var.',
 'Vid hovet fanns det en noga bestämd etikett. Den sa hur man skulle hälsa, var man fick stå och vem som fick sitta när kungen var i rummet. Att få audiens hos kungen var mycket fint, och man måste följa reglerna noga.',
 'Men tankarna om makt började förändras. År 1776 skrev kolonierna i Nordamerika en självständighetsförklaring. Där stod det att alla människor är skapade jämlika och har rätt till liv och frihet. Det var en helt annan tanke än att en enda kung skulle ha all makt.',
 ], [
 ch('q1', 'detail', 'Vilka bodde vid hovet i Versailles?', ['Kungafamiljen och tusentals människor runt den', 'Bara kungen', 'Bara soldater', 'Bönder från hela landet'],
    'Där bodde hela hovet, alltså kungafamiljen och tusentals människor runt den.',
    'ヴェルサイユには{王|おう}の{家族|かぞく}と、そのまわりの{何千人|なんぜんにん}もの{人々|ひとびと}が{住|す}んでいました。'),
 ch('q2', 'usage', 'Vad betyder det att slottet var praktfullt?', ['Det var mycket vackert och rikt', 'Det var litet och enkelt', 'Det var gammalt och kallt', 'Det låg långt bort'],
    'Slottet var mycket praktfullt, med guld, stora speglar och vackra trädgårdar.',
    '「praktfull」は、{金|きん}や{飾|かざ}りが{多|おお}く、とても{美|うつく}しく{豪華|ごうか}なことです。'),
 tf('q3', 'detail', 'Etiketten vid hovet bestämde bland annat vem som fick sitta.', True,
    'Den sa hur man skulle hälsa, var man fick stå och vem som fick sitta när kungen var i rummet.',
    '{宮廷|きゅうてい}の{作法|さほう}は、{王|おう}がいるときに{誰|だれ}が{座|すわ}ってよいかまで{決|き}めていました。'),
 ch('q4', 'inference', 'Varför ville adelsmännen vara nära kungen?', ['Det kunde ge dem pengar och makt', 'De tyckte om trädgårdarna', 'De måste laga mat åt kungen', 'De var rädda för bönderna'],
    'Det kunde ge dem pengar, fina uppdrag och makt.',
    '{王|おう}の{近|ちか}くにいれば、お{金|かね}やよい{仕事|しごと}、{権力|けんりょく}を{得|え}られる{可能性|かのうせい}があったからです。'),
 tf('q5', 'inference', 'Självständighetsförklaringen stödde tanken att en kung ska ha all makt.', False,
    'Det var en helt annan tanke än att en enda kung skulle ha all makt.',
    '{独立宣言|どくりつせんげん}は、すべての{人|ひと}が{平等|びょうどう}だという{考|かんが}えに{立|た}っていて、{絶対王政|ぜったいおうせい}とはまったく{違|ちが}う{考|かんが}えでした。'),
 ])
conv = ('Ni pratar om kungligt hovliv förr och nu.',
 ['Varför tror du att kungarna ville visa så mycket prakt?', 'Vilka regler för etikett finns i ditt land, till exempel vid en fin middag?',
  'Skulle du vilja bo på ett slott? Varför eller varför inte?', 'Vad betyder tanken att alla människor är skapade jämlika för dig?'])
fo(134, 'kungens-hov-och-prakt', 'Kungens hov och prakt', '{王|おう}の{宮廷|きゅうてい}と{豪華|ごうか}さ',
   'Lär dig beskriva livet vid ett kungligt hov på 1600- och 1700-talet och förklara hur nya tankar om frihet utmanade kungens makt.',
   '17～18{世紀|せいき}の{王|おう}の{宮廷|きゅうてい}での{暮|く}らしを{説明|せつめい}し、{自由|じゆう}についての{新|あたら}しい{考|かんが}えが{王|おう}の{権力|けんりょく}にどう{挑戦|ちょうせん}したかを{話|はな}せるようになります。',
   'C1', reading, conv, tags=['historia', 'tidigmodern tid', 'makt'],
   factSources=[('Ludvig XIV regerade i Frankrike 1643–1715 (72 år) och lät bygga slottet i Versailles, där hovet bodde med en sträng etikett.', 'Nationalencyklopedin, artiklarna Ludvig XIV och Versailles', 'aldrig'),
    ('USA:s självständighetsförklaring antogs den 4 juli 1776 och säger att alla människor är skapade jämlika.', 'Encyclopaedia Britannica, Declaration of Independence', 'aldrig')])
