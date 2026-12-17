import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v3 import *

reading = ('Anna och Johan målar om', [
 'Anna och Johan har köpt ett gammalt hus på landet. De har en liten son, Albin, som är ett år. Hela sommaren målar de om och gör i ordning rummen.',
 'Köket har beige väggar. – Det är tråkigt, säger Anna. Hon vill ha ljusa färger i pastell, till exempel ljusgult. Johan tycker att det låter bra. I köket står fyra gamla pinnstolar av trä, som de målar ljusblå. Albin får en ny barnstol, så att han kan sitta vid bordet med dem.',
 'Badrummet är det värsta rummet. Väggarna är turkosa, och toalettstolen är gammal och gul. – Den måste vi byta, säger Johan. Anna lägger en rutig matta på golvet och ställer en liten pall av trä bredvid handfatet. På den kan Albin stå och borsta tänderna när han blir större.',
 'Varje dag efter lunchen brukar Albin sova middag. Då jobbar Anna och Johan extra snabbt, för det är lättare att måla när han sover.',
 'På kvällarna är de mycket trötta. En morgon ringer inte väckarklockan, och de vaknar först klockan nio. – Bra, säger Johan och skrattar. Vi behövde sova länge. Det tog hela sommaren, men nu är huset ljust och fint.'],
 [ch('q1', 'detail', 'Vilken färg har väggarna i köket först?', ['Beige', 'Turkos', 'Ljusgul', 'Ljusblå'],
     'Köket har beige väggar.', '{台所|だいどころ}の{壁|かべ}は、はじめはベージュです。'),
  ch('q2', 'usage', 'Vad betyder det att Albin ”sover middag”?', ['Han sover en stund på dagen.', 'Han äter middag i sängen.', 'Han sover hela natten.', 'Han vaknar mitt i natten.'],
     'Varje dag efter lunchen brukar Albin sova middag.', '「sova middag」は、{昼間|ひるま}に{少|すこ}し{眠|ねむ}ることです。'),
  tf('q3', 'detail', 'De målar pinnstolarna ljusblå.', True,
     'I köket står fyra gamla pinnstolar av trä, som de målar ljusblå.', '{台所|だいどころ}の{木|き}の{椅子|いす}を{水色|みずいろ}に{塗|ぬ}ります。'),
  ch('q4', 'inference', 'Varför ställer Anna en pall vid handfatet?', ['Så att Albin kan stå på den när han blir större.', 'Så att hon kan sitta och måla.', 'För att den är rutig.', 'För att toalettstolen är trasig.'],
     'På den kan Albin stå och borsta tänderna när han blir större.', 'アルビンが{大|おお}きくなったら、{乗|の}って{歯|は}をみがけるようにするためです。'),
  tf('q5', 'inference', 'Johan blir arg när väckarklockan inte ringer.', False,
     '– Bra, säger Johan och skrattar.', 'ヨハンは「よかった」と{笑|わら}っているので、{怒|おこ}っていません。')])
conv = ('Ni pratar om färger och möbler hemma.',
 ['Vilka färger har du på väggarna hemma? Vilka vill du ha?', 'Tycker du om gamla möbler, som pinnstolar, eller nya?', 'Sover du middag ibland? Är det vanligt för vuxna i Japan?', 'Vilket rum hemma skulle du vilja måla om?'])
v3(162, 'nya-farger-i-det-gamla-huset', 'Nya färger i det gamla huset', '{古|ふる}い{家|いえ}に{新|あたら}しい{色|いろ}を',
   'Lär dig beskriva färger, mönster och möbler i ett hem och berätta hur du vill göra om ett rum.',
   '{家|いえ}の{色|いろ}や{模様|もよう}、{家具|かぐ}を{説明|せつめい}し、{部屋|へや}をどう{変|か}えたいかを{話|はな}せるようになります。',
   'B1', reading, conv, tags=['vardag', 'hemmet', 'inredning'])
