import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fo import *

fix('s.förtrolla.1', examples=[{'sv': 'Häxan förtrollade prinsen till en fågel.', 'ja': '{魔女|まじょ}は{王子|おうじ}に{魔法|まほう}をかけて、{鳥|とり}に{変|か}えました。'},
    {'sv': 'Hela slottet var förtrollat i hundra år.', 'ja': 'お{城|しろ}{全体|ぜんたい}が、{百年|ひゃくねん}の{間|あいだ}{魔法|まほう}にかけられていました。'}])
fix('s.förtrolla.2', examples=[{'sv': 'Hon förtrollade alla som lyssnade med sin röst.', 'ja': '{彼女|かのじょ}はその{声|こえ}で、{聞|き}いている{人|ひと}みんなを{魅了|みりょう}しました。'}])
fix('s.troll.1', defSv='En stor, ful figur i nordiska sagor som bor i skogen eller i berget.',
    explanation={'sv': 'Troll är viktiga i nordiska sagor och i John Bauers kända bilder. De är ofta dumma och rädda för solljus och för klockorna i kyrkan. I fantasy kan troll vara farliga monster.',
    'ja': 'トロールは{北欧|ほくおう}のおとぎ{話|ばなし}や、ヨン・バウエルの{有名|ゆうめい}な{絵|え}で{大切|たいせつ}な{存在|そんざい}です。たいてい{頭|あたま}が{悪|わる}く、{日光|にっこう}や{教会|きょうかい}の{鐘|かね}を{怖|こわ}がります。ファンタジーでは{危険|きけん}な{怪物|かいぶつ}のこともあります。'})
fix('s.troll.2', defSv='En person som skriver elaka saker på nätet för att göra andra arga eller störa dem.',
    defJa='{他|ほか}の{人|ひと}を{怒|おこ}らせたり{困|こま}らせたりするために、ネットにいじわるな{書|か}き{込|こ}みをする{人|ひと}。')
fix('s.alv.2', defSv='En vacker figur med långa öron i sagor och böcker, som ofta lever för alltid.',
    defJa='おとぎ{話|ばなし}や{本|ほん}に{出|で}てくる、{耳|みみ}の{長|なが}い{美|うつく}しい{存在|そんざい}。{永遠|えいえん}に{生|い}きることが{多|おお}い。')
fix('s.skurk.2', defSv='Den elaka personen i en berättelse eller film, som de goda slåss mot.',
    defJa='{物語|ものがたり}や{映画|えいが}で、{善|よ}い{人物|じんぶつ}たちが{戦|たたか}う{悪|わる}い{人物|じんぶつ}。',
    explanation={'sv': 'I fantasy är skurken ofta en mörk kung eller en elak trollkarl som vill ha all makt. Skurken är den som läsarna inte vill ska vinna. En bra skurk har ett motiv som läsaren kan förstå.',
    'ja': 'ファンタジーの{悪役|あくやく}は、すべての{力|ちから}をほしがる{闇|やみ}の{王|おう}や{悪|わる}い{魔法使|まほうつか}いのことがよくあります。{悪役|あくやく}は、{読者|どくしゃ}が{勝|か}ってほしくないと{思|おも}う{人物|じんぶつ}です。よい{悪役|あくやく}には、{読者|どくしゃ}が{理解|りかい}できる{動機|どうき}があります。'})
fix('s.hjälte.2', defSv='Den viktigaste goda personen i en berättelse, ofta en som är modig och slåss mot farliga fiender.')
fix('s.kampen-mellan-gott-och-ont.1', defSv='En strid där de goda slåss mot de elaka, ett vanligt tema i sagor och fantasy.')

reading = ('Drakar i Nangijala', [
 'Aiko läser Bröderna Lejonhjärta av Astrid Lindgren för sin dotter Mia. Boken kom ut 1973 och är en mycket känd svensk fantasy. Aiko läste den på japanska när hon var liten.',
 'I boken kommer två bröder till landet Nangijala. Där finns det ingen magi och inga trollkarlar eller häxor, men det finns en farlig drake som heter Katla. Hjältarna rider på hästar och slåss med svärd.',
 'Skurken heter Tengil. Han vill ta makten över hela riket, och folket i Törnrosdalen måste kämpa för sin frihet. – Det är kampen mellan gott och ont, säger Mia. – Ja, men bröderna är också rädda ibland, svarar Aiko.',
 'Mias pappa Erik läser hellre Sagan om ringen, tre böcker av Tolkien med troll, trollkarlar och en klok alv. Där finns det en gammal profetia, och hjältarna kan inte fly från sitt öde.',
 'På kvällen ritar Mia en egen fantasyvärld. Där bor en häxa som kan förtrolla elaka människor till fåglar. – Och draken är snäll i min bok, säger hon bestämt.',
 ], [
 ch('q1', 'detail', 'När kom Bröderna Lejonhjärta ut?', ['1973', '1945', '1954', '2011'],
    'Boken kom ut 1973 och är en mycket känd svensk fantasy.',
    'この{本|ほん}は1973{年|ねん}に{出|で}ました。', correct=3),
 ch('q2', 'detail', 'Vad heter draken i boken?', ['Katla', 'Tengil', 'Nangijala', 'Lejonhjärta'],
    'Där finns det ingen magi och inga trollkarlar eller häxor, men det finns en farlig drake som heter Katla.',
    '{竜|りゅう}の{名前|なまえ}はカトラです。', correct=3),
 ch('q3', 'detail', 'Vad vill skurken Tengil?', ['Ta makten över hela riket', 'Hitta en drake', 'Bli trollkarl', 'Läsa en profetia'],
    'Han vill ta makten över hela riket, och folket i Törnrosdalen måste kämpa för sin frihet.',
    'テンギルは{王国|おうこく}{全体|ぜんたい}を{支配|しはい}したいと{思|おも}っています。', correct=1),
 tf('q4', 'detail', 'Det finns mycket magi i Nangijala.', False,
    'Där finns det ingen magi och inga trollkarlar eller häxor, men det finns en farlig drake som heter Katla.',
    'ナンギヤラには{魔法|まほう}も{魔法使|まほうつか}いもいません。'),
 tf('q5', 'inference', 'Mia vill att draken i hennes egen berättelse ska vara snäll.', True,
    '– Och draken är snäll i min bok, säger hon bestämt.',
    'ミアは「{私|わたし}の{本|ほん}では{竜|りゅう}はやさしい」と{言|い}っています。'),
 ])
conv = ('Ni pratar om fantasy och om sagornas värld.', ['Har du läst eller sett någon fantasy? Vilken?', 'Finns det drakar, troll eller häxor i sagor från ditt land?', 'Vem är den bästa skurken du vet?', 'Om du kunde använda magi, vad skulle du göra?'])
fo(236, 'fantasyns-varld', 'Fantasyns värld', 'ファンタジーの{世界|せかい}',
   'Du lär dig tala om fantasy: magiska väsen och krafter, hjältar och skurkar, och hur en fantasyberättelse ofta bygger på en kamp mellan gott och ont – med svenska och internationella exempel.',
   'ファンタジーについて{話|はな}せるようになります。{魔法|まほう}の{生|い}き{物|もの}や{力|ちから}、ヒーローと{悪役|あくやく}、そしてファンタジーの{物語|ものがたり}がよく{善悪|ぜんあく}の{戦|たたか}いの{上|うえ}に{成|な}り{立|た}っていることを、スウェーデンと{世界|せかい}の{例|れい}とともに{学|まな}びます。',
   'B2', reading, conv, tags=['litteratur', 'böcker', 'fantasy'], factSources=[{'text': 'Astrid Lindgrens Bröderna Lejonhjärta kom ut 1973.', 'source': 'Astrid Lindgren Company; Nationalencyklopedin', 'checked': '2026-11-26', 'recheck': 'aldrig'}, {'text': 'J. R. R. Tolkiens Sagan om ringen kom ut i tre delar 1954–1955.', 'source': 'Nationalencyklopedin, Tolkien', 'checked': '2026-11-26', 'recheck': 'aldrig'}])
