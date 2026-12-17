import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fo import *
fix('s.nämnd.1', explanation={'sv': 'En kommun har flera nämnder, och varje nämnd har sitt eget ansvarsområde, till exempel skola, vård av äldre eller bygglov. Ledamöterna i en nämnd är politiker som kommunfullmäktige har valt. Ordet finns också i andra sammanhang, som valnämnd.',
    'ja': '{自治体|じちたい}にはいくつもの「nämnd」があり、それぞれに{学校|がっこう}、{高齢者|こうれいしゃ}{介護|かいご}、{建築|けんちく}{許可|きょか}などの{担当|たんとう}{分野|ぶんや}があります。{委員|いいん}は{市町村議会|しちょうそんぎかい}が{選|えら}んだ{政治家|せいじか}です。「valnämnd（{選挙管理委員会|せんきょかんりいいんかい}）」のような{言葉|ことば}にも{使|つか}われます。'})
fix('s.län.1', explanation={'sv': 'Ett län är en av de delar som Sverige är delat i. Det finns 21 län, och de är inte samma sak som landskapen. I varje län finns också en region, som har ansvar för till exempel sjukhus, bussar och tåg.',
    'ja': '「län」は、スウェーデンを{分|わ}けている{区画|くかく}の{一|ひと}つです。21あり、「landskap」とは{別|べつ}のものです。{各県|かくけん}には「region」もあり、{病院|びょういん}やバス、{電車|でんしゃ}などを{担当|たんとう}しています。'})
reading = ('Vem gör vad i kommunen?', [
 'I en svensk kommun fattar kommunfullmäktige de stora besluten. Men kommunen har många olika uppgifter, och därför finns det flera nämnder. Varje nämnd är en grupp politiker som ansvarar för ett visst område.',
 'Utbildningsnämnden bestämmer till exempel om kommunens skolor, och socialnämnden ansvarar för stöd till människor som behöver hjälp, till exempel familjer som har det svårt. Namnen kan vara olika i olika kommuner.',
 'De flesta politiker i nämnderna är fritidspolitiker. Men några har politiken som sitt arbete. Ett kommunalråd tillhör de partier som styr kommunen. Ett oppositionsråd tillhör oppositionen och granskar majoritetens beslut.',
 'Bakom varje nämnd finns en förvaltning med tjänstemän. Politikerna bestämmer, och förvaltningen gör det praktiska arbetet. Den högsta chefen för tjänstemännen är kommundirektören, som inte är politiker. En nämnd kan också delegera enkla beslut till tjänstemännen, så att politikerna kan ägna sig åt de stora frågorna.',
 'Över kommunerna finns regionerna. Sverige är delat i 21 län, och i varje län finns en region som framför allt ansvarar för sjukvården. Före 2019 hette regionerna landsting, och många äldre använder fortfarande det ordet.'],
 [ch('q1', 'detail', 'Vilken nämnd ansvarar för kommunens skolor?', ['Utbildningsnämnden', 'Socialnämnden', 'Kommunstyrelsen', 'Landstinget'],
     'Utbildningsnämnden bestämmer till exempel om kommunens skolor, och socialnämnden ansvarar för stöd till människor som behöver hjälp, till exempel familjer som har det svårt.', '{学校|がっこう}について{決|き}めるのは{教育委員会|きょういくいいんかい}です。'),
  tf('q2', 'detail', 'Kommundirektören är en politiker.', False,
     'Den högsta chefen för tjänstemännen är kommundirektören, som inte är politiker.', '{事務方|じむかた}のトップは{政治家|せいじか}ではなく、{職員|しょくいん}です。'),
  ch('q3', 'usage', 'Vad gör en nämnd som delegerar ett beslut?', ['Låter tjänstemännen fatta beslutet', 'Tar beslutet själv', 'Skickar beslutet till regionen', 'Låter oppositionen bestämma'],
     'En nämnd kan också delegera enkla beslut till tjänstemännen, så att politikerna kan ägna sig åt de stora frågorna.', '「delegera」とは、{決定|けってい}を{職員|しょくいん}に{任|まか}せることです。'),
  tf('q4', 'inference', 'Ett oppositionsråd tillhör inte de partier som styr kommunen.', True,
     'Ett oppositionsråd tillhör oppositionen och granskar majoritetens beslut.', '{野党側|やとうがわ}の{常勤|じょうきん}{政治家|せいじか}は、{与党|よとう}には{属|ぞく}していません。'),
  ch('q5', 'detail', 'Vad hette regionerna före 2019?', ['Landsting', 'Län', 'Nämnder', 'Förvaltningar'],
     'Före 2019 hette regionerna landsting, och många äldre använder fortfarande det ordet.', '2019{年|ねん}より{前|まえ}、regionは「landsting」と{呼|よ}ばれていました。')])
conv = ('Du har en fråga om skolan i din kommun och vill veta vem du ska vända dig till.',
 ['Vilken nämnd skulle du kontakta? Varför?', 'Är det bra att tjänstemän får fatta vissa beslut i stället för politiker?',
  'Vad tycker du är viktigast för en kommun att lägga pengar på?', 'Hur är kommuner och regioner organiserade i ditt land?'])
fo(173, 'kommunstyrelse-och-namnder', 'Kommunstyrelse och nämnder', '{執行委員会|しっこういいんかい}と{各種委員会|かくしゅいいんかい}',
   'Lär dig förklara vem som fattar besluten i en kommun och vem som gör arbetet.',
   '{自治体|じちたい}でだれが{決定|けってい}をし、だれが{仕事|しごと}をしているかを{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['politik', 'kommun'])
