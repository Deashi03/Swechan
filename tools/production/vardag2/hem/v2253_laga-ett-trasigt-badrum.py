import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v2 import *

fix('s.ventilation.1', explanation={
    'sv': 'Ventilation betyder att ny luft kommer in och gammal, fuktig luft går ut, ofta genom ett litet hål i väggen eller taket. Med dålig ventilation i badrummet kan väggarna bli mögliga.',
    'ja': '「ventilation」は、よく{壁|かべ}や{天井|てんじょう}の{小|ちい}さな{穴|あな}を{通|とお}して、{新|あたら}しい{空気|くうき}が{入|はい}り、{古|ふる}い{湿|しめ}った{空気|くうき}が{出|で}ていくことです。{浴室|よくしつ}の{換気|かんき}が{悪|わる}いと、{壁|かべ}にカビが{生|は}えることがあります。'})
fix('s.fog.1', defSv='Den smala linjen mellan två plattor på väggen eller golvet, till exempel i ett badrum.',
    defJa='{浴室|よくしつ}などの{壁|かべ}や{床|ゆか}の、タイルとタイルの{間|あいだ}の{細|ほそ}い{線|せん}。',
    examples=[{'sv': 'Fogarna i duschen är svarta och mögliga.', 'ja': 'シャワーの{目地|めじ}が{黒|くろ}くなって、カビが{生|は}えています。'}])
fix('s.vattenskada.1', explanation={
    'sv': 'En vattenskada är när vatten har kommit in där det inte ska vara, till exempel från ett trasigt rör, och förstört golv, väggar eller tak. Det kan bli mycket dyrt att laga, och väggarna kan bli mögliga.',
    'ja': '「vattenskada」は、{壊|こわ}れた{管|くだ}などから{水|みず}が{入|はい}ってはいけない{所|ところ}に{入|はい}り、{床|ゆか}・{壁|かべ}・{天井|てんじょう}をだめにすることです。{修理|しゅうり}にとてもお{金|かね}がかかり、{壁|かべ}にカビが{生|は}えることもあります。'})
fix('s.rörmokare.1', defSv='En hantverkare som arbetar med rör, kranar och toaletter.',
    defJa='パイプ、{蛇口|じゃぐち}、トイレを{扱|あつか}う{職人|しょくにん}。')

reading = ('Ett nytt badrum', [
 'Per och Lena har ett gammalt hus utanför Örebro. Badrummet har dålig ventilation. Fläkten är gammal, och efter duschen är luften full av fukt. Fogarna i duschen har blivit svarta.',
 'En dag ser Lena en mörk fläck i taket i köket, som ligger under badrummet. Per ringer en rörmokare. – Ni har ett läckage under badkaret, säger han. Vatten har runnit ner i golvet i flera månader.',
 '– Är det en stor vattenskada? frågar Lena. – Ja, tyvärr. Golvet måste bytas, säger rörmokaren. Det räcker inte att reparera röret.',
 'Per ringer till sitt försäkringsbolag. De har en hemförsäkring, och försäkringen betalar en del av skadan. Men resten får de betala själva.',
 'De ber tre företag om en offert för en renovering av hela badrummet. Den första offerten är mycket dyr, men den tredje är bra. De väljer den.',
 'Renoveringen tar fem veckor. Nu har de en ny fläkt, nya plattor och vita fogar. – Det var dyrt, säger Per. Men nu kan vi duscha utan att tänka på taket.',
 ], [
  ch('q1', 'detail', 'Vad är problemet med badrummet först?', ['Det har dålig ventilation.', 'Det är för litet.', 'Det har inget fönster.', 'Det är för kallt.'],
     'Badrummet har dålig ventilation.', '{浴室|よくしつ}は{換気|かんき}が{悪|わる}いです。'),
  ch('q2', 'inference', 'Varför finns det en mörk fläck i köket?', ['Vatten har runnit ner från badrummet.', 'Någon har spillt kaffe.', 'Lampan är trasig.', 'Taket är gammalt.'],
     'Vatten har runnit ner i golvet i flera månader.', '{浴室|よくしつ}の{水|みず}もれで、{何|なん}か{月|げつ}も{水|みず}が{床|ゆか}に{流|なが}れ{込|こ}んでいたからです。'),
  tf('q3', 'detail', 'Försäkringen betalar allt.', False,
     'Men resten får de betala själva.', '{保険|ほけん}が{払|はら}うのは{一部|いちぶ}だけで、{残|のこ}りは{自分|じぶん}たちで{払|はら}います。'),
  ch('q4', 'usage', 'Varför ber de tre företag om en offert?', ['För att jämföra priser', 'För att de vill ha tre badrum', 'För att försäkringen kräver det', 'För att rörmokaren säger det'],
     'Den första offerten är mycket dyr, men den tredje är bra.', '{見積|みつ}もりを{比|くら}べて、いちばんよいものを{選|えら}ぶためです。'),
  tf('q5', 'detail', 'Renoveringen tar fem veckor.', True,
     'Renoveringen tar fem veckor.', 'リフォームには5{週間|しゅうかん}かかります。'),
 ])
conv = ('Något är trasigt i badrummet hemma.',
 ['Har du haft ett läckage hemma? Vad hände?', 'Vem ringer du när något är trasigt i badrummet?', 'Har du en hemförsäkring?', 'Hur ser ett vanligt badrum ut i Japan?'])
v2(253, 'laga-ett-trasigt-badrum', 'Laga ett trasigt badrum', '{壊|こわ}れた{浴室|よくしつ}を{直|なお}す',
   'Lär dig beskriva problem i badrummet, prata med en hantverkare och förstå vad försäkringen betalar.',
   '{浴室|よくしつ}の{問題|もんだい}を{説明|せつめい}し、{職人|しょくにん}と{話|はな}し、{保険|ほけん}で{何|なに}が{支払|しはら}われるかを{理解|りかい}できるようになります。',
   'B1', reading, conv, tags=['hem', 'badrum', 'reparation', 'försäkring'])
