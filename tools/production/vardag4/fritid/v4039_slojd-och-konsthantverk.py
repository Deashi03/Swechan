import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v4 import *
fix('s.konsthantverk.1',
    defSv='Föremål som en konstnär har gjort för hand och som både går att använda och är vackra att titta på, till exempel av glas, keramik eller tyg.',
    defJa='{手|て}で{作|つく}られた、{使|つか}えて{芸術的|げいじゅつてき}でもある{品|しな}。ガラス、{焼|や}き{物|もの}、{布|ぬの}など。',
    explanation={
    'sv': 'Konsthantverk är saker som en konstnär har gjort för hand, ofta i en ateljé, och där formen är lika viktig som funktionen: en skål av glas, ett halsband av silver eller en bild av tyg. Hantverk är ett bredare ord som också kan betyda praktiskt arbete, och hemslöjd bygger mer på gamla traditioner från landsbygden.',
    'ja': '「konsthantverk」は、{芸術家|げいじゅつか}がたいていアトリエで{手|て}で{作|つく}ったもので、{形|かたち}が{機能|きのう}と{同|おな}じくらい{大切|たいせつ}なものです。ガラスの{器|うつわ}、{銀|ぎん}のネックレス、{布|ぬの}で{作|つく}った{絵|え}などです。「hantverk」はもっと{広|ひろ}い{言葉|ことば}で{実用的|じつようてき}な{仕事|しごと}も{表|あらわ}し、「hemslöjd」は{田舎|いなか}の{古|ふる}い{伝統|でんとう}に{基|もと}づいています。'})
fix('s.hemslöjd.1', examples=[
    {'sv': 'Den här mössan är svensk hemslöjd.', 'ja': 'この{帽子|ぼうし}はスウェーデンの{民芸品|みんげいひん}です。'}])
fix('s.slöjda.1', defSv='Göra saker för hand av trä, metall eller tyg, till exempel i skolan.')
fix('s.fernissa.1', explanation={
    'sv': 'Fernissa stryker man på som sista lager när en målning i oljefärg har torkat helt, ofta efter flera månader. Den skyddar färgen mot smuts och ljus och gör att färgerna lyser. Man kan också stryka fernissa på trä, till exempel på en båt eller ett bord. Linolja blandar man i färgen medan man målar, men fernissa kommer ovanpå.',
    'ja': 'ワニスは、{油絵|あぶらえ}が{完全|かんぜん}に{乾|かわ}いてから、たいてい{何|なん}か{月|げつ}もあとに、{最後|さいご}の{層|そう}として{塗|ぬ}ります。{汚|よご}れや{光|ひかり}から{絵|え}の{具|ぐ}を{守|まも}り、{色|いろ}を{鮮|あざ}やかに{見|み}せます。ボートやテーブルなど、{木|き}にも{塗|ぬ}ることができます。{亜麻仁油|あまにゆ}（linolja）は{描|か}きながら{絵|え}の{具|ぐ}に{混|ま}ぜますが、ワニスはいちばん{上|うえ}に{塗|ぬ}ります。'})
fix('s.stilleben.1', examples=[
    {'sv': 'Vi tecknar ett stilleben med äpplen och en flaska.', 'ja': 'リンゴとびんの{静物画|せいぶつが}を{描|か}きます。'},
    {'sv': 'Museet har en hel sal med stilleben från 1600-talet.', 'ja': 'その{美術館|びじゅつかん}には、{一六〇〇年代|せんろっぴゃくねんだい}の{静物画|せいぶつが}だけの{展示室|てんじしつ}があります。'}])
fix('s.platt-tak.1', examples=[
    {'sv': 'Många moderna hus har platta tak.', 'ja': '{現代的|げんだいてき}な{家|いえ}の{多|おお}くは{平屋根|ひらやね}です。'}])
reading = ('Johans kreativa höst', [
 'Johan arbetar på kontor, men på fritiden vill han göra saker med händerna. I skolan tyckte han om att slöjda, och nu har han börjat igen. I höstas gick han på en kurs i en butik som säljer hemslöjd. Där lärde han sig göra en skål av trä.',
 'Kursledaren, Elin, är snickare. Hon berättar att hon gjorde en stol som gesällprov när hon var ung. – Fem erfarna snickare tittade på varje del, säger hon. Det var den svåraste dagen i mitt liv.',
 'På kvällarna går Johan också på en målarkurs. Första veckan målar de ett stilleben med äpplen, en flaska och en blå skål. Andra veckan poserar en modell, och de målar henne. När Johans första tavla är torr stryker han på fernissa.',
 'I oktober reser Johan till Småland och besöker ett glasbruk. Han tittar på när de gör glas för hand. I butiken finns mycket konsthantverk, och han köper ett litet fat i grönt glas.',
 'Hemma sätter han upp en tavelkrok och hänger upp sin tavla. Från fönstret ser han grannens nya hus med platt tak. – Det ska jag måla nästa gång, tänker han.'],
 [ch('q1', 'detail', 'Vad lärde sig Johan på kursen i hemslöjdsbutiken?', ['Att göra en skål av trä', 'Att måla med oljefärg', 'Att göra glas', 'Att sy en mössa'],
     'Där lärde han sig göra en skål av trä.', '{民芸品|みんげいひん}の{店|みせ}の{講座|こうざ}で、{木|き}の{器|うつわ}の{作|つく}り{方|かた}を{習|なら}いました。'),
  tf('q2', 'inference', 'Elin tyckte att gesällprovet var lätt.', False,
     'Det var den svåraste dagen i mitt liv.', 'エリンは「{人生|じんせい}でいちばん{大変|たいへん}な{日|ひ}だった」と{言|い}っています。'),
  ch('q3', 'usage', 'Vad gör modellen när hon poserar?', ['Hon sitter eller står stilla så att de kan måla henne.', 'Hon målar en tavla.', 'Hon visar hur man gör glas.', 'Hon säljer konsthantverk.'],
     'Andra veckan poserar en modell, och de målar henne.', '「posera」は、{絵|え}を{描|か}いてもらうために、{決|き}まった{姿勢|しせい}をとることです。'),
  ch('q4', 'detail', 'Vad köper Johan på glasbruket?', ['Ett litet fat i grönt glas', 'En blå skål', 'En tavla', 'En flaska'],
     'I butiken finns mycket konsthantverk, och han köper ett litet fat i grönt glas.', '{緑|みどり}のガラスの{小|ちい}さなお{皿|さら}を{買|か}います。'),
  tf('q5', 'inference', 'Johan vill fortsätta måla.', True,
     '– Det ska jag måla nästa gång, tänker han.', '「{次|つぎ}はあれを{描|か}こう」と{思|おも}っているので、まだ{描|か}き{続|つづ}けたいのです。')])
conv = ('Ni pratar om hantverk, konst och att göra saker med händerna.',
 ['Vad tycker du om att göra med händerna?', 'Finns det hemslöjd eller konsthantverk som är typiskt för Japan?',
  'Har du målat eller tecknat något? Vad?', 'Vilket hantverk skulle du vilja lära dig?'])
v4(39, 'slojd-och-konsthantverk', 'Slöjd och konsthantverk', '{手工芸|しゅこうげい}と{美術工芸|びじゅつこうげい}',
   'Lär dig berätta om hantverk och konst som du gör på fritiden, och förstå hur hantverkare lär sig sitt yrke.',
   '{趣味|しゅみ}でする{手工芸|しゅこうげい}や{絵|え}について{話|はな}し、{職人|しょくにん}がどのように{仕事|しごと}を{身|み}につけるかがわかるようになります。',
   'B2', reading, conv, tags=['vardag', 'fritid', 'hantverk'])
