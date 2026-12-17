import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v3 import *

fix('s.fritera.1', defSv='Laga mat i mycket het olja, så att ytan blir hård och brun.',
    defJa='たっぷりの{熱|あつ}い{油|あぶら}で{料理|りょうり}して、{表面|ひょうめん}を{固|かた}く、{茶色|ちゃいろ}にする。')

reading = ('Kenji bjuder på japansk middag', [
 'Kenji har bjudit hem sina vänner Sara, Omar och Ingrid på japansk middag. Han har lagat mat hela eftermiddagen.',
 'Omar äter bara halal mat, så Kenji har inte köpt något fläsk. I stället panerar han kyckling i ägg och bröd och steker den. Sedan friterar han räkor och grönsaker i het olja. Det blir tempura.',
 'Först bjuder han på en liten skål natto. – Det stinker! säger Ingrid och skrattar. – Ja, men smaka, säger Kenji. Omar tar lite. – Jag känner smaken av soja, säger han. Det var inte så farligt.',
 'Sara har tagit med en sallad med krutonger. Till maten dricker Kenji och Ingrid varmt risvin. Sara och Omar dricker te. Till efterrätt finns mochi, mjukt och segt, med söta bönor inuti.',
 'Efter middagen dricker de kaffe. Ingrid doppar en skorpa i koppen, som hennes mormor alltid gjorde. – Det är en gammal svensk vana, förklarar hon. När gästerna har gått är det smulor överallt på golvet. Kenji tar fram dammsugaren och ler. Det var en mycket trevlig kväll.'],
 [ch('q1', 'inference', 'Varför har Kenji inte köpt något fläsk?', ['Omar äter bara halal mat.', 'Fläsk är för dyrt.', 'Ingrid tycker inte om fläsk.', 'Affären var stängd.'],
     'Omar äter bara halal mat, så Kenji har inte köpt något fläsk.', 'オマルはハラールの{食|た}べ{物|もの}しか{食|た}べないので、{豚肉|ぶたにく}は{買|か}っていません。'),
  ch('q2', 'detail', 'Vad gör Kenji med räkorna?', ['Han friterar dem i het olja.', 'Han panerar dem i bröd.', 'Han kokar dem i soppa.', 'Han lägger dem i salladen.'],
     'Sedan friterar han räkor och grönsaker i het olja.', 'ケンジはエビと{野菜|やさい}を{熱|あつ}い{油|あぶら}で{揚|あ}げます。'),
  ch('q3', 'usage', 'Ingrid säger att natto ”stinker”. Vad menar hon?', ['Det luktar mycket illa.', 'Det smakar mycket gott.', 'Det är för varmt.', 'Det är för segt.'],
     '– Det stinker! säger Ingrid och skrattar.', '「stinka」は、とてもいやなにおいがするという{意味|いみ}です。'),
  tf('q4', 'detail', 'Alla dricker risvin till maten.', False,
     'Sara och Omar dricker te.', 'サラとオマルはお{茶|ちゃ}を{飲|の}んでいます。'),
  tf('q5', 'inference', 'Kenji är nöjd med kvällen.', True,
     'Det var en mycket trevlig kväll.', 'ケンジは{笑|わら}っていて、とても{楽|たの}しい{夜|よる}だったと{思|おも}っています。')])
conv = ('Ni pratar om mat från olika länder och om att bjuda gäster.',
 ['Vad lagar du när du bjuder vänner på middag?', 'Vilken japansk mat tycker svenskar om, och vilken tycker de är svår?', 'Hur tänker du på gäster som inte äter allt?', 'Finns det en mat som du tycker stinker men som smakar gott?'])
v3(149, 'middag-med-tempura-och-mochi', 'Middag med tempura och mochi', '{天|てん}ぷらともちの{夕食|ゆうしょく}',
   'Lär dig berätta hur du lagar och bjuder på mat, beskriva hur den luktar och smakar och tänka på gäster som äter på olika sätt.',
   '{料理|りょうり}の{作|つく}り{方|かた}やもてなし{方|かた}を{話|はな}し、においや{味|あじ}を{説明|せつめい}して、いろいろな{食習慣|しょくしゅうかん}のお{客|きゃく}さんに{配慮|はいりょ}できるようになります。',
   'B1', reading, conv, tags=['vardag', 'mat', 'japansk mat'])
