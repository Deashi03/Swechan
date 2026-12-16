import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fo import *

fix('s.universalgeni.1', explanation={'sv': 'Ett universalgeni kan nästan allt. Den mest kända är Leonardo da Vinci. Han målade Mona Lisa, men han studerade också människans kropp, ritade maskiner som liknade flygplan och skrev om vatten, ljus och växter. Under renässansen tyckte många att en människa borde utveckla så många förmågor som möjligt.',
    'ja': '「universalgeni」は、ほとんど{何|なん}でもできる{人|ひと}のことです。もっとも{有名|ゆうめい}な{例|れい}はレオナルド・ダ・ヴィンチです。{彼|かれ}はモナ・リザを{描|か}いただけでなく、{人体|じんたい}を{研究|けんきゅう}し、{飛行機|ひこうき}に{似|に}た{機械|きかい}を{設計|せっけい}し、{水|みず}や{光|ひかり}や{植物|しょくぶつ}について{書|か}きました。ルネサンスの{時代|じだい}には、{人間|にんげん}はできるだけ{多|おお}くの{能力|のうりょく}を{伸|の}ばすべきだと{多|おお}くの{人|ひと}が{考|かんが}えていました。'})

reading = ('Målningar, böcker och en delad kyrka', [
 'Under renässansen arbetade många stora konstnärer i Italien. Michelangelo målade stora fresker i taket i en kyrka i Rom, alltså målningar direkt på det våta taket. Han gjorde också skulpturer av sten. Flera av hans verk räknas i dag som mästerverk.',
 'Konstnärerna behövde pengar för att kunna arbeta. En mecenat, till exempel familjen Medici i Florens, betalade dem för att måla och göra skulpturer. Leonardo da Vinci kallas ofta ett universalgeni. Han målade, men han ritade också maskiner och studerade människans kropp.',
 'En viktig uppfinning var tryckpressen. Omkring 1450 började Gutenberg trycka böcker i Tyskland. Nu blev böcker billigare, och nya idéer kunde snabbt spridas i Europa.',
 'Det fick stora följder för kyrkan. År 1517 skrev munken Martin Luther i Tyskland att påven och kyrkan hade fel i flera viktiga frågor. Hans texter trycktes och lästes av tusentals människor. Så började reformationen, som delade kyrkan i västra Europa i två delar.',
 'Luther blev en förebild för andra som ville förändra kyrkan. I Sverige var Olaus Petri den viktigaste reformatorn. Under Gustav Vasa slutade den svenska kyrkan att lyda påven i Rom, och med tiden hölls gudstjänsten på svenska i stället för latin.',
 ], [
 ch('q1', 'detail', 'Vad gjorde en mecenat?', ['Betalade konstnärer för deras arbete', 'Målade fresker i kyrkor', 'Tryckte böcker', 'Ledde kyrkan i Rom'],
    'En mecenat, till exempel familjen Medici i Florens, betalade dem för att måla och göra skulpturer.',
    'パトロンは、{芸術家|げいじゅつか}が{絵|え}を{描|か}いたり{彫刻|ちょうこく}を{作|つく}ったりできるように、お{金|かね}を{払|はら}いました。'),
 ch('q2', 'usage', 'Varför kallas Leonardo da Vinci ett universalgeni?', ['Han var duktig inom många olika områden', 'Han var mycket rik', 'Han reste i hela världen', 'Han målade bara en bild'],
    'Han målade, men han ritade också maskiner och studerade människans kropp.',
    'レオナルドは{絵|え}だけでなく、{機械|きかい}の{設計|せっけい}や{人体|じんたい}の{研究|けんきゅう}など、{多|おお}くの{分野|ぶんや}で{優|すぐ}れていました。'),
 tf('q3', 'detail', 'Tryckpressen gjorde böcker dyrare.', False,
    'Nu blev böcker billigare, och nya idéer kunde snabbt spridas i Europa.',
    '{印刷機|いんさつき}のおかげで{本|ほん}は{安|やす}くなりました。'),
 ch('q4', 'inference', 'Varför kunde Luthers idéer spridas så snabbt?', ['Hans texter trycktes', 'Påven hjälpte honom', 'Han reste till alla länder', 'Han målade fresker'],
    'Hans texter trycktes och lästes av tusentals människor.',
    'ルターの{文章|ぶんしょう}は{印刷|いんさつ}されて、{何千人|なんぜんにん}もの{人|ひと}に{読|よ}まれました。'),
 tf('q5', 'inference', 'Efter reformationen följde alla länder i västra Europa fortfarande påven.', False,
    'Så började reformationen, som delade kyrkan i västra Europa i två delar.',
    '{宗教改革|しゅうきょうかいかく}によって{西|にし}ヨーロッパの{教会|きょうかい}は{二|ふた}つに{分|わ}かれ、{教皇|きょうこう}に{従|したが}わない{国|くに}も{出|で}てきました。'),
 ])
conv = ('Ni pratar om renässansens konst och om hur nya idéer sprids.',
 ['Vilket konstverk skulle du kalla ett mästerverk? Varför?', 'Finns det mecenater i dag, och vad gör de?',
  'Vilken uppfinning har betytt lika mycket som tryckpressen i vår tid?', 'Vem är en förebild för dig?'])
fo(103, 'renassansens-konst-och-reformationen', 'Renässansens konst och reformationen', 'ルネサンスの{芸術|げいじゅつ}と{宗教改革|しゅうきょうかいかく}',
   'Lär dig berätta om renässansens konstnärer och deras arbete, och förklara hur tryckpressen hjälpte reformationen att spridas.',
   'ルネサンスの{芸術家|げいじゅつか}とその{仕事|しごと}について{話|はな}し、{印刷機|いんさつき}が{宗教改革|しゅうきょうかいかく}の{広|ひろ}がりをどう{助|たす}けたかを{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['historia', 'tidigmodern tid', 'konst', 'religion'],
   factSources=[('Michelangelo målade fresker i taket i Sixtinska kapellet i Vatikanen; familjen Medici i Florens var mecenater; Gutenberg började trycka med lösa typer omkring 1450.', 'Nationalencyklopedin, artiklarna Michelangelo, Medici och Gutenberg', 'aldrig'),
    ('Reformationen började med Luthers teser 1517. I Sverige genomfördes den under Gustav Vasa, med Olaus Petri som ledande reformator; den svenska mässan kom 1531.', 'Nationalencyklopedin, artiklarna reformationen och Olaus Petri', 'aldrig')])
