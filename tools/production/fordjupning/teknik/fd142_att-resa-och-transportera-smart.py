import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
fix('s.mikromobilitet.1', defSv='Små och lätta sätt att ta sig fram på korta resor, till exempel elsparkcyklar, cyklar och cyklar med batteri.',
 explanation={'sv': 'Mikromobilitet är ett lite formellt ord som används i nyheter och av kommuner. Det handlar om själva cyklarna och elsparkcyklarna, som är små och lätta. En mobilitetstjänst handlar i stället om tjänsten, till exempel att man hyr en elsparkcykel i en app.',
  'ja': 'マイクロモビリティは{少|すこ}しかたい{言葉|ことば}で、ニュースや{市|し}がよく{使|つか}います。{小|ちい}さくて{軽|かる}い{自転車|じてんしゃ}や{電動|でんどう}キックボードそのものを{指|さ}します。モビリティサービスのほうは、アプリで{電動|でんどう}キックボードを{借|か}りるといったサービスのことです。'})
fix('s.felparkerad.1', explanation={'sv': 'Felparkerad säger man om bilar, cyklar och elsparkcyklar som står fel, till exempel framför en dörr eller på en plats för andra. Det kan kosta mycket pengar.',
  'ja': '{車|くるま}や{自転車|じてんしゃ}、{電動|でんどう}キックボードが、ドアの{前|まえ}やほかの{人|ひと}のための{場所|ばしょ}など、{止|と}めてはいけないところにあるときに{使|つか}います。{高|たか}い{罰金|ばっきん}をとられることがあります。'})
fix('s.transportbehov.1', defSv='Hur mycket varor som behöver köras, eller hur mycket människor behöver resa.',
 explanation={'sv': 'Transportbehov är ett vanligt ord i planering och politik. Det mest energieffektiva är ofta att minska transportbehovet, till exempel genom att handla nära hemmet eller arbeta hemifrån. Godstransport är själva transporten av varor; transportbehov är hur mycket transport som behövs.',
  'ja': '{輸送|ゆそう}の{必要|ひつよう}は、{計画|けいかく}や{政治|せいじ}でよく{使|つか}う{言葉|ことば}です。いちばんエネルギー{効率|こうりつ}がよいのは、{家|いえ}の{近|ちか}くで{買|か}い{物|もの}をしたり{在宅勤務|ざいたくきんむ}をしたりして、{輸送|ゆそう}の{必要|ひつよう}そのものを{減|へ}らすことです。{貨物輸送|かもつゆそう}は{物|もの}を{運|はこ}ぶこと{自体|じたい}で、{輸送|ゆそう}の{必要|ひつよう}はどれだけ{運|はこ}ぶ{必要|ひつよう}があるかです。'})
reading = ('Nya sätt att resa i staden', [
 'I många städer har det blivit vanligt att hyra en elsparkcykel eller en cykel för en kort resa. Sådana små och lätta sätt att ta sig fram kallas mikromobilitet. Man laddar ner en app, hittar en cykel på kartan och låser upp den med mobilen. Oftast betalar man ett minutpris, så en kort resa blir billig men en lång kan bli dyr.',
 'Elsparkcyklarna har också skapat problem. En felparkerad elsparkcykel kan stå mitt på en gångväg och vara farlig för personer som ser dåligt eller har svårt att gå. Därför har flera kommuner infört regler om var man får lämna dem.',
 'Bilen behövs ofta, särskilt utanför städerna, men den kan användas på ett bättre sätt. Vid samåkning åker flera personer som ska åt samma håll i samma bil. På landsbygden, där det bor få människor, finns ofta anropsstyrd trafik. Då kör bussen eller taxin bara när någon har bokat en resa i förväg.',
 'Även företag försöker planera bättre. Ett åkeri som kör varor åt butiker kan spara mycket energi om lastbilarna är fulla och tar kortaste vägen. Det mest effektiva är ändå att minska transportbehovet, till exempel genom att samla leveranserna till färre dagar.',
 'Allt det här kräver god planering. En vag plan, som att ”folk ska åka mindre bil”, hjälper inte mycket. En detaljerad plan visar i stället vilka vägar, tider och tjänster som ska ändras, och hur man ska veta om det fungerar.'],
 [ch('q1', 'detail', 'Hur låser man upp en elsparkcykel som man hyr?', ['Med mobilen', 'Med en nyckel från kommunen', 'Med ett kort från banken', 'Man ringer till ett åkeri'],
     'Man laddar ner en app, hittar en cykel på kartan och låser upp den med mobilen.', 'アプリをダウンロードし、{地図|ちず}で{自転車|じてんしゃ}を{見|み}つけて、スマホでロックを{解除|かいじょ}します。'),
  tf('q2', 'detail', 'Anropsstyrd trafik kör bara när någon har bokat en resa.', True,
     'Då kör bussen eller taxin bara när någon har bokat en resa i förväg.', 'デマンド{交通|こうつう}は、{前|まえ}もって{予約|よやく}があるときだけ{走|はし}ります。'),
  ch('q3', 'usage', 'Vad kallas det när flera personer som ska åt samma håll åker i samma bil?', ['Samåkning', 'Mikromobilitet', 'Anropsstyrd trafik', 'Minutpris'],
     'Vid samåkning åker flera personer som ska åt samma håll i samma bil.', '{同|おな}じ{方向|ほうこう}に{行|い}く{人|ひと}たちが{一台|いちだい}の{車|くるま}に{乗|の}ることを{相乗|あいの}りといいます。'),
  tf('q4', 'inference', 'Med minutpris lönar det sig mest att hyra en elsparkcykel för långa resor.', False,
     'Oftast betalar man ett minutpris, så en kort resa blir billig men en lång kan bli dyr.', '{分単位|ふんたんい}の{料金|りょうきん}なので、{短|みじか}い{移動|いどう}は{安|やす}いですが、{長|なが}い{移動|いどう}は{高|たか}くなります。'),
  ch('q5', 'inference', 'Varför är felparkerade elsparkcyklar ett problem?', ['De kan vara farliga för den som ser dåligt', 'De gör att minutpriset blir högre', 'De ökar transportbehovet för åkerier', 'De går inte att låsa upp'],
     'En felparkerad elsparkcykel kan stå mitt på en gångväg och vara farlig för personer som ser dåligt eller har svårt att gå.', '{歩道|ほどう}の{真|ま}ん{中|なか}に{置|お}かれたキックボードは、{目|め}の{不自由|ふじゆう}な{人|ひと}や{歩行器|ほこうき}を{使|つか}う{人|ひと}にとって{危|あぶ}ないことがあります。')])
conv = ('Ni pratar om hur man reser i staden och på landet.',
 ['Har du hyrt en elsparkcykel eller en cykel med en app? Hur var det?', 'Hur tar sig folk till jobbet där du bor?',
  'Vad tycker du att kommunen ska göra med felparkerade elsparkcyklar?', 'Skulle du kunna tänka dig samåkning till jobbet? Varför eller varför inte?'])
fd(142, 'att-resa-och-transportera-smart', 'Att resa och transportera smart', '{賢|かしこ}く{移動|いどう}し、{運|はこ}ぶ',
   'Lär dig berätta om nya sätt att resa i staden och på landet, diskutera problem med hyrda elsparkcyklar och förklara hur man kan minska transporterna.',
   '{町|まち}や{田舎|いなか}での{新|あたら}しい{移動|いどう}の{方法|ほうほう}について{話|はな}し、レンタルの{電動|でんどう}キックボードの{問題|もんだい}を{話|はな}し{合|あ}い、{輸送|ゆそう}を{減|へ}らす{方法|ほうほう}を{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['transport'])
