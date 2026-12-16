import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
reading = ('Från gravhögar till samurajer', [
 'Från ungefär år 250 började starka klaner i Japan bygga enorma gravhögar åt sina ledare. Perioden kallas därför Kofunperioden, efter det japanska ordet för gravhög. Många av gravhögarna är nyckelhålsformade: runda i ena änden och fyrkantiga i den andra. Den största är nästan 500 meter lång.',
 'Runt flera gravhögar finns en vallgrav med vatten. På gravhögarna stod tusentals gravfigurer av bränd lera, i form av människor, hus, båtar och hästar. Ur dessa klaner växte så småningom kejsarens familj och ett japanskt rike fram.',
 'Under flera hundra år hade kejsaren och hovadeln den högsta makten. Hovadeln levde ett fint liv i huvudstaden med dikter, musik och vackra kläder. Men ute i landet blev en ny krigarklass allt starkare. Dessa krigare kallades samurajer. De arbetade för en herre och hade rätt att bära svärd.',
 'År 1192 fick ledaren Minamoto no Yoritomo titeln shogun av kejsaren. Hans regering kallas shogunatet. Kejsaren fanns kvar och var viktig för religionen och traditionen, men i praktiken styrde shogunen landet. Så fortsatte det, med olika shogunat, ända till 1867.',
 'Samurajerna skulle följa en hederskodex. En samuraj skulle vara modig och trogen mot sin herre och inte vara rädd för döden. Mycket av det vi i dag tror om samurajerna skrevs dock under en lång period av fred på 1600- och 1700-talet. Då krigade samurajerna inte längre, utan arbetade som ämbetsmän.',
 ], [
  ch('q1', 'detail', 'Vilken form har många av gravhögarna från Kofunperioden?', ['De är nyckelhålsformade', 'De är helt runda', 'De ser ut som skepp', 'De är helt fyrkantiga'],
     'Många av gravhögarna är nyckelhålsformade: runda i ena änden och fyrkantiga i den andra.', '{多|おお}くの{古墳|こふん}は{鍵穴|かぎあな}の{形|かたち}をしています。', correct=1),
  tf('q2', 'detail', 'Gravfigurerna på gravhögarna var gjorda av sten.', False,
     'På gravhögarna stod tusentals gravfigurer av bränd lera, i form av människor, hus, båtar och hästar.', '{埴輪|はにわ}は{焼|や}いた{粘土|ねんど}で{作|つく}られていました。'),
  ch('q3', 'usage', 'Vad var ett shogunat?', ['Shogunens regering', 'En gravhög', 'En samurajs svärd', 'Kejsarens palats'],
     'Hans regering kallas shogunatet.', '{将軍|しょうぐん}の{政府|せいふ}を「{幕府|ばくふ}」と{呼|よ}びます。', correct=0),
  ch('q4', 'inference', 'Vem styrde Japan i praktiken under shogunaten?', ['Shogunen', 'Kejsaren', 'Hovadeln', 'Klanerna från Kofunperioden'],
     'Kejsaren fanns kvar och var viktig för religionen och traditionen, men i praktiken styrde shogunen landet.', '{天皇|てんのう}はいましたが、{実際|じっさい}に{国|くに}を{治|おさ}めていたのは{将軍|しょうぐん}でした。', correct=3),
  tf('q5', 'inference', 'Mycket av bilden av samurajerna kommer från en tid då de inte krigade.', True,
     'Mycket av det vi i dag tror om samurajerna skrevs dock under en lång period av fred på 1600- och 1700-talet.', '{武士|ぶし}のイメージの{多|おお}くは、{戦|いくさ}のない{江戸時代|えどじだい}に{書|か}かれたものです。'),
 ])
conv = ('Du berättar för en svensk vän om Japans historia från gravhögarna till samurajerna.',
 ['Har du besökt en gravhög eller ett slott i Japan? Hur var det?', 'Varför tror du att samurajerna är så populära i filmer och spel?', 'Vad tycker du om en hederskodex som säger att man inte ska vara rädd för döden?', 'Vilka likheter ser du mellan samurajer och riddare i Europa?'])
fd(220, 'fran-gravhogar-till-samurajer', 'Från gravhögar till samurajer', '{古墳|こふん}から{侍|さむらい}へ',
   'Lär dig att på svenska berätta om Japans historia från de stora gravhögarna till samurajernas tid. Du kan förklara hur makten i landet delades mellan kejsaren, hovadeln och shogunen.',
   '{大|おお}きな{古墳|こふん}の{時代|じだい}から{武士|ぶし}の{時代|じだい}までの{日本|にほん}の{歴史|れきし}を、スウェーデン{語|ご}で{話|はな}せるようになります。{天皇|てんのう}、{公家|くげ}、{将軍|しょうぐん}の{間|あいだ}で{権力|けんりょく}がどう{分|わ}けられていたかを{説明|せつめい}できます。',
   'B2', reading, conv, tags=['historia', 'Japan', 'samurajer'])
