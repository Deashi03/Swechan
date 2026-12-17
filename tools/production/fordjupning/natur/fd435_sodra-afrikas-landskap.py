import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
reading = ('Från Kalahari till Kapstaden', [
 'Längs kusten mot Atlanten i Namibia ligger Namib, en kustöken med några av världens högsta sanddyner. En kall havsström går längs kusten. Därför regnar det nästan aldrig, men på morgonen kommer ofta dimma från havet. Många fartyg har gått på grund här, och man kan se gamla skeppsvrak på stranden. Delen av kusten kallas därför Skelettkusten.',
 'Längre in i landet ligger Kalahari. Det är mest halvöken med gräs och buskar. I norra Namibia finns Etosha, en stor saltpanna som är vit och platt. Efter regn samlas vatten där, och då kommer djuren. Etosha är också en nationalpark, och många turister åker på safari där för att se vilda djur.',
 'I Botswana rinner floden Okavango inte ut i havet. Den sprider sig i stället över ett inlandsdelta mitt i Kalahari. Där blir det en stor våtmark med kanaler, öar och mycket djurliv.',
 'Floden Zambezi har ett av världens mest kända vattenfall, Victoriafallen, mellan Zambia och Zimbabwe. I Namibia finns också en stor kanjon. I bergskedjan Drakensberg kan man se gamla hällmålningar.',
 'Ovanför Kapstaden står Taffelberget, ett platåberg med en platt topp. Söder om staden ligger udden Godahoppsudden. Runt Kapstaden finns många vingårdar, och i Kimberley kan man se en gammal diamantgruva, ett stort och djupt hål i marken.'],
 [ch('q1', 'inference', 'Varför kommer det ofta dimma i Namib?', ['En kall havsström går längs kusten', 'Det regnar varje dag', 'Det finns många skogar', 'Det ligger högt upp i bergen'],
     'Därför regnar det nästan aldrig, men på morgonen kommer ofta dimma från havet.', '{冷|つめ}たい{海流|かいりゅう}が{海岸|かいがん}に{沿|そ}って{流|なが}れているので、{雨|あめ}はほとんど{降|ふ}りませんが、{霧|きり}がよく{出|で}ます。'),
  ch('q2', 'detail', 'Vad gör många turister i Etosha?', ['De åker på safari', 'De badar i havet', 'De gräver efter diamanter', 'De åker skidor'],
     'Etosha är också en nationalpark, och många turister åker på safari där för att se vilda djur.', 'エトーシャは{国立公園|こくりつこうえん}で、{多|おお}くの{観光客|かんこうきゃく}がサファリに{行|い}きます。'),
  ch('q3', 'usage', 'Vad kallas ett delta där en flod sprider sig inne i landet i stället för i havet?', ['Ett inlandsdelta', 'En saltpanna', 'En kustöken', 'Ett platåberg'],
     'Den sprider sig i stället över ett inlandsdelta mitt i Kalahari.', '{海|うみ}ではなく{内陸|ないりく}に{広|ひろ}がるデルタを「inlandsdelta（{内陸|ないりく}デルタ）」と{言|い}います。'),
  tf('q4', 'detail', 'Taffelberget har en spetsig topp.', False,
     'Ovanför Kapstaden står Taffelberget, ett platåberg med en platt topp.', 'テーブルマウンテンの{頂上|ちょうじょう}は{平|たい}らです。'),
  tf('q5', 'inference', 'Kusten i Namib har varit farlig för fartyg.', True,
     'Många fartyg har gått på grund här, och man kan se gamla skeppsvrak på stranden.', '{多|おお}くの{船|ふね}が{座礁|ざしょう}したので、{船|ふね}にとって{危|あぶ}ない{海岸|かいがん}でした。')])
conv = ('Ni pratar om landskapen i södra Afrika och om vad ni skulle vilja se.',
 ['Vilket av landskapen i texten skulle du helst vilja se? Varför?', 'Har du sett ett stort vattenfall eller en kanjon?',
  'Skulle du vilja åka på safari? Vilka djur skulle du helst vilja se?', 'Vad tänker du på när du hör ordet diamantgruva?'])
F = [('Namib är en kustöken längs Atlanten i Namibia med några av världens högsta sanddyner; den kalla Benguelaströmmen ger lite regn men ofta dimma.', 'Encyclopaedia Britannica, ”Namib”', 'aldrig'),
     ('Skelettkusten i norra Namibia är känd för sina skeppsvrak.', 'Encyclopaedia Britannica, ”Skeleton Coast”', 'aldrig'),
     ('Kalahari är till största delen halvöken med gräs och buskar. Etosha är en stor saltpanna i norra Namibia och ligger i Etosha nationalpark.', 'Encyclopaedia Britannica, ”Kalahari”, ”Etosha Pan”', 'aldrig'),
     ('Okavango mynnar i ett inlandsdelta i Botswana och når inte havet.', 'UNESCO, ”Okavango Delta”', 'aldrig'),
     ('Victoriafallen ligger på Zambezi vid gränsen mellan Zambia och Zimbabwe. I södra Namibia finns Fish River Canyon, en av Afrikas största kanjoner.', 'Encyclopaedia Britannica, ”Victoria Falls”, ”Namibia: Relief”', 'aldrig'),
     ('I Drakensberg finns många hällmålningar som san-folket har gjort.', 'UNESCO, ”Maloti-Drakensberg Park”', 'aldrig'),
     ('Taffelberget ovanför Kapstaden är ett platåberg; Godahoppsudden ligger söder om Kapstaden. ”Big Hole” i Kimberley är en gammal diamantgruva.', 'Encyclopaedia Britannica, ”Table Mountain”, ”Cape of Good Hope”, ”Kimberley”', 'aldrig')]
fd(435, 'sodra-afrikas-landskap', 'Södra Afrikas landskap', 'アフリカ{南部|なんぶ}の{風景|ふうけい}',
   'Lär dig om de olika landskapen i södra Afrika, från kustöknen Namib och Kalahari till inlandsdeltat i Botswana, Victoriafallen och bergen runt Kapstaden, och varför de ser ut som de gör.',
   'ナミブ{砂漠|さばく}やカラハリから、ボツワナの{内陸|ないりく}デルタ、ビクトリアの{滝|たき}、ケープタウンの{山|やま}まで、アフリカ{南部|なんぶ}のさまざまな{風景|ふうけい}と、それがなぜそのような{姿|すがた}をしているのかを{学|まな}びます。',
   'B2', reading, conv, tags=['natur', 'geografi', 'afrika'], factSources=F)
