import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fo import *

fix('s.exponering.2', defSv='Hur mycket ljus som kommer in i kameran när man tar en bild.',
    defJa='{写真|しゃしん}を{撮|と}るとき、カメラに{入|はい}る{光|ひかり}の{量|りょう}。')
fix('s.ambassadör.1', defSv='Den person som är sitt lands högsta representant i ett annat land och leder landets arbete där.',
    defJa='{外国|がいこく}で{自分|じぶん}の{国|くに}をいちばん{上|うえ}の{立場|たちば}で{代表|だいひょう}し、そこでの{国|くに}の{仕事|しごと}を{率|ひき}いる{人|ひと}。')
fix('s.ambassadör.2', explanation={'sv': 'En ambassadör för ett företag eller ett märke är ofta en idrottare eller en annan kändis. Personen syns i reklamen, bär märkets kläder och talar gott om det i intervjuer och på nätet. Företaget hoppas att folk ska förknippa märket med personen. Ordet betyder också den som är sitt lands högsta representant i ett annat land.',
    'ja': '{会社|かいしゃ}やブランドの「ambassadör」は、たいていスポーツ{選手|せんしゅ}やそのほかの{有名人|ゆうめいじん}です。{広告|こうこく}に{出|で}て、ブランドの{服|ふく}を{着|き}て、インタビューやネットでそのブランドをほめます。{会社|かいしゃ}は、{人|ひと}びとがブランドとその{人|ひと}を{結|むす}びつけてくれることを{期待|きたい}しています。この{言葉|ことば}には、{外国|がいこく}で{自分|じぶん}の{国|くに}をいちばん{上|うえ}の{立場|たちば}で{代表|だいひょう}する「{大使|たいし}」という{意味|いみ}もあります。'})

reading = ('Laget behöver en sponsor', [
 'Tjejlaget i fotboll i en liten idrottsförening i Dalarna ska spela en viktig match i Stockholm. Men resan till matchen kostar mycket pengar, och föreningen har inte råd. Tränaren Eva bestämmer sig för att leta efter en ny sponsor.',
 'Eva ringer runt till företagen i byn. Ett företag som bygger hus är intresserat. – Vad får vi som motprestation? frågar chefen. Eva förklarar: företagets namn kan stå på matchtröjorna, och matchen ska visas på tv på lördag eftermiddag, före en långfilm som många brukar se. Efter matchen ska en känd programledare prata med spelarna. Tröjreklamen ger alltså stor exponering. Företaget vill gärna synas, och de skriver ett sponsoravtal på två år.',
 'Företaget blir lagets huvudsponsor. Dessutom sponsrar den lokala banken bussen till Stockholm, och en pizzeria bjuder på mat. På föreningens hemsida kallas alla tre för samarbetspartner.',
 'En av spelarna, Elin, är också duktig på att filma. Hon lägger ut korta filmer från träningarna, och många följer laget. En känd spelare från Dalarna blir ambassadör för laget och delar filmerna.',
 'Laget vinner matchen. Efteråt ordnar företaget ett evenemang i byn för laget, och alla pengar från biljetterna går till barn som behöver hjälp. Men Eva säger till spelarna: – Kom ihåg att sponsring inte är en gåva. Om ni gör ett sponsrat inlägg måste ni skriva att det är reklam.',
 ], [
 ch('q1', 'inference', 'Varför behöver föreningen en ny sponsor?', ['Resan till matchen kostar mycket pengar', 'De behöver en ny tränare', 'Matchtröjorna är för gamla', 'De vill bygga ett nytt hus för klubben'],
    'Men resan till matchen kostar mycket pengar, och föreningen har inte råd.',
    '{試合|しあい}への{遠征|えんせい}にお{金|かね}がかかるからです。', correct=3),
 ch('q2', 'detail', 'Vad får företaget som motprestation?', ['Sitt namn på matchtröjorna', 'Gratis biljetter till alla matcher', 'En plats i laget', 'Pengar från banken'],
    'Eva förklarar: företagets namn kan stå på matchtröjorna, och matchen ska visas på tv på lördag eftermiddag, före en långfilm som många brukar se.',
    'ユニフォームに{会社|かいしゃ}の{名前|なまえ}が{入|はい}ります。', correct=2),
 ch('q3', 'usage', 'Vad betyder det att tröjreklamen ger stor exponering?', ['Att många människor ser företagets namn', 'Att tröjorna blir dyra', 'Att laget får fler spelare', 'Att företaget får vara med i laget'],
    '… och matchen ska visas på tv på lördag eftermiddag, före en långfilm som många brukar se. Efter matchen ska en känd programledare prata med spelarna. Tröjreklamen ger alltså stor exponering.',
    '{試合|しあい}がテレビで{放送|ほうそう}されるので、{多|おお}くの{人|ひと}が{会社|かいしゃ}の{名前|なまえ}を{見|み}るということです。', correct=1),
 tf('q4', 'detail', 'Företaget blir lagets huvudsponsor.', True,
    'Företaget blir lagets huvudsponsor.',
    '{家|いえ}を{建|た}てる{会社|かいしゃ}がメインスポンサーになります。'),
 tf('q5', 'inference', 'Eva tycker att sponsring är samma sak som en gåva.', False,
    'Kom ihåg att sponsring inte är en gåva.',
    'スポンサー{活動|かつどう}は{贈|おく}り{物|もの}ではない、と{言|い}っています。'),
 ])
conv = ('Ni pratar om sponsring inom idrott och kultur.', ['Vilka sponsorer känner du till från idrott eller tv?', 'Tycker du att det är bra eller dåligt med tröjreklam?', 'Skulle du vilja vara ambassadör för ett märke? Vilket?', 'Vad är skillnaden mellan sponsring och välgörenhet?'])
fo(226, 'sponsring', 'Sponsring', 'スポンサー{活動|かつどう}',
   'Du lär dig beskriva hur föreningar och evenemang får pengar från företag, vad som står i ett avtal och vad företagen vill ha tillbaka.',
   'クラブやイベントが{企業|きぎょう}からどのようにお{金|かね}を{得|え}るのか、そして{企業|きぎょう}が{見返|みかえ}りに{何|なに}を{求|もと}めるのかについて{話|はな}せるようになります。',
   'B2', reading, conv, tags=['medier', 'reklam'], factSources=[{'text': 'Ett sponsrat inlägg på sociala medier är reklam och ska märkas så att det tydligt syns att det är reklam.', 'source': 'Marknadsföringslagen (2008:486) 9 §; Konsumentverket: Reklamidentifiering i sociala medier', 'checked': '2026-12-03', 'recheck': 'årligen'}])
