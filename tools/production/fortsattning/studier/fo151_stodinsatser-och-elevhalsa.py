import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fo import *

fix('s.elevhälsa.1', defSv='De personer i skolan som arbetar med elevernas hälsa, till exempel skolsköterskan och skolläkaren.',
    defJa='{学校|がっこう}で{生徒|せいと}の{心身|しんしん}の{健康|けんこう}を{支|ささ}える{人|ひと}たち。たとえば{保健室|ほけんしつ}の{先生|せんせい}や{学校医|がっこうい}。',
    explanation={'sv': 'Elevhälsan är en grupp på skolan som ska hjälpa eleverna att må bra och lära sig. I elevhälsan finns skolsköterska, skolläkare och personal som kan mycket om hur elever mår och om elever som behöver extra stöd. Elevhälsan arbetar både med enskilda elever och med att förebygga problem för alla.',
    'ja': '「elevhälsa」は、{生徒|せいと}が{元気|げんき}に{過|す}ごし、{学|まな}べるように{助|たす}ける{学校|がっこう}のチームです。{保健室|ほけんしつ}の{先生|せんせい}、{学校医|がっこうい}、そして{生徒|せいと}の{心|こころ}の{状態|じょうたい}や{特別|とくべつ}な{支援|しえん}に{詳|くわ}しい{職員|しょくいん}がいます。{一人|ひとり}ひとりの{生徒|せいと}を{支|ささ}えるとともに、すべての{生徒|せいと}のために{問題|もんだい}を{予防|よぼう}する{仕事|しごと}もします。'})
fix('s.hälsosamtal.1', examples=[{'sv': 'Efter hälsosamtalet började han motionera mer.', 'ja': '{健康相談|けんこうそうだん}のあと、{彼|かれ}はもっと{運動|うんどう}するようになりました。'},
    {'sv': 'På hälsosamtalet pratade vi mest om hur jag sover och om stress.', 'ja': '{健康相談|けんこうそうだん}では、おもに{私|わたし}の{眠|ねむ}り{方|かた}とストレスについて{話|はな}しました。'}],
    explanation={'sv': 'Ett hälsosamtal är ett samtal där en sjuksköterska eller läkare frågar om ens mat, motion, hur man sover, stress, rökning och alkohol. Målet är inte att hitta en sjukdom, utan att hjälpa en att välja det som är bra för hälsan i framtiden. Många vårdcentraler och skolor i Sverige erbjuder hälsosamtal.',
    'ja': '「hälsosamtal」は、{看護師|かんごし}や{医師|いし}が{食事|しょくじ}・{運動|うんどう}・{睡眠|すいみん}・ストレス・{喫煙|きつえん}・アルコールについて{質問|しつもん}する{面談|めんだん}です。{目的|もくてき}は{病気|びょうき}を{見|み}つけることではなく、{将来|しょうらい}の{健康|けんこう}のためによい{選択|せんたく}ができるよう{手助|てだす}けすることです。スウェーデンでは{多|おお}くの{診療所|しんりょうじょ}や{学校|がっこう}が{健康相談|けんこうそうだん}を{行|おこな}っています。'},
    synonyms=[{'senseId': 's.hälsoundersökning.1', 'relation': 'related'}, {'senseId': 's.hälsokontroll.1', 'relation': 'related'}, {'senseId': 's.screening.1', 'relation': 'related'}],
    usageNote={'sv': 'Ett hälsosamtal är ett samtal om vanor. Vid en undersökning av hälsan tar man också prov, som blodtryck och blodprov. En rutinkontroll görs regelbundet, till exempel en gång om året.',
    'ja': '「hälsosamtal」は{習慣|しゅうかん}についての{面談|めんだん}です。{健康診断|けんこうしんだん}では、{血圧|けつあつ}の{測定|そくてい}や{血液検査|けつえきけんさ}なども{行|おこな}います。「rutinkontroll」は、たとえば{年|ねん}に{一度|いちど}など、{定期的|ていきてき}に{受|う}けるものです。'})
fix('s.kurator.1', synonyms=[{'senseId': 's.psykolog.1', 'relation': 'related'}, {'senseId': 's.logoped.1', 'relation': 'related'}],
    usageNote={'sv': 'En kurator hjälper med problem i livet genom samtal. En skolsköterska tar hand om elevernas kropp och hälsa, till exempel när någon har ont.',
    'ja': '「kurator」は{話|はな}し{合|あ}いで{生活|せいかつ}の{問題|もんだい}を{手助|てだす}けします。「skolsköterska（{保健室|ほけんしつ}の{先生|せんせい}）」は、たとえばどこかが{痛|いた}いときなど、{生徒|せいと}の{体|からだ}と{健康|けんこう}の{世話|せわ}をします。'})
fix('s.skolpsykolog.1', defSv='En person som arbetar på en skola och hjälper elever som mår dåligt eller har svårt i skolan. Hon eller han har studerat hur människor tänker och känner.',
    defJa='{学校|がっこう}で{働|はたら}き、{気分|きぶん}が{落|お}ち{込|こ}んでいたり{学校|がっこう}で{困|こま}っていたりする{生徒|せいと}を{助|たす}ける{人|ひと}。{人|ひと}の{考|かんが}え{方|かた}や{感|かん}じ{方|かた}を{学|まな}んだ{専門家|せんもんか}。')
fix('s.specialpedagog.1', examples=[{'sv': 'Specialpedagogen gav läraren tips om hur hon kunde hjälpa Emil.', 'ja': '{特別支援|とくべつしえん}の{専門家|せんもんか}は、エミルをどう{助|たす}けたらよいか{先生|せんせい}に{助言|じょげん}しました。'},
    {'sv': 'Specialpedagogen och läraren skrev en plan för stödet tillsammans.', 'ja': '{特別支援教育|とくべつしえんきょういく}の{専門家|せんもんか}と{担任|たんにん}は、{一緒|いっしょ}に{支援|しえん}の{計画|けいかく}を{書|か}きました。'}],
    explanation={'sv': 'En specialpedagog är en lärare som har läst extra om elever i behov av stöd. Specialpedagogen tar reda på vad en elev behöver, ger råd till lärarna och hjälper till att skriva en plan för stödet. En speciallärare arbetar mer direkt med eleverna och har ofta egna lektioner med dem. Båda finns ofta i elevhälsan.',
    'ja': '「specialpedagog」は、{支援|しえん}が{必要|ひつよう}な{生徒|せいと}について{追加|ついか}で{学|まな}んだ{教員|きょういん}です。{生徒|せいと}に{何|なに}が{必要|ひつよう}かを{調|しら}べ、{先生|せんせい}たちに{助言|じょげん}し、{支援|しえん}の{計画|けいかく}を{書|か}くのを{手伝|てつだ}います。「speciallärare」はもっと{直接|ちょくせつ}{生徒|せいと}と{関|かか}わり、{自分|じぶん}で{授業|じゅぎょう}をすることが{多|おお}い{教員|きょういん}です。どちらも{生徒|せいと}{支援|しえん}チームにいることがよくあります。'})
fix('s.särskilt-stöd.1', examples=[{'sv': 'Rektorn beslutade att hon ska få särskilt stöd i matematik.', 'ja': '{校長|こうちょう}は、{彼女|かのじょ}が{数学|すうがく}で{特別支援|とくべつしえん}を{受|う}けることを{決|き}めました。'},
    {'sv': 'Elevhälsan tog reda på om han behövde särskilt stöd.', 'ja': '{生徒|せいと}の{保健|ほけん}・{福祉|ふくし}チームは、{彼|かれ}に{特別支援|とくべつしえん}が{必要|ひつよう}かどうかを{調|しら}べました。'}],
    explanation={'sv': 'Särskilt stöd är hjälp som är större och pågår längre än extra anpassningar, till exempel undervisning i en liten grupp eller en elevassistent. Innan en elev får särskilt stöd ska elevhälsan ta reda på vad eleven behöver. Sedan beslutar rektorn, och stödet skrivs in i en plan.',
    'ja': '「särskilt stöd（{特別支援|とくべつしえん}）」は、{特別|とくべつ}な{配慮|はいりょ}より{大|おお}きく、{長|なが}く{続|つづ}く{支援|しえん}です。たとえば{少人数|しょうにんずう}のグループでの{授業|じゅぎょう}や、{学習支援員|がくしゅうしえんいん}がつくことです。{特別支援|とくべつしえん}を{受|う}ける{前|まえ}に、{生徒|せいと}の{保健|ほけん}・{福祉|ふくし}チームが{何|なに}が{必要|ひつよう}かを{調|しら}べます。そのあと{校長|こうちょう}が{決|き}め、{支援|しえん}は{計画|けいかく}に{書|か}かれます。'},
    synonyms=[{'senseId': 's.stödundervisning.1', 'relation': 'related'}],
    usageNote={'sv': 'Extra lektioner i ett ämne är ett av sätten att ge särskilt stöd. Särskilt stöd är namnet på allt det stöd som rektorn har beslutat om.',
    'ja': 'ある{教科|きょうか}の{授業|じゅぎょう}を{追加|ついか}で{受|う}けることは、{特別支援|とくべつしえん}の{方法|ほうほう}の{一|ひと}つです。「särskilt stöd」は、{校長|こうちょう}が{決|き}めた{支援|しえん}{全体|ぜんたい}を{指|さ}す{言葉|ことば}です。'})

reading = ('Hjälp när man behöver det', [
 'Alla elever i den svenska skolan har rätt till stöd för att må bra och lära sig. Det stödet kommer från två håll: från elevhälsan och från lärarna. I den här texten ser vi hur de arbetar och vad orden för olika sorters stöd betyder.',
 'Elevhälsan är en grupp på skolan. Där arbetar bland annat en skolsköterska, en kurator och en skolpsykolog. Skolsköterskan tar hand om elevernas kropp och hälsa. Hon träffar alla elever några gånger under skoltiden och har då ett hälsosamtal, där hon frågar om mat, motion och hur de sover. Kuratorn kan man prata med om problem i livet, och skolpsykologen hjälper elever som mår dåligt eller har svårt i skolan.',
 'Ta en elev som Oskar, som har svårt att läsa. Först gör hans lärare extra anpassningar inom den vanliga undervisningen. Oskar får lyssna på texterna och har mer tid på proven. Specialpedagogen ger läraren råd om vad som kan hjälpa honom.',
 'Om extra anpassningar inte räcker kan en elev få särskilt stöd. Då tar skolan först reda på vad eleven behöver, och sedan beslutar rektorn. Stödet skrivs in i ett åtgärdsprogram, som skolan gör tillsammans med eleven och föräldrarna. För Oskar kan det betyda att han tränar att läsa med en speciallärare två gånger i veckan.',
 'Skillnaden mellan de två sorterna av stöd är alltså viktig. Extra anpassningar är små förändringar som läraren gör utan ett formellt beslut. Särskilt stöd är större, pågår längre och kräver ett beslut. Riksdagen har beslutat att reglerna om extra anpassningar ska tas bort år 2028, men tanken är att sådant stöd ändå ska finnas i den vanliga undervisningen.',
 ], [
 ch('q1', 'detail', 'Vad gör skolsköterskan på ett hälsosamtal, enligt texten?', ['Hon frågar om mat, motion och hur de sover', 'Hon skriver ett åtgärdsprogram', 'Hon ger läraren råd', 'Hon ger extra lektioner i svenska'],
    'Hon träffar alla elever några gånger under skoltiden och har då ett hälsosamtal, där hon frågar om mat, motion och hur de sover.',
    '{健康相談|けんこうそうだん}では、{食事|しょくじ}・{運動|うんどう}・{睡眠|すいみん}について{質問|しつもん}します。'),
 ch('q2', 'detail', 'Vilken extra anpassning får Oskar?', ['Han får mer tid på proven', 'Han går i en annan skola', 'Han slipper alla prov', 'Han får en elevassistent'],
    'Oskar får lyssna på texterna och har mer tid på proven.',
    'テストの{時間|じかん}を{長|なが}くしてもらえます。'),
 tf('q3', 'detail', 'Det är rektorn som beslutar om särskilt stöd.', True,
    'Då tar skolan först reda på vad eleven behöver, och sedan beslutar rektorn.',
    '{特別支援|とくべつしえん}は{校長|こうちょう}が{決|き}めます。'),
 ch('q4', 'usage', 'Vem pratar en elev i första hand med om problem hemma?', ['Kuratorn', 'Specialläraren', 'Skolsköterskan', 'Rektorn'],
    'Kuratorn kan man prata med om problem i livet, och skolpsykologen hjälper elever som mår dåligt eller har svårt i skolan.',
    '{生活|せいかつ}の{問題|もんだい}は{相談員|そうだんいん}（kurator）に{相談|そうだん}できます。'),
 tf('q5', 'inference', 'En lärare behöver ett beslut av rektorn för att ge en elev mer tid på ett prov.', False,
    'Extra anpassningar är små förändringar som läraren gör utan ett formellt beslut.',
    'テストの{時間|じかん}を{延|の}ばすのは{特別|とくべつ}な{配慮|はいりょ}なので、{先生|せんせい}が{正式|せいしき}な{決定|けってい}なしにできます。'),
 ])
conv = ('Ni pratar om stöd i skolan.', ['Vilket stöd fick elever som hade svårt i skolan där du växte upp?', 'Vad tycker du är viktigast i ett hälsosamtal på skolan?', 'Vilka extra anpassningar kan hjälpa en elev som har svårt att koncentrera sig?', 'Vem skulle du prata med i skolan om du mådde dåligt?'])
fo(151, 'stodinsatser-och-elevhalsa', 'Stödinsatser och elevhälsa', '{学習支援|がくしゅうしえん}と{生徒|せいと}の{保健|ほけん}',
   'Du lär dig förklara vilken hjälp en elev kan få i den svenska skolan: vem i elevhälsan man vänder sig till, skillnaden mellan extra anpassningar och särskilt stöd och hur ett åtgärdsprogram fungerar.',
   'スウェーデンの{学校|がっこう}で{生徒|せいと}が{受|う}けられる{支援|しえん}を{説明|せつめい}できるようになります。{生徒|せいと}の{保健|ほけん}・{福祉|ふくし}チームの{誰|だれ}に{相談|そうだん}するか、{特別|とくべつ}な{配慮|はいりょ}と{特別支援|とくべつしえん}の{違|ちが}い、{個別支援計画|こべつしえんけいかく}のしくみがわかります。',
   'B2', reading, conv, tags=['skola', 'utbildning', 'stöd'], factSources=[{'text': 'Elevhälsan omfattar medicinska, psykologiska, psykosociala och specialpedagogiska insatser; eleverna ska ha tillgång till skolläkare, skolsköterska, psykolog och kurator och erbjudas hälsobesök.', 'source': 'Skollagen (2010:800) 2 kap. 25 och 27 §§', 'checked': '2026-12-03', 'recheck': 'årligen'}, {'text': 'Stöd ges i form av extra anpassningar inom den ordinarie undervisningen eller som särskilt stöd efter utredning och beslut av rektorn; särskilt stöd dokumenteras i ett åtgärdsprogram som kan överklagas.', 'source': 'Skollagen (2010:800) 3 kap.', 'checked': '2026-12-03', 'recheck': 'årligen'}, {'text': 'Riksdagen beslutade den 3 juni 2026 att reglerna om extra anpassningar och garantin för tidiga stödinsatser tas bort och att stödundervisning i svenska, svenska som andraspråk och matematik införs, med ikraftträdande den 1 juli 2028.', 'source': 'Prop. 2025/26:195 Förbättrat stöd i skolan; betänkande 2025/26:UbU24 (riksdagen.se)', 'checked': '2026-12-03', 'recheck': 'årligen'}])
