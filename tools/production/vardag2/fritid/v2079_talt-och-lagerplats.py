import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v2 import *

fix('s.hemfridszon.1',
    examples=[{'sv': 'Tältet stod för nära huset, inne i hemfridszonen.', 'ja': 'テントは{家|いえ}に{近|ちか}すぎて、{私的|してき}な{区域|くいき}の{中|なか}にありました。'},
              {'sv': 'Hur stor hemfridszonen är beror på hur marken ser ut.', 'ja': '{私的|してき}な{区域|くいき}がどのくらいの{広|ひろ}さかは、{土地|とち}の{様子|ようす}によって{違|ちが}います。'}],
    explanation={'sv': 'Hemfridszonen har inget staket runt sig. Den är större på landet än där många hus står nära varandra. Ordet liknar tomt, men en tomt är den mark som hör till huset, medan hemfridszonen är det område där man inte ska störa dem som bor där, och den kan vara större än tomten.',
                 'ja': '「hemfridszon」には{柵|さく}がありません。{家|いえ}が{近|ちか}くに{並|なら}んでいるところより、{田舎|いなか}のほうが{広|ひろ}くなります。「tomt（{敷地|しきち}）」に{似|に}ていますが、{敷地|しきち}は{家|いえ}に{属|ぞく}する{土地|とち}で、「hemfridszon」は{住|す}んでいる{人|ひと}の{邪魔|じゃま}をしてはいけない{区域|くいき}のことです。{敷地|しきち}より{広|ひろ}いこともあります。'})

reading = ('En natt vid sjön', [
 'Efter fjorton kilometer kommer Kenji och Karin fram till sjön. Nu ska de leta efter en bra lägerplats. Karin vill inte sova på en campingplats, där det är många människor. Hon vill tälta i skogen, och det får man göra i Sverige, även om någon annan äger marken.',
 'Vid stranden ligger ett hus. – Vi går en bit till, säger Karin. Här är vi i hemfridszonen, och då stör vi dem som bor där. – Marken måste också vara jämn, säger hon. På en sluttning glider man ner i sovsäcken hela natten.',
 'De väljer en plats i lä bakom några stora stenar. Kenji slår upp tältet för första gången. Han trycker ner tältpinnarna i marken, men en av dem går inte ner. – Det är en sten under, säger Karin och flyttar pinnen lite.',
 'De samlar torra grenar från marken till kaffet. – Vi tar inga grenar från levande träd, säger Karin. Man får inte förstöra naturen. De stannar bara en natt. Den som vill tälta länge på samma ställe ska fråga markägaren först.',
 'Kenji sover gott i tält för första gången i sitt liv. På morgonen ska de ta ner tältet och packa ihop. Karin tittar på marken: allt ser ut som innan de kom.',
 ], [
  ch('q1', 'detail', 'Varför vill Karin inte sova på en campingplats?', ['Där är det många människor', 'Det är för dyrt', 'Den är stängd', 'Den ligger för långt bort'],
     'Karin vill inte sova på en campingplats, där det är många människor.', 'キャンプ{場|じょう}には{人|ひと}がたくさんいるので、カリンはそこで{寝|ね}たくありません。'),
  ch('q2', 'usage', 'Varför går de längre bort från huset?', ['De vill inte störa dem som bor där', 'Huset är en campingplats', 'Marken vid huset är jämn', 'Det blåser vid huset'],
     'Här är vi i hemfridszonen, och då stör vi dem som bor där.', '{家|いえ}の{近|ちか}くは{私的|してき}な{区域|くいき}なので、{住|す}んでいる{人|ひと}の{邪魔|じゃま}になります。'),
  ch('q3', 'detail', 'Varför går en tältpinne inte ner i marken?', ['Det är en sten under', 'Marken är blöt', 'Pinnen är för kort', 'Kenji trycker för lätt'],
     '– Det är en sten under, säger Karin och flyttar pinnen lite.', '{下|した}に{石|いし}があるので、ペグが{入|はい}りません。'),
  tf('q4', 'detail', 'Man får ta grenar från levande träd till elden.', False,
     '– Vi tar inga grenar från levande träd, säger Karin.', '{生|い}きている{木|き}から{枝|えだ}を{取|と}ってはいけません。'),
  tf('q5', 'inference', 'Kenji och Karin lämnar platsen lika fin som när de kom.', True,
     'Karin tittar på marken: allt ser ut som innan de kom.', '{二人|ふたり}が{去|さ}ったあと、その{場所|ばしょ}は{来|き}たときと{同|おな}じように{見|み}えます。'),
 ])
conv = ('Ni pratar om att tälta och sova ute i naturen.',
 ['Har du sovit i tält? Var och hur var det?', 'Vad tycker du om att man får tälta på någon annans mark i Sverige?', 'Hur är reglerna för att tälta i Japan?', 'Vad är viktigast när man väljer en plats för tältet?'])
v2(79, 'talt-och-lagerplats', 'Tält och lägerplats', 'テントとキャンプ{地|ち}',
   'Lär dig berätta hur man väljer en plats för tältet i naturen och vad man ska tänka på för att inte störa eller skada.',
   '{自然|しぜん}の{中|なか}でテントを{張|は}る{場所|ばしょ}の{選|えら}び{方|かた}と、{人|ひと}の{邪魔|じゃま}をしたり{自然|しぜん}を{傷|いた}めたりしないために{気|き}をつけることを{話|はな}せるようになります。',
   'B1', reading, conv, tags=['fritid', 'friluftsliv', 'allemansrätten'])
