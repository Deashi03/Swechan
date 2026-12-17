import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v3 import *
fix('s.stråkinstrument.1', examples=[{'sv': 'Fiolen är det minsta stråkinstrumentet.', 'ja': 'バイオリンはいちばん{小|ちい}さい{弦楽器|げんがっき}です。'}])
fix('s.kolofonium.1', defSv='En hård bit av torkad kåda som man gnider på stråken, så att den tar tag i strängarna.',
    defJa='{弓|ゆみ}の{毛|け}にこすりつける、{固|かた}まったやにのかたまり。{弓|ゆみ}が{弦|げん}にひっかかるようにする。',
    explanation={'sv': 'Kolofonium är en liten gul eller brun bit som görs av kåda från barrträd. Man gnider stråkens hår mot biten före varje lektion eller konsert. Då fastnar håren lite i strängen, och strängen börjar svänga.',
     'ja': 'kolofoniumは、{針葉樹|しんようじゅ}のやにから{作|つく}る{黄色|きいろ}や{茶色|ちゃいろ}の{小|ちい}さなかたまりです。レッスンやコンサートの{前|まえ}に、{弓|ゆみ}の{毛|け}をこれにこすりつけます。すると{毛|け}が{弦|げん}に{少|すこ}しひっかかり、{弦|げん}が{振動|しんどう}し{始|はじ}めます。'})
fix('s.harpa.1', examples=[{'sv': 'Harpan är stor och står på golvet när man spelar.', 'ja': 'ハープは{大|おお}きくて、{弾|ひ}くときは{床|ゆか}に{置|お}きます。'}])

reading = ('Cello som vuxen', [
 'Naoko spelade fiol som barn i Osaka, men hon slutade när hon var tolv. Nu bor hon i Göteborg och vill börja spela igen. Hon väljer ett annat instrument: cello. Hon tycker om den djupa klangen.',
 'På ett studieförbund får hon spela på en cello som hon lånar. Läraren visar hur man håller stråken och hur man stämmer cellon. – Stråkinstrument är svåra i början, säger läraren. Man måste lyssna mycket.',
 'Före varje lektion stryker Naoko kolofonium på stråken. Ibland knäpper hon på strängarna med fingrarna i stället. En dag går en sträng sönder. Läraren hjälper henne att sätta på en ny.',
 'I mars går Naoko på konsert i Göteborgs konserthus. Först spelar fyra musiker: två fioler, en altfiol och en cello. Efter pausen kommer nästan hundra musiker in på scenen, med kontrabasarna längst bak och en harpa vid sidan.',
 'På midsommar åker hon till Dalarna. Där spelar en spelman fiol, och en annan spelar nyckelharpa. Alla dansar runt midsommarstången. – Nästa år vill jag spela med, säger Naoko och skrattar.',
 ], [
 ch('q1', 'cause', 'Varför väljer Naoko cello?', ['Hon tycker om den djupa klangen', 'Den är lättare än fiolen', 'Läraren bestämmer det', 'Hon spelade cello som barn'],
    'Hon tycker om den djupa klangen.', 'チェロの{深|ふか}い{響|ひび}きが{好|す}きだからです。'),
 ch('q2', 'usage', 'Vad gör Naoko när hon knäpper på strängarna?', ['Hon spelar med fingrarna i stället för med stråken', 'Hon byter strängar', 'Hon stämmer cellon', 'Hon stryker kolofonium på stråken'],
    'Ibland knäpper hon på strängarna med fingrarna i stället.', '「knäppa」は、{弓|ゆみ}を{使|つか}わずに{指|ゆび}で{弦|げん}をはじいて{弾|ひ}くことです。'),
 ch('q3', 'detail', 'Vilka instrument spelar de fyra musikerna i början?', ['Två fioler, en altfiol och en cello', 'Fyra fioler', 'En fiol, en harpa och två cellor', 'En kontrabas och tre altfioler'],
    'Först spelar fyra musiker: två fioler, en altfiol och en cello.', 'バイオリン{二|ふた}つ、ビオラ、チェロです。'),
 tf('q4', 'detail', 'Naoko spelade cello som barn.', False,
    'Naoko spelade fiol som barn i Osaka, men hon slutade när hon var tolv.', '{子|こ}どものころに{弾|ひ}いていたのはバイオリンです。'),
 tf('q5', 'inference', 'Naoko skulle vilja spela folkmusik på midsommar.', True,
    '– Nästa år vill jag spela med, säger Naoko och skrattar.', '{来年|らいねん}は{一緒|いっしょ}に{弾|ひ}きたいと{言|い}っています。'),
 ])
conv = ('Ni pratar om stråkinstrument och om att lära sig spela som vuxen.',
 ['Har du spelat något instrument som barn?', 'Vilket stråkinstrument tycker du låter vackrast?', 'Har du hört en nyckelharpa eller en spelman på midsommar?', 'Är det svårare att börja spela ett instrument som vuxen?'])
v3(154, 'strakinstrument', 'Stråkinstrument', '{弦楽器|げんがっき}',
   'Du lär dig att prata om stråkinstrumenten i orkestern och i folkmusiken: vad de heter, hur de skiljer sig i storlek och klang och vad man gör med stråken och strängarna när man spelar och stämmer.',
   'オーケストラや{民俗音楽|みんぞくおんがく}の{弦楽器|げんがっき}について{話|はな}せるようになります。{楽器|がっき}の{名前|なまえ}、{大|おお}きさや{響|ひび}きの{違|ちが}い、{演奏|えんそう}や{調弦|ちょうげん}のときに{弓|ゆみ}と{弦|げん}をどう{扱|あつか}うかを{学|まな}びます。',
   'B1', reading, conv, tags=['musik', 'instrument', 'kultur'])
