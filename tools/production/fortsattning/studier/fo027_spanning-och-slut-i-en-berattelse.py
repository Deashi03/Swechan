import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fo import *
fix('s.tillbakablick.1', explanation={
    'sv': 'En tillbakablick är när man ser tillbaka på det som har hänt, i tankarna eller i en text. Man kan göra en tillbakablick på året som har gått. I böcker och filmer betyder ordet en scen som visar något som hände tidigare.',
    'ja': '「tillbakablick」は、{頭|あたま}の{中|なか}や{文章|ぶんしょう}で、これまでに{起|お}きたことを{振|ふ}り{返|かえ}ることです。{過|す}ぎた{一年|いちねん}を{振|ふ}り{返|かえ}ることもできます。{本|ほん}や{映画|えいが}では、{以前|いぜん}に{起|お}きたことを{見|み}せる{回想|かいそう}シーンを{意味|いみ}します。'})
fix('s.kamp.1', examples=[{'sv': 'Boken handlar om kampen mellan två familjer.', 'ja': 'その{本|ほん}は、{二|ふた}つの{家族|かぞく}の{争|あらそ}いについての{話|はなし}です。'}])
reading = ('Hur en berättelse byggs upp', [
 'De flesta berättelser, i böcker och på film, följer samma grundform. I början får läsaren träffa personerna och se platsen. Sedan händer något som sätter igång handlingen, och spänningen börjar växa. Läsaren vill veta vad som ska hända och läser vidare.',
 'I mitten av berättelsen finns ofta en kamp mellan två sidor, till exempel mellan två familjer eller mellan en människa och naturen. Ibland tar handlingen en oväntad vändning: den som såg ut att vara en vän visar sig vara en fiende. Många författare använder också en tillbakablick för att visa något som hände långt tidigare och som förklarar varför en person gör som hon gör.',
 'Spänningen är som störst i berättelsens klimax. Det är där det som allt har handlat om till slut händer. Strax efter klimax kommer upplösningen, där läsaren får veta hur det går för personerna.',
 'Slutet kan se olika ut. Ett lyckligt slut, där allt ordnar sig, är vanligt i sagor och i filmer för barn. Ett öppet slut ger inget säkert svar, och läsaren får själv fundera på hur det går. Om en bok säljer bra kan det också komma en uppföljare, där berättelsen fortsätter.',
 'Även om handlingen är påhittad kan en berättelse säga något sant om människor. Därför läser man böcker inte bara för att de är spännande, utan också för att förstå andra människors liv.'],
 [ch('q1', 'detail', 'Var i berättelsen är spänningen som störst?', ['I klimax', 'I början', 'I upplösningen', 'I uppföljaren'],
     'Spänningen är som störst i berättelsens klimax.', 'はらはらする{気持|きも}ちがいちばん{強|つよ}くなるのは、{物語|ものがたり}のクライマックスです。'),
  tf('q2', 'detail', 'En tillbakablick visar något som hände tidigare.', True,
     'Många författare använder också en tillbakablick för att visa något som hände långt tidigare och som förklarar varför en person gör som hon gör.', '{回想|かいそう}は、ずっと{前|まえ}に{起|お}きたことを{見|み}せて、{人物|じんぶつ}の{行動|こうどう}の{理由|りゆう}を{説明|せつめい}します。'),
  ch('q3', 'usage', 'Vilket ord passar? Boken slutar utan ett säkert svar. Den har ett …', ['öppet slut', 'lyckligt slut', 'tydligt svar', 'stort klimax'],
     'Ett öppet slut ger inget säkert svar, och läsaren får själv fundera på hur det går.', 'はっきりした{答|こた}えがない{終|お}わり{方|かた}は「öppet slut（オープンエンディング）」です。'),
  tf('q4', 'inference', 'Upplösningen kommer före klimax.', False,
     'Strax efter klimax kommer upplösningen, där läsaren får veta hur det går för personerna.', '{結末|けつまつ}はクライマックスの{前|まえ}ではなく、すぐ{後|あと}に{来|き}ます。'),
  ch('q5', 'inference', 'Varför kan det vara värt att läsa en påhittad berättelse, enligt texten?', ['Den kan säga något sant om människor', 'Den är alltid spännande', 'Den har alltid ett lyckligt slut', 'Den får alltid en uppföljare'],
     'Även om handlingen är påhittad kan en berättelse säga något sant om människor.', '{話|はなし}が{作|つく}り{話|ばなし}でも、{物語|ものがたり}は{人間|にんげん}について{本当|ほんとう}のことを{伝|つた}えられます。')])
conv = ('Ni pratar om böcker och filmer som ni tycker om.',
 ['Tycker du bäst om ett lyckligt slut eller ett öppet slut? Varför?', 'Vilken film eller bok har haft en vändning som du inte väntade dig?',
  'Är uppföljare oftast lika bra som den första filmen, tycker du?', 'Vilken japansk berättelse skulle du vilja berätta för en svensk vän?'])
fo(27, 'spanning-och-slut-i-en-berattelse', 'Spänning och slut i en berättelse', '{物語|ものがたり}の{緊張感|きんちょうかん}と{結末|けつまつ}',
   'Lär dig beskriva hur en berättelse byggs upp, från den första spänningen till klimax och slutet, och tala om olika sorters slut.',
   '{物語|ものがたり}が{最初|さいしょ}の{緊張|きんちょう}からクライマックス、そして{結末|けつまつ}へとどう{組|く}み{立|た}てられるかを{説明|せつめい}し、いろいろな{終|お}わり{方|かた}について{話|はな}せるようになります。',
   'B2', reading, conv, tags=['litteratur', 'berättande'])
