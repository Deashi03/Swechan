import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fo import *
fix('s.insektshotell.1', explanation={'sv': 'Ett insektshotell sätts upp i parker, trädgårdar och på skolgårdar. Det är fyllt med rör, pinnar och träbitar med hål, där vilda bin kan lägga sina ägg. Det hjälper insekterna att hitta en plats att bo på i staden.',
    'ja': '{虫|むし}のホテルは、{公園|こうえん}や{庭|にわ}、{校庭|こうてい}に{置|お}かれます。{中|なか}には{筒|つつ}や{枝|えだ}、{穴|あな}をあけた{木片|もくへん}が{詰|つ}めてあり、{野生|やせい}のハチが{卵|たまご}を{産|う}めるようになっています。{町|まち}の{中|なか}で{虫|むし}がすむ{場所|ばしょ}を{見|み}つける{手助|てだす}けになります。'})
fix('s.trafikflöde.1', explanation={'sv': 'Trafikflöde är ett ord som används när man mäter och planerar trafik. Man räknar hur många bilar, bussar och cyklar som passerar en plats varje timme eller varje dag. Om trafikflödet är för stort blir det köer, och då kan kommunen till exempel bygga om platser där vägarna möts eller ändra trafikljusen.',
    'ja': '「trafikflöde」は、{交通|こうつう}を{測|はか}ったり{計画|けいかく}したりするときに{使|つか}う{言葉|ことば}です。1{時間|じかん}や1{日|にち}に、ある{場所|ばしょ}を{何台|なんだい}の{乗|の}り{物|もの}が{通|とお}るかを{数|かぞ}えます。{交通量|こうつうりょう}が{多|おお}すぎると{渋滞|じゅうたい}が{起|お}きるので、{自治体|じちたい}は{道路|どうろ}が{交|まじ}わる{場所|ばしょ}を{作|つく}り{直|なお}したり、{信号|しんごう}を{変|か}えたりします。'})
reading = ('Planera för människor, trafik och natur', [
 'Trafikplanering handlar om hur människor, bilar, bussar och cyklar ska kunna ta sig fram i en stad. Förr planerade man städer mest för bilar. I dag vill de flesta kommuner att fler ska gå, cykla och åka buss eller tåg.',
 'Planerarna börjar ofta med att mäta trafikflödet, alltså hur många bilar, bussar och cyklar som passerar en plats under en viss tid. Det största problemet är ofta rusningstrafiken på morgonen och eftermiddagen, när många åker till och från jobbet samtidigt.',
 'I många mindre städer går en stor väg rakt genom centrum. Där ger genomfartstrafiken buller och smutsig luft, utan att de som bor där får något tillbaka. En lösning är att bygga en förbifart runt staden. Men en förbifart tar mark och natur, och därför är inte alla överens om att den är bra.',
 'För bussarna är framkomligheten viktig. Ett busskörfält gör att bussen kan köra förbi kön, och då blir det mer lockande att lämna bilen hemma.',
 'När staden planeras ska det också finnas plats för naturen. Vägar och hus tar ofta bort platser där djur och växter kan leva, och då minskar den biologiska mångfalden. Därför planterar många kommuner blommor längs vägarna som ger mat åt pollinerare, som bin och fjärilar. På skolgårdar sätter barnen upp insektshotell där vilda bin kan bo.'],
 [ch('q1', 'detail', 'När är trafiken störst?', ['I rusningstrafiken på morgonen och eftermiddagen', 'Mitt på dagen', 'Sent på natten', 'På helgerna'],
     'Det största problemet är ofta rusningstrafiken på morgonen och eftermiddagen, när många åker till och från jobbet samtidigt.', '{朝|あさ}と{夕方|ゆうがた}のラッシュアワーに{交通|こうつう}がいちばん{多|おお}くなります。'),
  tf('q2', 'detail', 'Genomfartstrafiken ger mycket till dem som bor i staden.', False,
     'Där ger genomfartstrafiken buller och smutsig luft, utan att de som bor där får något tillbaka.', '{通過交通|つうかこうつう}は、{住民|じゅうみん}に{何|なに}の{得|とく}もなく{騒音|そうおん}と{汚|よご}れた{空気|くうき}だけをもたらします。'),
  ch('q3', 'usage', 'Vad kallas en väg som går runt en stad i stället för genom den?', ['En förbifart', 'Ett busskörfält', 'Ett trafikflöde', 'En huvudgata'],
     'En lösning är att bygga en förbifart runt staden.', '{町|まち}の{周|まわ}りを{通|とお}る{道路|どうろ}は「förbifart（バイパス）」です。'),
  ch('q4', 'inference', 'Varför kan ett busskörfält få fler att lämna bilen hemma?', ['Bussen kan köra förbi kön', 'Bilarna får köra fortare', 'Det blir fler parkeringar', 'Bussen blir gratis'],
     'Ett busskörfält gör att bussen kan köra förbi kön, och då blir det mer lockande att lämna bilen hemma.', 'バスが{渋滞|じゅうたい}を{追|お}い{越|こ}せるので、バスを{使|つか}いたくなるからです。'),
  tf('q5', 'inference', 'Blommor längs vägarna kan hjälpa den biologiska mångfalden.', True,
     'Därför planterar många kommuner blommor längs vägarna som ger mat åt pollinerare, som bin och fjärilar.', '{花|はな}はハチやチョウのえさになり、{生物多様性|せいぶつたようせい}を{助|たす}けます。')])
conv = ('Er kommun vill bygga en förbifart, och ni diskuterar om det är en bra idé.',
 ['Hur tar du dig oftast till skolan eller jobbet?', 'Vad är viktigast: att bilarna kommer fram snabbt eller att naturen skyddas?',
  'Vad skulle få dig att åka mer buss eller cykla mer?', 'Hur ser rusningstrafiken ut i städerna i ditt land?'])
fo(215, 'trafikplanering-och-stadens-natur', 'Trafikplanering och stadens natur', '{交通計画|こうつうけいかく}と{町|まち}の{自然|しぜん}',
   'Lär dig förklara hur en stad planerar trafiken och samtidigt försöker ge plats åt naturen.',
   '{町|まち}がどのように{交通|こうつう}を{計画|けいかく}し、{同時|どうじ}に{自然|しぜん}の{場所|ばしょ}を{守|まも}ろうとしているかを{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['kommun', 'trafik'])
