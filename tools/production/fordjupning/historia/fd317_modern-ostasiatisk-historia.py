import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
fix('s.sköldpaddsskepp.1', explanation={'sv': 'Ett sköldpaddsskepp var ett koreanskt krigsfartyg med ett tak över däcket, så att det liknade djuret i namnet. Taket hade spetsar, så att fienden inte kunde hoppa upp på fartyget, och längst fram satt ett drakhuvud. Koreas ledare till sjöss, Yi Sun-sin, använde sköldpaddsskepp mot de japanska krigsfartygen på 1590-talet.',
    'ja': '「sköldpaddsskepp」は、{甲板|かんぱん}の{上|うえ}に{屋根|やね}があり、カメのように{見|み}える{朝鮮|ちょうせん}の{軍艦|ぐんかん}、つまり{亀甲船|きっこうせん}です。{屋根|やね}にはとげがあり、{敵|てき}が{飛|と}び{乗|の}れないようになっていて、{船首|せんしゅ}には{竜|りゅう}の{頭|あたま}がついていました。1590{年代|ねんだい}、{朝鮮|ちょうせん}の{指導者|しどうしゃ}{李舜臣|りしゅんしん}が{日本|にほん}の{軍艦|ぐんかん}に{対|たい}して{使|つか}いました。'})
reading = ('Östasien från tribut till delning', [
 'Under många hundra år var Kina det starkaste landet i Östasien. Länder som Korea och Vietnam skickade tribut till Kinas kejsare för att visa respekt. I gengäld fick de handla med Kina och slapp krig.',
 'Relationen mellan Korea och Japan har ofta varit svår. På 1590-talet anföll Japan Korea två gånger. Koreas ledare till sjöss, Yi Sun-sin, vann flera slag till sjöss med sina sköldpaddsskepp, krigsfartyg med ett tak som skyddade soldaterna. År 1910 annekterade Japan Korea, och det japanska kolonialstyret varade till 1945. Under den tiden fick människorna i Korea till exempel inte använda sitt eget språk i skolan.',
 'Andra världskriget slutade i Asien med Japans kapitulation i augusti 1945. Mycket i Japan var förstört, och återuppbyggnaden tog många år. Men redan på 1960-talet hade landet blivit en av världens största ekonomier.',
 'I Kina tog ett parti som byggde på kommunism makten efter ett långt inbördeskrig, och år 1949 utropades Folkrepubliken Kina. Mellan 1966 och 1976 skakades landet av kulturrevolutionen. Mao Zedong lät unga människor angripa lärare, forskare och gamla traditioner, och många människor förföljdes eller dog.',
 'Efter 1945 delades Korea i två delar, med Sovjetunionen i norr och USA i söder. Delningen blev bestående. År 1950 anföll Nordkorea Sydkorea, och Koreakriget började. Kriget slutade 1953 utan något fredsavtal, och gränsen ligger i dag ungefär där den låg innan kriget började. Många familjer har inte kunnat träffas sedan dess.',
 ], [
  ch('q1', 'detail', 'Varför skickade Korea tribut till Kinas kejsare?', ['För att visa respekt och få handla med Kina', 'För att Korea var rikare än Kina', 'För att köpa krigsfartyg', 'För att Japan bad om det'],
     'Länder som Korea och Vietnam skickade tribut till Kinas kejsare för att visa respekt.', '{朝鮮|ちょうせん}やベトナムなどの{国|くに}は、{敬意|けいい}を{示|しめ}すために{中国|ちゅうごく}の{皇帝|こうてい}に{朝貢|ちょうこう}しました。'),
  ch('q2', 'detail', 'Hur länge varade det japanska kolonialstyret i Korea?', ['Från 1910 till 1945', 'Från 1590 till 1910', 'Från 1945 till 1953', 'Från 1949 till 1976'],
     'År 1910 annekterade Japan Korea, och det japanska kolonialstyret varade till 1945.', '1910{年|ねん}に{日本|にほん}は{韓国|かんこく}を{併合|へいごう}し、{植民地支配|しょくみんちしはい}は1945{年|ねん}まで{続|つづ}きました。'),
  tf('q3', 'detail', 'Kulturrevolutionen i Kina pågick mellan 1966 och 1976.', True,
     'Mellan 1966 och 1976 skakades landet av kulturrevolutionen.', '1966{年|ねん}から1976{年|ねん}まで、{中国|ちゅうごく}は{文化大革命|ぶんかだいかくめい}で{大|おお}きく{揺|ゆ}れました。'),
  ch('q4', 'usage', 'Vad hände med Korea efter 1945?', ['Landet delades i två delar', 'Det blev en del av Japan', 'Det blev en del av Kina', 'Det fick ett fredsavtal'],
     'Efter 1945 delades Korea i två delar, med Sovjetunionen i norr och USA i söder.', '1945{年|ねん}{以降|いこう}、{朝鮮半島|ちょうせんはんとう}は{北|きた}をソ{連|れん}、{南|みなみ}をアメリカが{占領|せんりょう}する{二|ふた}つの{部分|ぶぶん}に{分|わ}けられました。'),
  tf('q5', 'inference', 'Koreakriget slutade med att gränsen flyttades långt norrut.', False,
     'Kriget slutade 1953 utan något fredsavtal, och gränsen ligger i dag ungefär där den låg innan kriget började.', '{戦争|せんそう}は1953{年|ねん}に{平和条約|へいわじょうやく}なしで{終|お}わり、{境界線|きょうかいせん}は{今|いま}も{戦争前|せんそうまえ}とほぼ{同|おな}じ{場所|ばしょ}にあります。'),
 ])
conv = ('Ni pratar om Östasiens moderna historia.',
 ['Vad lärde du dig om Japans kolonialstyre i Korea i skolan?', 'Hur tror du att det känns att inte kunna träffa sin familj på andra sidan en gräns?', 'Vad vet du om hur Japan byggdes upp igen efter kriget?', 'Varför tror du att historien fortfarande påverkar relationerna mellan länderna i Östasien?'])
fd(317, 'modern-ostasiatisk-historia', 'Modern östasiatisk historia', '{東|ひがし}アジアの{近現代史|きんげんだいし}',
   'Lär dig berätta om viktiga händelser i Östasiens historia, från tiden då Korea skickade tribut till Kina till Koreakriget. Du kan också förklara på svenska varför Korea i dag är delat.',
   '{朝鮮|ちょうせん}が{中国|ちゅうごく}に{朝貢|ちょうこう}していた{時代|じだい}から{朝鮮戦争|ちょうせんせんそう}まで、{東|ひがし}アジアの{歴史|れきし}の{大切|たいせつ}な{出来事|できごと}について{説明|せつめい}できるようになります。また、{朝鮮半島|ちょうせんはんとう}が{今|いま}も{分断|ぶんだん}されている{理由|りゆう}を、スウェーデン{語|ご}で{話|はな}せるようになります。',
   'C1', reading, conv, tags=['historia', 'Japan', 'Korea', 'Kina'])
