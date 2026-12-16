import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
fix('s.ockerhyra.1', explanation={
 'sv': 'Ockerhyra betyder att någon tar mycket mer betalt för en bostad än vad som är rimligt. Det är vanligast när någon hyr ut i andra hand. Den som har betalat för hög hyra kan vända sig till hyresnämnden och få tillbaka det som var för mycket. Ordet är vardagligt; lagen talar om att hyran inte är skälig.',
 'ja': '「ockerhyra」は、{住|す}まいについて{妥当|だとう}な{額|がく}よりずっと{高|たか}いお{金|かね}を{取|と}ることです。{又貸|またが}しでよく{見|み}られます。{高|たか}すぎる{家賃|やちん}を{払|はら}った{人|ひと}は{賃貸|ちんたい}{紛争|ふんそう}{委員会|いいんかい}に{申|もう}し{立|た}てて、{多|おお}すぎた{分|ぶん}を{返|かえ}してもらうことができます。{日常的|にちじょうてき}な{言葉|ことば}で、{法律|ほうりつ}では「{家賃|やちん}が{妥当|だとう}ではない」と{言|い}います。'})
reading = ('När något går fel', [
 'I Sverige bestäms hyran för en hyresrätt efter lägenhetens bruksvärde. Det betyder att hyran ska vara ungefär lika hög som för andra lägenheter som är lika stora, lika moderna och ligger på liknande platser. Man får alltså inte ta så mycket betalt som det går. En hyra som är mycket högre än vad som är rimligt brukar kallas ockerhyra. Den som har betalat ockerhyra kan vända sig till hyresnämnden och få tillbaka pengar.',
 'Den som inte betalar hyran i tid får en hyresskuld. Det är allvarligt. Om hyresgästen inte betalar, eller till exempel hyr ut i andra hand utan lov, kan hyresrätten bli förverkad. Då har hyresgästen förlorat sin rätt att bo kvar, och hyresvärden kan säga upp avtalet.',
 'Om hyresgästen ändå inte flyttar kan det sluta med en vräkning. Hyresvärden får inte själv byta lås eller bära ut sakerna. Det krävs ett beslut, och en myndighet hjälper till. Ingen ska alltså kunna vräka en familj på egen hand. Den vanligaste orsaken till vräkningar är hyresskulder, och kommunerna försöker hjälpa familjer innan det går så långt.',
 'En annan sorts ansvar gäller skador. Skadeståndslagen från 1972 säger att den som skadar en person eller förstör en sak, med vilja eller för att hen inte har varit försiktig, ska betala skadestånd. Den som har orsakat skadan kallas skadevållare.',
 'Skadestånd är inget straff, utan en ersättning. Pengarna ska göra att den som har drabbats får det ungefär som innan, till exempel genom att betala för läkare, förlorad lön eller en ny sak. Även barn kan bli skadeståndsskyldiga, men då tar domstolen hänsyn till barnets ålder. Den som har en hund måste dessutom betala för skador som hunden orsakar, även om ägaren har varit försiktig.'],
 [ch('q1', 'detail', 'Vad bestäms hyran efter i Sverige?', ['Lägenhetens bruksvärde', 'Vad hyresvärden vill', 'Hyresgästens lön', 'Antalet personer i lägenheten'],
     'I Sverige bestäms hyran för en hyresrätt efter lägenhetens bruksvärde.', 'スウェーデンでは、{賃貸住宅|ちんたいじゅうたく}の{家賃|やちん}はアパートの{使用価値|しようかち}によって{決|き}まります。'),
  tf('q2', 'detail', 'En hyresvärd får själv byta lås om hyresgästen inte flyttar.', False,
     'Hyresvärden får inte själv byta lås eller bära ut sakerna.', '{大家|おおや}は{自分|じぶん}で{鍵|かぎ}を{替|か}えたり、{荷物|にもつ}を{運|はこ}び{出|だ}したりしてはいけません。'),
  ch('q3', 'usage', 'Någon har kört på en cykel och förstört den. Vad kallas personen som körde?', ['Skadevållare', 'Hyresgäst', 'Hyresvärd', 'Konsument'],
     'Den som har orsakat skadan kallas skadevållare.', '{損害|そんがい}を{与|あた}えた{人|ひと}は「skadevållare（{加害者|かがいしゃ}）」と{呼|よ}ばれます。'),
  tf('q4', 'inference', 'Skadestånd ska i första hand straffa den som har orsakat skadan.', False,
     'Skadestånd är inget straff, utan en ersättning.', '{損害賠償|そんがいばいしょう}は{罰|ばつ}ではなく、{償|つぐな}いです。'),
  ch('q5', 'inference', 'Varför försöker kommunerna hjälpa familjer med hyresskulder tidigt?', ['För att förebygga vräkningar', 'För att höja bruksvärdet', 'För att få skadestånd', 'För att hyra ut i andra hand'],
     'Den vanligaste orsaken till vräkningar är hyresskulder, och kommunerna försöker hjälpa familjer innan det går så långt.', '{強制退去|きょうせいたいきょ}のいちばん{多|おお}い{原因|げんいん}は{家賃|やちん}の{滞納|たいのう}なので、{自治体|じちたい}はそうなる{前|まえ}に{家族|かぞく}を{助|たす}けようとします。')])
conv = ('Ni pratar om hyror och om att ta ansvar för skador.',
 ['Är det bra att hyran bestäms efter bruksvärdet, eller borde marknaden bestämma?', 'Vad borde en kommun göra när en familj har en hyresskuld?',
  'Har du eller någon du känner fått skadestånd för något?', 'Är det rätt att en hundägare alltid ska betala för skador som hunden orsakar?'])
fd(183, 'hyra-vrakning-och-skadestand', 'Hyra, vräkning och skadestånd', '{家賃|やちん}、{強制退去|きょうせいたいきょ}、{損害賠償|そんがいばいしょう}',
   'Lär dig förstå hur hyran bestäms, vad som kan leda till att någon måste flytta och när man måste betala för en skada man har orsakat.',
   '{家賃|やちん}がどう{決|き}まるか、どんなことで{住|す}まいを{出|で}なければならなくなるか、そして{自分|じぶん}が{与|あた}えた{損害|そんがい}をいつ{償|つぐな}わなければならないかを{理解|りかい}できるようになります。',
   'C1', reading, conv, tags=['samhälle', 'juridik'])
