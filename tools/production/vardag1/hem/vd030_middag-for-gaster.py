import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from vd import *
fix('s.fat.2', defSv='En stor rund sak av trä eller metall som man har öl eller vin i.',
    defJa='ビールやワインを{入|い}れておく、{木|き}や{金属|きんぞく}でできた{大|おお}きくて{丸|まる}い{入|い}れ{物|もの}。')
fix('s.garnera.1', defSv='Lägga något litet och vackert på maten, till exempel lite grönt, så att den ser fin ut.',
    defJa='{少|すこ}しの{緑|みどり}の{葉|は}など、{小|ちい}さくきれいなものを{料理|りょうり}にのせて、{見|み}た{目|め}をよくする。',
    examples=[{'sv': 'Kocken garnerar fisken med lite grönt.', 'ja': 'コックは{魚|さかな}に{少|すこ}し{緑|みどり}の{葉|は}を{添|そ}えて{飾|かざ}ります。'}])
reading = ('Middag för åtta', [
 'Aiko och Erik har bjudit åtta gäster på middag på lördag. Erik är ingen kock, men han tycker om att laga mat för många människor.',
 'På förmiddagen förbereder de allt. Erik skär grönsaker och gör en sås. Fisken ska de tillaga i ugnen precis innan gästerna kommer. Mia bakar bullar till kaffet.',
 'Klockan sju kommer gästerna. Fisken är klar, och Aiko lägger upp den på ett stort fat. Hon garnerar med lite grönt. – Så vackert! säger en gäst.',
 'De serverar inte maten vid bordet. I stället blir det buffé i köket. – Varsågoda! säger Erik. Alla tar själva det de vill ha och sätter sig sedan i vardagsrummet.',
 'Soppan har hunnit bli kall, så Aiko värmer den igen. Gästerna äter länge och pratar mycket.',
 'Till sist kommer kaffet och Mias bullar. De räcker inte riktigt till alla, så några delar på en bulle. – Nästa gång bakar jag mer, säger Mia och skrattar.'],
 [ch('q1', 'detail', 'Var ska de tillaga fisken?', ['I ugnen', 'I en stekpanna', 'I en kastrull', 'Ute på balkongen'],
     'Fisken ska de tillaga i ugnen precis innan gästerna kommer.', '{魚|さかな}はお{客|きゃく}さんが{来|く}る{直前|ちょくぜん}にオーブンで{調理|ちょうり}します。'),
  ch('q2', 'usage', 'Aiko garnerar fisken. Vad gör hon?', ['Hon lägger något vackert på maten.', 'Hon värmer maten igen.', 'Hon skär maten i bitar.', 'Hon ger maten till gästerna.'],
     'Hon garnerar med lite grönt.', 'garnera は、{料理|りょうり}の{見|み}た{目|め}がよくなるように、きれいなものをのせることです。'),
  tf('q3', 'detail', 'Erik och Aiko serverar maten vid bordet.', False,
     'I stället blir det buffé i köket.', '{台所|だいどころ}でビュッフェにして、お{客|きゃく}さんが{自分|じぶん}で{取|と}ります。'),
  ch('q4', 'detail', 'Varför värmer Aiko soppan igen?', ['Den har blivit kall.', 'Den är för tjock.', 'En gäst vill ha mer.', 'Erik har glömt den.'],
     'Soppan har hunnit bli kall, så Aiko värmer den igen.', 'スープが{冷|さ}めてしまったので、もう{一度|いちど}{温|あたた}めます。'),
  tf('q5', 'inference', 'Mia bakade för få bullar.', True,
     'De räcker inte riktigt till alla, så några delar på en bulle.', '{全員|ぜんいん}には{足|た}りなかったので、{何人|なんにん}かで{一|ひと}つを{分|わ}けました。')])
conv = ('Du har bjudit några vänner på middag. Ni pratar om hur man förbereder och serverar mat för många.',
 ['Vad lagar du när du har gäster?', 'Tycker du om buffé, eller vill du hellre sitta vid bordet och bli serverad?',
  'Hur viktigt är det att maten ser fin ut på tallriken?', 'Vad serverar man till kaffet i Japan?'])
vd(30, 'middag-for-gaster', 'Middag för gäster', 'お{客|きゃく}さんを{招|まね}いての{夕食|ゆうしょく}',
   'Lär dig berätta hur du förbereder, lagar och serverar mat när du har gäster hemma.',
   'お{客|きゃく}さんを{家|いえ}に{招|まね}いたときに、{料理|りょうり}をどう{準備|じゅんび}し、{作|つく}り、{出|だ}すかを{話|はな}せるようになります。',
   'B1', reading, conv, tags=['mat', 'hemmet'])
