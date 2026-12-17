import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
fix('s.tuvtåtel.1', examples=[
 {'sv': 'Korna äter inte tuvtåteln på ängen.', 'ja': '{牛|うし}たちは{草地|くさち}のヒロハノコメススキを{食|た}べません。'},
 {'sv': 'Den blöta marken vid sjön var full av stora tuvor av tuvtåtel.', 'ja': '{湖|みずうみ}のそばのじめじめした{地面|じめん}は、ヒロハノコメススキの{大|おお}きな{株|かぶ}でいっぱいでした。'}])
reading = ('Ängen förr och nu', [
 'En äng är en öppen mark där gräs och blommor växer. Förr var ängen en viktig del av bondens år. På sommaren gjorde man slåtter: man slog gräset med en lie och hängde upp det på en hässja, där det fick torka i solen. Höet blev mat åt korna under den långa vintern.',
 'På en gammal äng kan det växa väldigt många olika arter på en liten yta. Många ängsväxter är gräs. Vårbrodd blommar tidigt på våren, och när den torkar luktar den gott av hö. Ängsgröe växer både på ängar och i gräsmattor. På blöt mark bildar tuvtåteln stora, höga tuvor med vassa blad.',
 'Klöver är också vanliga ängsväxter. Rödklöver har rosaröda blommor som humlor tycker om, och vitklöver växer ofta lågt i gräsmattan. Klöver är bra för jorden, eftersom bakterier i rötterna tar kväve från luften och gör det till näring.',
 'Alla gräs är inte välkomna. Kvickrot är ett svårt ogräs i trädgårdar och på åkrar. Den har vita utlöpare under jorden, och om man gräver upp den kan en liten bit som blir kvar bli en ny växt.',
 'I dag är gamla ängar sällsynta. När ingen gör slåtter längre växer buskar och träd upp, och de små blommorna försvinner. Därför hjälper många föreningar till att slå ängarna på det gamla sättet, ofta med lie.'],
 [ch('q1', 'detail', 'Vad gjorde man med gräset vid slåttern förr?', ['Man hängde det på en hässja så att det torkade', 'Man brände det på ängen', 'Man sålde det i staden', 'Man lät det ligga kvar på marken'],
     'På sommaren gjorde man slåtter: man slog gräset med en lie och hängde upp det på en hässja, där det fick torka i solen.', '{夏|なつ}には{大鎌|おおがま}で{草|くさ}を{刈|か}り、{稲架|はさ}にかけて{日|ひ}に{当|あ}てて{乾|かわ}かしました。'),
  tf('q2', 'detail', 'Vårbrodd luktar som hö när den torkar.', True,
     'Vårbrodd blommar tidigt på våren, och när den torkar luktar den gott av hö.', 'ハルガヤは{春|はる}の{早|はや}い{時期|じき}に{花|はな}を{咲|さ}かせ、{乾|かわ}くと{干|ほ}し{草|くさ}のいい{香|かお}りがします。'),
  ch('q3', 'inference', 'Varför är klöver bra för jorden?', ['Bakterier i rötterna gör kväve från luften till näring', 'Humlorna gör jorden bättre', 'Den har vita utlöpare under jorden', 'Den torkar snabbt i solen'],
     'Klöver är bra för jorden, eftersom bakterier i rötterna tar kväve från luften och gör det till näring.', 'クローバーの{根|ね}にいる{細菌|さいきん}が{空気|くうき}{中|ちゅう}の{窒素|ちっそ}を{取|と}り{込|こ}み、{栄養|えいよう}に{変|か}えるからです。'),
  ch('q4', 'usage', 'Varför är det svårt att ta bort kvickrot?', ['En liten bit som blir kvar kan bli en ny växt', 'Den har vassa blad', 'Den växer bara på blöt mark', 'Den blommar tidigt på våren'],
     'Den har vita utlöpare under jorden, och om man gräver upp den kan en liten bit som blir kvar bli en ny växt.', 'シバムギには{地下|ちか}に{白|しろ}いほふく{茎|けい}があり、{掘|ほ}り{出|だ}しても{残|のこ}った{小|ちい}さなかけらから{新|あたら}しい{株|かぶ}が{育|そだ}ちます。'),
  tf('q5', 'inference', 'Om ingen gör slåtter får ängen fler små blommor.', False,
     'När ingen gör slåtter längre växer buskar och träd upp, och de små blommorna försvinner.', '{草刈|くさか}りをしなくなると{低木|ていぼく}や{木|き}が{育|そだ}ち、{小|ちい}さな{花|はな}は{消|き}えてしまいます。')])
conv = ('Ni pratar om ängar, blommor och gräs.',
 ['Vilka blommor känner du igen på en svensk äng?', 'Har du prövat att slå gräs med en lie?',
  'Har du kvickrot eller andra ogräs i en trädgård eller på en balkong? Vad gör du åt det?', 'Varför tror du att människor vill rädda gamla ängar?'])
fd(310, 'angsvaxter', 'Ängsväxter', '{草地|くさち}の{植物|しょくぶつ}',
   'Lär dig känna igen några vanliga gräs och blommor på en äng och förklara hur slåtter förr gav hö och varför ängarna behöver människor.',
   '{草地|くさち}によく{見|み}られる{草|くさ}や{花|はな}を{見分|みわ}け、{昔|むかし}の{草刈|くさか}りがどのように{干|ほ}し{草|くさ}を{生|う}み、なぜ{草地|くさち}には{人|ひと}の{手|て}が{必要|ひつよう}なのかを{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['biologi', 'växter'])
