import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fo import *

fix('s.organdonation.1',
 defSv='När man ger ett organ, till exempel ett hjärta, till en sjuk människa som behöver det.',
 defJa='{心臓|しんぞう}などの{臓器|ぞうき}を、それを{必要|ひつよう}とする{病気|びょうき}の{人|ひと}に{提供|ていきょう}すること。',
 explanation={
 'sv': 'Organdonation sker oftast efter att någon har dött, men man kan också ge vissa organ medan man lever. I Sverige kan man själv anmäla om man vill ge sina organ eller inte. Frågan väcker etiska diskussioner om samtycke och om vem som ska få ett organ först.',
 'ja': '{臓器提供|ぞうきていきょう}はたいてい{亡|な}くなった{後|あと}に{行|おこな}われますが、{一部|いちぶ}の{臓器|ぞうき}は{生|い}きている{間|あいだ}に{提供|ていきょう}することもできます。スウェーデンでは、{臓器|ぞうき}を{提供|ていきょう}するかどうかを{自分|じぶん}で{登録|とうろく}できます。{本人|ほんにん}の{同意|どうい}や、{誰|だれ}が{先|さき}に{臓器|ぞうき}を{受|う}けるかについて、{倫理的|りんりてき}な{議論|ぎろん}があります。'})
fix('s.tvång.1', synonyms=[{'senseId': 's.påtvinga.1', 'relation': 'related'}], usageNote={'sv': 'Tvång är ett substantiv. Verbet är tvinga: man tvingar någon.',
 'ja': '「tvång（{強制|きょうせい}）」は{名詞|めいし}で、{動詞|どうし}は「tvinga（{強制|きょうせい}する）」です。'})

reading = ('Inget svar är helt rätt', [
 'En spårvagn kan inte stanna och kör mot fem personer som arbetar på spåret. Du kan trycka på en knapp så att vagnen byter spår, men där står en annan person. Ska du offra en människa för att rädda fem? Det här är spårvagnsproblemet, ett känt dilemma som en filosof från England beskrev 1967.',
 'De flesta säger att de skulle trycka på knappen: fem liv är mer än ett. Men om man i stället måste knuffa ner en person från en bro för att stoppa vagnen, säger nästan alla nej. Det känns fel att använda en oskyldig människa som ett medel – precis som Kant menade.',
 'Liknande dilemman finns i verkligheten. Läkare måste ibland välja vilken patient som ska få hjälp först. Samhället måste ta ställning till organdonation. Ofta finns det inget svar som är helt rätt – man måste välja det minst onda.',
 'Andra dilemman är vardagliga. Ska man berätta om en kollega fuskar? En visselblåsare som berättar om fel på sin arbetsplats visar mod, men riskerar att förlora jobbet.',
 'Många dilemman handlar om frihet och tvång. Får samhället tvinga någon att ge ett organ, även för att rädda ett liv? De flesta säger nej, eftersom det vore ett allvarligt ingrepp i personens kropp. Här talar man om negativ frihet: rätten att ingen annan stoppar en eller tvingar en att göra något. Många frågor ligger i en gråzon. Filosofin ger inga färdiga svar, men den hjälper oss att tänka klarare.',
 ], [
 ch('q1', 'detail', 'Vad kan du göra i spårvagnsproblemet?', ['Trycka på en knapp så att vagnen byter spår', 'Stoppa vagnen med händerna', 'Ringa till polisen', 'Springa därifrån'],
    'Du kan trycka på en knapp så att vagnen byter spår, men där står en annan person.',
    'ボタンを{押|お}して、{電車|でんしゃ}の{進路|しんろ}を{切|き}り{替|か}えることができます。'),
 ch('q2', 'inference', 'Varför säger nästan alla nej när man måste knuffa ner en person från en bro?', ['Det känns fel att använda en oskyldig som ett medel', 'Bron är för hög', 'Vagnen stannar ändå', 'Fem liv är mindre än ett'],
    'Det känns fel att använda en oskyldig människa som ett medel – precis som Kant menade.',
    '{罪|つみ}のない{人|ひと}を{手段|しゅだん}として{使|つか}うのは{間違|まちが}っていると{感|かん}じるからです。'),
 tf('q3', 'detail', 'En visselblåsare riskerar att förlora jobbet.', True,
    'En visselblåsare som berättar om fel på sin arbetsplats visar mod, men riskerar att förlora jobbet.',
    '{内部告発者|ないぶこくはつしゃ}は{仕事|しごと}を{失|うしな}うおそれがあります。'),
 ch('q4', 'usage', 'Vad betyder negativ frihet enligt texten?', ['Rätten att ingen annan stoppar en eller tvingar en att göra något', 'En frihet som är dålig', 'Rätten att tvinga andra', 'Att man inte vill vara fri'],
    'Här talar man om negativ frihet: rätten att ingen annan stoppar en eller tvingar en att göra något.',
    '{消極的自由|しょうきょくてきじゆう}とは、ほかの{人|ひと}に{止|と}められたり{強制|きょうせい}されたりしない{権利|けんり}です。'),
 tf('q5', 'detail', 'Enligt texten finns det alltid ett svar som är helt rätt.', False,
    'Ofta finns det inget svar som är helt rätt – man måste välja det minst onda.',
    'まったく{正|ただ}しい{答|こた}えがないことがよくあり、いちばんましなものを{選|えら}ぶしかありません。'),
 ])
conv = ('Ni diskuterar etiska dilemman och hur man kan tänka kring dem.',
 ['Vad skulle du göra i spårvagnsproblemet, och varför?', 'När är det rätt att samhället tvingar människor att göra något?',
  'Skulle du bli visselblåsare om du såg fel på ditt jobb?', 'Vad tycker du om organdonation?'])
fo(248, 'etiska-dilemman', 'Etiska dilemman', '{倫理的|りんりてき}ジレンマ',
   'Lär dig tala om svåra etiska val, som spårvagnsproblemet, och om frihet och tvång.',
   'トロッコ{問題|もんだい}のような{難|むずか}しい{倫理的|りんりてき}{選択|せんたく}や、{自由|じゆう}と{強制|きょうせい}について{話|はな}せるようになります。',
   'B2', reading, conv, tags=['filosofi', 'etik'],
   factSources=[
    ('Spårvagnsproblemet formulerades av den brittiska filosofen Philippa Foot 1967. Varianten med bron, där man knuffar ner en person, kommer från Judith Jarvis Thomson.', 'Nationalencyklopedin och Stanford Encyclopedia of Philosophy, uppslagsordet trolley problem', 'aldrig'),
    ('Begreppet negativ frihet, frihet från tvång och ingrepp från andra, gjordes känt av Isaiah Berlin i föreläsningen Two Concepts of Liberty 1958.', 'Nationalencyklopedin, uppslagsordet Berlin, Isaiah', 'aldrig')])
