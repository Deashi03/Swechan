import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fo import *
fix('s.samhällsvetenskapsprogram.1', defSv='En högskoleförberedande utbildning på gymnasiet där man läser mycket om samhället, historia och språk.',
    examples=[{'sv': 'Samhällsvetenskapsprogrammet är en av de mest populära utbildningarna.', 'ja': '{社会科学|しゃかいかがく}プログラムは、{最|もっと}も{人気|にんき}のある{課程|かてい}の{一|ひと}つです。'}])
fix('s.introduktionsprogram.1', defSv='En utbildning på gymnasiet för elever som inte är behöriga till ett nationellt program, till exempel för att de är nya i Sverige.')
fix('s.meritvärde.1', explanation={
    'sv': 'Meritvärdet räknas ut från slutbetygen i årskurs 9. Varje betyg har ett värde, och man lägger ihop värdena för de bästa betygen. När för många söker samma utbildning kommer de elever in som har högst meritvärde. Därför tänker många elever på sitt meritvärde i nian.',
    'ja': '「meritvärde」は、9{年生|ねんせい}の{最終|さいしゅう}{成績|せいせき}から{計算|けいさん}されます。それぞれの{成績|せいせき}に{点数|てんすう}があり、よい{成績|せいせき}の{点数|てんすう}を{足|た}していきます。{同|おな}じ{課程|かてい}に{希望者|きぼうしゃ}が{多|おお}すぎるときは、{点数|てんすう}の{高|たか}い{生徒|せいと}から{合格|ごうかく}します。そのため、9{年生|ねんせい}の{多|おお}くの{生徒|せいと}が{自分|じぶん}の「meritvärde」を{気|き}にしています。'})
fix('s.gymnasiegemensamt-ämne.1', defSv='Ett ämne som alla elever på gymnasiet läser, till exempel svenska, engelska och matematik.',
    defJa='{高校|こうこう}のすべての{生徒|せいと}が{学|まな}ぶ{科目|かもく}。たとえばスウェーデン{語|ご}、{英語|えいご}、{数学|すうがく}。',
    explanation={'sv': 'De gymnasiegemensamma ämnena läser man oavsett vilken utbildning man går. Dit hör svenska, engelska, matematik, historia, religionskunskap, naturkunskap och idrott och hälsa. På ett yrkesprogram läser man mindre av dessa ämnen än på en högskoleförberedande utbildning.',
                 'ja': '「gymnasiegemensamt ämne」は、どの{課程|かてい}に{通|かよ}っていても{学|まな}ぶ{科目|かもく}です。スウェーデン{語|ご}、{英語|えいご}、{数学|すうがく}、{歴史|れきし}、{宗教|しゅうきょう}、{自然科学|しぜんかがく}{概論|がいろん}、{保健体育|ほけんたいいく}がこれにあたります。{職業|しょくぎょう}プログラムでは、{大学進学|だいがくしんがく}{向|む}けの{課程|かてい}よりも、これらの{科目|かもく}を{学|まな}ぶ{量|りょう}が{少|すく}なくなります。'})
fix('s.individuellt-val.1', defSv='Ämnen på gymnasiet som eleven själv får välja, utöver de ämnen som hör till hennes eller hans utbildning.',
    defJa='{生徒|せいと}が、{自分|じぶん}の{課程|かてい}の{科目|かもく}のほかに{自由|じゆう}に{選|えら}べる{高校|こうこう}の{科目|かもく}。')
fix('s.arbetsplatsförlagt-lärande.1', examples=[
    {'sv': 'Han har arbetsplatsförlagt lärande på en verkstad som lagar bilar.', 'ja': '{彼|かれ}は{車|くるま}を{修理|しゅうり}する{工場|こうじょう}で{職場実習|しょくばじっしゅう}をしています。'},
    {'sv': 'Under det arbetsplatsförlagda lärandet fick hon hjälpa till i köket på en restaurang.', 'ja': '{職場実習|しょくばじっしゅう}の{間|あいだ}、{彼女|かのじょ}はレストランの{厨房|ちゅうぼう}で{手伝|てつだ}いをしました。'}])
fix('s.gymnasiearbete.1', examples=[
    {'sv': 'I sitt gymnasiearbete studerade hon vattnet i sjön.', 'ja': '{卒業研究|そつぎょうけんきゅう}で、{彼女|かのじょ}は{湖|みずうみ}の{水|みず}を{調|しら}べました。'},
    {'sv': 'Deras gymnasiearbete handlade om hur mycket mat som slängs i skolan.', 'ja': '{彼|かれ}らの{卒業研究|そつぎょうけんきゅう}は、{学校|がっこう}でどのくらい{食|た}べ{物|もの}が{捨|す}てられているかについてでした。'}],
    explanation={'sv': 'Gymnasiearbetet är ett eget projekt som eleven planerar och genomför under årskurs 3. På en högskoleförberedande utbildning liknar det ett litet forskningsarbete med en fråga, en undersökning och en skriftlig rapport. På ett yrkesprogram visar eleven i stället att hon eller han är redo för yrket. Man måste klara gymnasiearbetet för att få examen.',
                 'ja': '「gymnasiearbete」は、3{年生|ねんせい}のときに{生徒|せいと}が{自分|じぶん}で{計画|けいかく}して{行|おこな}うプロジェクトです。{大学進学|だいがくしんがく}{向|む}けの{課程|かてい}では、{問|と}いを{立|た}てて{調|しら}べ、レポートを{書|か}く、{小|ちい}さな{研究|けんきゅう}のようなものです。{職業|しょくぎょう}プログラムでは、その{職業|しょくぎょう}で{働|はたら}く{準備|じゅんび}ができていることを{示|しめ}します。{卒業資格|そつぎょうしかく}を{得|え}るには、これに{合格|ごうかく}しなければなりません。'})
reading = ('Hur gymnasiet fungerar', [
 'När eleverna i årskurs 9 ska söka in till gymnasiet är meritvärdet viktigt. Det räknas ut från slutbetygen. Om fler söker en utbildning än det finns platser, kommer de elever in som har högst meritvärde.',
 'Det finns olika vägar. Samhällsvetenskapsprogrammet är en av de mest populära utbildningarna. Där läser man mycket om samhället, historia och språk. Den som inte är behörig till ett nationellt program kan börja på ett introduktionsprogram. Där kan till exempel ungdomar som är nya i Sverige först lära sig svenska.',
 'Alla elever läser gymnasiegemensamma ämnen, som svenska, engelska, matematik och historia. Utöver dem finns de ämnen som hör till den egna utbildningen. Dessutom har eleverna ett individuellt val, där de själva får välja ett ämne, till exempel ett nytt språk eller musik.',
 'Hur mycket man läser mäts i gymnasiepoäng. En hel utbildning är 2 500 gymnasiepoäng. Eleverna på yrkesprogrammen har också arbetsplatsförlagt lärande. Då är de ute på en riktig arbetsplats i flera veckor och lär sig yrket tillsammans med en handledare.',
 'Under sista året gör alla elever ett gymnasiearbete, ett större eget arbete. Om eleven har klarat tillräckligt många ämnen och gymnasiearbetet, får hon en gymnasieexamen. Med den kan hon söka jobb eller studera vidare.'],
 [ch('q1', 'detail', 'Vilka elever kommer in om fler söker en utbildning än det finns platser?', ['De som har högst meritvärde', 'De som söker först', 'De som bor närmast skolan', 'De som har gått ett introduktionsprogram'],
     'Om fler söker en utbildning än det finns platser, kommer de elever in som har högst meritvärde.', '{定員|ていいん}より{希望者|きぼうしゃ}が{多|おお}いときは、{内申点|ないしんてん}のいちばん{高|たか}い{生徒|せいと}が{入|はい}れます。'),
  tf('q2', 'detail', 'Alla elever på gymnasiet läser svenska och engelska.', True,
     'Alla elever läser gymnasiegemensamma ämnen, som svenska, engelska, matematik och historia.', 'すべての{生徒|せいと}が、スウェーデン{語|ご}や{英語|えいご}などの{共通科目|きょうつうかもく}を{学|まな}びます。'),
  ch('q3', 'usage', 'Vilket ord passar? Det större egna arbetet under sista året kallas …', ['gymnasiearbete', 'gymnasiepoäng', 'meritvärde', 'individuellt val'],
     'Under sista året gör alla elever ett gymnasiearbete, ett större eget arbete.', '{最後|さいご}の{年|とし}に{取|と}り{組|く}む{大|おお}きな{課題|かだい}は「gymnasiearbete（{卒業研究|そつぎょうけんきゅう}）」です。'),
  tf('q4', 'inference', 'Den som inte är behörig till ett nationellt program kan inte gå på gymnasiet alls.', False,
     'Den som inte är behörig till ett nationellt program kan börja på ett introduktionsprogram.', '{資格|しかく}がなくても、{導入|どうにゅう}プログラムで{高校|こうこう}に{通|かよ}うことができます。'),
  ch('q5', 'inference', 'Vad gör elever på yrkesprogram som andra elever oftast inte gör?', ['De lär sig på en riktig arbetsplats', 'De läser svenska', 'De gör ett gymnasiearbete', 'De får gymnasiepoäng'],
     'Eleverna på yrkesprogrammen har också arbetsplatsförlagt lärande.', '{職業|しょくぎょう}プログラムの{生徒|せいと}は、{実際|じっさい}の{職場|しょくば}で{実習|じっしゅう}をします。')])
conv = ('Ni jämför gymnasiet i Sverige med gymnasiet i Japan.',
 ['Hur kommer man in på gymnasiet i Japan? Finns det något som liknar meritvärde?', 'Vad skulle du välja som individuellt val?',
  'Vad tycker du om att elever på yrkesprogram lär sig på en arbetsplats?', 'Vilket ämne skulle du välja för ett gymnasiearbete?'])
fo(58, 'gymnasiets-uppbyggnad', 'Gymnasiets uppbyggnad', '{高校|こうこう}のしくみ',
   'Lär dig förstå hur man kommer in på gymnasiet, vilka ämnen alla läser och vad som krävs för att få en gymnasieexamen.',
   '{高校|こうこう}への{入|はい}り{方|かた}、すべての{生徒|せいと}が{学|まな}ぶ{科目|かもく}、そして{卒業資格|そつぎょうしかく}を{得|え}るために{必要|ひつよう}なことを{理解|りかい}できるようになります。',
   'B2', reading, conv, tags=['skola', 'utbildning', 'gymnasiet'],
   factSources=[('En hel utbildning på gymnasiet är 2 500 gymnasiepoäng', 'Skolverket: gymnasieskolans program och examen', 'årligen')])
