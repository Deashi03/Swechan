import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
fix('s.schakt.1', defSv='Ett långt, smalt och rakt hål som man gräver i marken för att se vad som finns där.',
 explanation={'sv': 'Ett schakt är ett långt och smalt hål i marken, som man ofta gräver med en grävmaskin. Arkeologer gräver schakt för att snabbt se om det finns spår av människor i marken. Om man hittar något kan man sedan gräva ut ett större område. Ordet används också om djupa hål i gruvor och om det utrymme i ett hus där hissen åker upp och ner.',
 'ja': '「schakt」は、たいていショベルカーで{掘|ほ}る、{細長|ほそなが}い{溝|みぞ}です。{考古学者|こうこがくしゃ}は、{地中|ちちゅう}に{人|ひと}の{跡|あと}があるかどうかをすばやく{確|たし}かめるためにトレンチを{掘|ほ}ります。{何|なに}か{見|み}つかれば、もっと{広|ひろ}い{範囲|はんい}を{発掘|はっくつ}します。この{言葉|ことば}は{鉱山|こうざん}の{深|ふか}い{縦穴|たてあな}や、{建物|たてもの}のエレベーターの{通路|つうろ}（hisschakt）にも{使|つか}います。'})
fix('s.såll.1', explanation={'sv': 'Ett såll är ett slags stort nät i en ram, som man använder för jord. Vid en utgrävning häller man jorden i ett såll och skakar det. Jorden faller igenom nätet, men små saker som pärlor, bitar av ben och mynt blir kvar.',
 'ja': '「såll」は、{枠|わく}に{張|は}った{土|つち}のための{大|おお}きな{網|あみ}のようなものです。{発掘|はっくつ}では{土|つち}をふるいに{入|い}れてゆすります。{土|つち}は{網|あみ}を{通|とお}って{落|お}ちますが、ビーズ、{骨|ほね}のかけら、{硬貨|こうか}などの{小|ちい}さな{物|もの}は{残|のこ}ります。'})
reading = ('En sommar på utgrävningen', [
 'Yuki läser arkeologi i Uppsala. I somras fick hon vara med på sitt första fältarbete. En kommun skulle bygga nya bostäder på en åker, och där fanns spår av en gård från järnåldern.',
 'Innan bygget fick börja måste länsstyrelsen ge tillstånd. Den arkeologiska undersökningen var uppdragsarkeologi: kommunen betalade, och arkeologerna hade bara åtta veckor på sig.',
 'Först tog en grävmaskin bort den översta jorden. Den grävde långa schakt, och en arkeolog gick bredvid och tittade noga. När hon såg mörka fläckar i jorden fick maskinen stanna.',
 'Sedan började det riktiga arbetet. Yuki fick en murslev och en liten spade. Hon skrapade försiktigt bort jorden, lite i taget. Jorden som hon skrapade bort sållade hon sedan genom ett såll. I sållet hittade hon små bitar av bränt ben.',
 'Efter tre veckor kunde de frilägga golvet i ett långhus. Med en pensel borstade Yuki bort den sista jorden runt en sten. – Nu har vi grävt ut hela huset, sa Karin, som var chef för utgrävningen. – Snart byggs det bostäder här, så vi måste dokumentera allt.',
 ], [
  ch('q1', 'inference', 'Varför gjorde man utgrävningen?', ['Kommunen skulle bygga nya bostäder på platsen', 'En bonde hade hittat guld på åkern', 'Universitetet ville bygga ett museum', 'Länsstyrelsen ville sälja marken'],
     'En kommun skulle bygga nya bostäder på en åker, och där fanns spår av en gård från järnåldern.', '{市|し}がその{畑|はたけ}に{新|あたら}しい{住宅|じゅうたく}を{建|た}てる{予定|よてい}だったからです。', correct=2),
  ch('q2', 'detail', 'Vem betalade för undersökningen?', ['Kommunen', 'Universitetet', 'Länsstyrelsen', 'Yuki'],
     'Den arkeologiska undersökningen var uppdragsarkeologi: kommunen betalade, och arkeologerna hade bara åtta veckor på sig.', '{費用|ひよう}を{払|はら}ったのは{市|し}です。', correct=2),
  ch('q3', 'usage', 'Varför sållade Yuki jorden?', ['För att hitta små saker i den', 'För att jorden skulle bli renare', 'För att bygga en vägg', 'För att grävmaskinen inte kunde ta den'],
     'I sållet hittade hon små bitar av bränt ben.', 'ふるいにかけるのは、{土|つち}の{中|なか}の{小|ちい}さな{物|もの}を{見|み}つけるためです。', correct=0),
  tf('q4', 'detail', 'Grävmaskinen grävde ut hela långhuset.', False,
     'Först tog en grävmaskin bort den översta jorden.', 'ショベルカーは{上|うえ}の{土|つち}を{取|と}り{除|のぞ}いただけで、{家|いえ}は{手作業|てさぎょう}で{発掘|はっくつ}しました。'),
  tf('q5', 'inference', 'Långhuset kommer inte att finnas kvar på platsen efter utgrävningen.', True,
     'Snart byggs det bostäder här, så vi måste dokumentera allt.', 'そこにはもうすぐ{住宅|じゅうたく}が{建|た}つので、{遺跡|いせき}は{残|のこ}りません。'),
 ])
conv = ('Ni pratar om arkeologiska utgrävningar och om att gräva fram historien.',
 ['Skulle du vilja vara med på en utgrävning? Varför eller varför inte?', 'Vilket redskap tror du är viktigast för en arkeolog?', 'Är det rätt att bygga på en plats där det finns spår från förr?', 'Finns det kända utgrävningar där du kommer ifrån?'])
fd(72, 'utgravningar', 'Utgrävningar', '{発掘|はっくつ}',
   'Följ en arkeologisk utgrävning från start till slut: varför den görs, vem som beslutar och betalar, och vilka redskap arkeologerna använder när de gräver ut, sållar och frilägger.',
   '{考古学|こうこがく}の{発掘|はっくつ}を{最初|さいしょ}から{最後|さいご}までたどります。なぜ{行|おこな}うのか、{誰|だれ}が{決|き}めて{誰|だれ}が{費用|ひよう}を{払|はら}うのか、そして{考古学者|こうこがくしゃ}が{掘|ほ}ったり、ふるいにかけたり、{掘|ほ}り{出|だ}したりするときにどんな{道具|どうぐ}を{使|つか}うのかを{学|まな}びます。',
   'B2', reading, conv, tags=['arkeologi', 'kulturarv', 'utgrävning'])
