import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
fix('s.himmelssfär.1', explanation={'sv': 'Förr trodde man att stjärnorna verkligen satt fast på insidan av en stor kula runt jorden. I dag vet vi att stjärnorna ligger på mycket olika avstånd, men bilden av himmelssfären är fortfarande praktisk. Man kan då beskriva var en stjärna eller planet finns med två vinklar, ungefär som när man anger en plats på en karta över jorden.',
  'ja': '{昔|むかし}の{人|ひと}は、{星|ほし}が{本当|ほんとう}に{地球|ちきゅう}を{囲|かこ}む{大|おお}きな{球|きゅう}の{内側|うちがわ}にはりついていると{考|かんが}えていました。{今|いま}では{星|ほし}までの{距離|きょり}はさまざまだとわかっていますが、{天球|てんきゅう}という{考|かんが}え{方|かた}は{今|いま}でも{便利|べんり}です。{地球|ちきゅう}の{地図|ちず}の{上|うえ}で{場所|ばしょ}を{示|しめ}すときのように、{二|ふた}つの{角度|かくど}で{星|ほし}や{惑星|わくせい}の{位置|いち}を{表|あらわ}すことができます。'})
fix('s.himmelspol.1', examples=[
 {'sv': 'En ljusstark stjärna står nästan exakt vid norra himmelspolen.', 'ja': '{明|あか}るい{星|ほし}が{一|ひと}つ、{天|てん}の{北極|ほっきょく}のほぼちょうどの{位置|いち}にあります。'},
 {'sv': 'Från Australien ser man södra himmelspolen, men där står ingen ljusstark stjärna.', 'ja': 'オーストラリアからは{天|てん}の{南極|なんきょく}が{見|み}えますが、そこには{明|あか}るい{星|ほし}はありません。'}],
 explanation={'sv': 'Himmelspolerna ligger där jordaxeln skulle träffa himmelssfären om man förlängde den. Eftersom jorden snurrar ser alla stjärnor ut att gå i cirklar runt himmelspolen under natten. På långa fotografier av natthimlen blir stjärnorna till ringar runt den. Nära norra himmelspolen står en ljusstark stjärna, och därför har man länge använt den för att hitta norr.',
  'ja': '{天|てん}の{極|きょく}は、{地軸|ちじく}をのばしたときに{天球|てんきゅう}とぶつかるところにあります。{地球|ちきゅう}が{回|まわ}っているので、{夜|よる}の{間|あいだ}、すべての{星|ほし}が{天|てん}の{極|きょく}の{周|まわ}りを{円|えん}を{描|えが}いて{動|うご}くように{見|み}えます。{長時間|ちょうじかん}{露光|ろこう}した{夜空|よぞら}の{写真|しゃしん}では、{星|ほし}が{極|きょく}を{囲|かこ}む{輪|わ}になります。{天|てん}の{北極|ほっきょく}の{近|ちか}くには{明|あか}るい{星|ほし}があるので、{昔|むかし}から{北|きた}を{知|し}るために{使|つか}われてきました。'})
reading = ('Kartan över himlen', [
 'Förr trodde man att stjärnorna satt på insidan av en stor kula runt jorden. I dag vet vi att det inte är så, men astronomer använder fortfarande den bilden, himmelssfären, för att beskriva var saker finns på himlen. Punkten rakt ovanför den som tittar kallas zenit.',
 'Om man förlänger jordaxeln ut i rymden träffar den himmelssfären i två punkter, himmelspolerna. Eftersom jorden snurrar ser alla stjärnor ut att gå i cirklar runt himmelspolen under natten. Mitt emellan himmelspolerna ligger himmelsekvatorn, rakt ovanför jordens ekvator.',
 'Under ett år ser solen ut att gå längs en bestämd väg bland stjärnorna. Den vägen kallas ekliptikan. Den lutar drygt 23 grader mot himmelsekvatorn, eftersom jordaxeln lutar. Två gånger om året korsar solen himmelsekvatorn. Den ena gången är vid vårdagjämningen i mars, när dag och natt är ungefär lika långa över hela jorden. Planeterna och månen syns också alltid nära ekliptikan.',
 'Länge trodde de flesta på en geocentrisk världsbild, där jorden låg i mitten och solen och planeterna gick runt den. Det stämde med det man såg varje dag. År 1543 beskrev Kopernikus en heliocentrisk världsbild med solen i mitten, och senare hittade Galileo stöd för den i sitt teleskop.',
 'Förr hörde astronomin ihop med astrologi, tron att stjärnorna och planeterna påverkar människors liv. I dag är de helt skilda: astronomi är en vetenskap, och astrologi är en tro. Ändå läser många sitt horoskop i tidningen eller i mobilen.'],
 [ch('q1', 'usage', 'Vad kallas punkten rakt ovanför den som tittar?', ['Zenit', 'Himmelspolen', 'Ekliptikan', 'Himmelsekvatorn'],
     'Punkten rakt ovanför den som tittar kallas zenit.', '{見|み}ている{人|ひと}の{真上|まうえ}の{点|てん}は「zenit（{天頂|てんちょう}）」です。'),
  tf('q2', 'detail', 'Stjärnorna ser ut att gå i cirklar runt himmelspolen.', True,
     'Eftersom jorden snurrar ser alla stjärnor ut att gå i cirklar runt himmelspolen under natten.', '{地球|ちきゅう}が{回|まわ}っているので、{星|ほし}は{天|てん}の{極|きょく}の{周|まわ}りを{回|まわ}るように{見|み}えます。'),
  ch('q3', 'inference', 'Varför lutar ekliptikan mot himmelsekvatorn?', ['Jordaxeln lutar', 'Solen är så stor', 'Månen drar i jorden', 'Planeterna står i vägen'],
     'Den lutar drygt 23 grader mot himmelsekvatorn, eftersom jordaxeln lutar.', '{地軸|ちじく}が{傾|かたむ}いているので、{黄道|こうどう}は{天|てん}の{赤道|せきどう}に{対|たい}して{傾|かたむ}いています。'),
  ch('q4', 'detail', 'Vem beskrev en heliocentrisk världsbild år 1543?', ['Kopernikus', 'Galileo', 'Kepler', 'Ptolemaios'],
     'År 1543 beskrev Kopernikus en heliocentrisk världsbild med solen i mitten, och senare hittade Galileo stöd för den i sitt teleskop.', '1543{年|ねん}に、コペルニクスが{太陽|たいよう}を{中心|ちゅうしん}とする{世界観|せかいかん}を{示|しめ}しました。'),
  tf('q5', 'detail', 'Astrologi är en vetenskap om himlen.', False,
     'I dag är de helt skilda: astronomi är en vetenskap, och astrologi är en tro.', '{天文学|てんもんがく}は{科学|かがく}ですが、{占星術|せんせいじゅつ}は{信仰|しんこう}の{一種|いっしゅ}です。')])
conv = ('Ni pratar om himlen, världsbilder och horoskop.',
 ['Läser du ditt horoskop ibland? Tror du på det?', 'Varför tror du att människor trodde på en geocentrisk världsbild så länge?',
  'Firar man vårdagjämningen i Japan? Hur?', 'Har du sett ett fotografi där stjärnorna blir ringar runt himmelspolen?'])
F = [('Ekliptikan lutar cirka 23,4 grader mot himmelsekvatorn. Kopernikus gav ut sin heliocentriska modell 1543.', 'Encyclopaedia Britannica, ”ecliptic”, ”Nicolaus Copernicus”', 'aldrig')]
fd(455, 'ekliptikan-och-himmelssfaren', 'Ekliptikan och himmelssfären', '{黄道|こうどう}と{天球|てんきゅう}',
   'Lär dig beskriva var saker finns på himlen och förklara skillnaden mellan olika världsbilder och mellan astronomi och astrologi.',
   '{空|そら}のどこに{何|なに}があるかを{言|い}い{表|あらわ}し、いろいろな{世界観|せかいかん}の{違|ちが}いや、{天文学|てんもんがく}と{占星術|せんせいじゅつ}の{違|ちが}いを{説明|せつめい}できるようになります。',
   'C1', reading, conv, tags=['astronomi', 'himlen'], factSources=F)
