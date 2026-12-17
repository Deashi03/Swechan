import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
fix('s.sandöken.1', defSv='En öken där marken är täckt av sand, ofta med stora högar av sand som vinden har blåst ihop.',
 defJa='{地面|じめん}が{砂|すな}でおおわれた{砂漠|さばく}。{風|かぜ}が{積|つ}み{上|あ}げた{大|おお}きな{砂|すな}の{山|やま}があることが{多|おお}い。')
reading = ('Vatten i ett torrt land', [
 'Under mer än tusen år gick handelsvägar över land från Kina till länderna runt Medelhavet. De kallas i dag Sidenvägen, efter det kinesiska siden som fördes västerut. Vägarna gick genom några av de torraste områdena i Asien, och resenärerna måste planera noga var de kunde hitta vatten.',
 'Mitt i området ligger Kaspiska havet. Trots namnet är det en sjö, och det är världens största. Längre österut ligger Aralsjön, som förr också var en av världens största sjöar. Men från 1960-talet tog man allt mer vatten från floderna som rinner till sjön. Vattnet användes till bevattning av stora bomullsodlingar. Då krympte Aralsjön snabbt. Där det förr var sjöbotten finns nu en saltöken, och vinden blåser salt och damm till byarna runt omkring.',
 'Söder om Centralasien ligger Mellanöstern. Den största delen av Arabiska halvön är öken. En del av den är sandöken, och där finns sanddyner som kan vara över hundra meter höga. Vinden flyttar dem långsamt. Men stora delar av Mellanöstern är inte sand, utan sten och grus.',
 'Mellan Arabiska halvön och Iran ligger Persiska viken. Under marken runt viken finns mycket olja, och länderna där har blivit rika på den. Men det finns nästan inget sötvatten. Därför gör man dricksvatten av havsvatten, genom att ta bort saltet. Det kräver mycket energi.',
 'I hela området är vattnet alltså det viktigaste av allt. Aralsjön visar vad som kan hända när man tar för mycket.'],
 [ch('q1', 'detail', 'Varför kallas handelsvägarna Sidenvägen?', ['Efter det kinesiska siden som fördes västerut', 'Efter en stad i Kina', 'Efter ett land vid Medelhavet', 'Efter de torra områdena'],
     'De kallas i dag Sidenvägen, efter det kinesiska siden som fördes västerut.', '{西|にし}へ{運|はこ}ばれた{中国|ちゅうごく}の{絹|きぬ}にちなんで、シルクロードと{呼|よ}ばれます。'),
  tf('q2', 'detail', 'Kaspiska havet är egentligen en sjö.', True,
     'Trots namnet är det en sjö, och det är världens största.', 'カスピ{海|かい}は、{名前|なまえ}とは{違|ちが}って{世界最大|せかいさいだい}の{湖|みずうみ}です。'),
  ch('q3', 'inference', 'Varför krympte Aralsjön?', ['Man tog vatten från floderna till bevattning', 'Det regnade mer än förr', 'Sjön blev för salt', 'Vinden blåste bort vattnet'],
     'Vattnet användes till bevattning av stora bomullsodlingar. Då krympte Aralsjön snabbt.', '{川|かわ}の{水|みず}を{綿花畑|めんかばたけ}の{灌漑|かんがい}に{使|つか}ったため、アラル{海|かい}は{急速|きゅうそく}に{小|ちい}さくなりました。'),
  tf('q4', 'detail', 'Nästan hela Mellanöstern är sandöken.', False,
     'Men stora delar av Mellanöstern är inte sand, utan sten och grus.', '{中東|ちゅうとう}の{多|おお}くの{地域|ちいき}は、{砂|すな}ではなく{石|いし}や{砂利|じゃり}です。'),
  ch('q5', 'usage', 'Hur får länderna vid Persiska viken dricksvatten?', ['De tar bort saltet ur havsvatten', 'De hämtar vatten från Aralsjön', 'De använder vatten från sanddyner', 'De köper vatten från Kina'],
     'Därför gör man dricksvatten av havsvatten, genom att ta bort saltet.', '{海水|かいすい}から{塩|しお}を{取|と}り{除|のぞ}いて、{飲|の}み{水|みず}を{作|つく}ります。')])
conv = ('Ni pratar om öknar, sjöar och om vatten som en viktig resurs.',
 ['Har du varit i en öken eller sett stora sanddyner? Hur var det?', 'Vad kan man lära sig av det som hände med Aralsjön?',
  'Skulle du vilja resa längs Sidenvägen? Vilka platser skulle du besöka?', 'Hur sparar du vatten i vardagen?'])
fd(355, 'oknar-och-sjoar-langs-sidenvagen', 'Öknar och sjöar längs Sidenvägen', 'シルクロード{沿|ぞ}いの{砂漠|さばく}と{湖|みずうみ}',
   'Lär dig beskriva de torra landskapen i Centralasien och Mellanöstern och förklara varför vatten är så viktigt och hur det kan ta slut.',
   '{中央|ちゅうおう}アジアと{中東|ちゅうとう}の{乾燥|かんそう}した{風景|ふうけい}を{説明|せつめい}し、なぜ{水|みず}がそれほど{大切|たいせつ}なのか、どのようになくなることがあるのかを{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['geografi', 'Asien', 'Mellanöstern'])
