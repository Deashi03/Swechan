import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from gk import *
fix('s.lag.1', explanation={
    'sv': 'Alla måste följa en lag, också myndigheter och polisen. I Sverige är det bara riksdagen som kan stifta en lag.',
    'ja': '{法律|ほうりつ}は、{役所|やくしょ}や{警察|けいさつ}も{含|ふく}めて{全員|ぜんいん}が{守|まも}らなければなりません。スウェーデンで{法律|ほうりつ}をつくれるのは{国会|こっかい}だけです。'})
fix('s.förordning.1', defSv='En regel som man måste följa men som inte beslutas av riksdagen, till exempel en regel från EU eller från dem som styr landet.',
    defJa='{国会|こっかい}ではなく、EUや{政府|せいふ}などが{決|き}める、{守|まも}らなければならない{規則|きそく}。',
    usageNote={'sv': 'En förordning från EU gäller direkt. Andra regler från EU måste först skrivas in i varje lands egna lagar.',
               'ja': 'EUの「förordning（{規則|きそく}）」はそのまま{適用|てきよう}されます。EUのほかの{決|き}まりは、まずそれぞれの{国|くに}の{法律|ほうりつ}に{書|か}き{入|い}れなければなりません。'},
    explanation={'sv': 'En förordning från EU gäller direkt i alla medlemsländer, precis som en lag. Länderna behöver inte skriva några egna lagar för att den ska gälla. I Sverige kan också de som styr landet besluta förordningar, men de är mindre viktiga regler än riksdagens lagar.',
                 'ja': 'EUの「förordning（{規則|きそく}）」は、{法律|ほうりつ}と{同|おな}じように、すべての{加盟国|かめいこく}で{直接|ちょくせつ}{効力|こうりょく}を{持|も}ちます。{各国|かっこく}が{自分|じぶん}で{法律|ほうりつ}を{作|つく}る{必要|ひつよう}はありません。スウェーデンでは{国|くに}を{治|おさ}める{政府|せいふ}も「förordning（{政令|せいれい}）」を{決|き}めることができますが、{国会|こっかい}の{法律|ほうりつ}より{下|した}の{規則|きそく}です。'})
fix('s.lagstiftning.1', examples=[
    {'sv': 'I Sverige finns en särskild lagstiftning om alkohol.', 'ja': 'スウェーデンにはアルコールについての{特別|とくべつ}な{法律|ほうりつ}があります。'},
    {'sv': 'Politikerna vill ha en hårdare lagstiftning för att skydda miljön.', 'ja': '{政治家|せいじか}たちは、{環境|かんきょう}を{守|まも}るためにもっと{厳|きび}しい{法律|ほうりつ}を{求|もと}めています。'}])
fix('s.lagstiftare.1', explanation={
    'sv': 'Ordet lagstiftare används ofta i texter om lagar. Man skriver till exempel att lagstiftaren ville nå ett visst mål med en lag. Då menar man riksdagen, som har beslutat lagen, och inte en viss person.',
    'ja': '「lagstiftare」は{法律|ほうりつ}についての{文章|ぶんしょう}でよく{使|つか}われる{言葉|ことば}です。たとえば「{立法者|りっぽうしゃ}はこの{法律|ほうりつ}である{目的|もくてき}を{果|は}たそうとした」のように{書|か}きます。このとき{意味|いみ}するのは、{特定|とくてい}の{個人|こじん}ではなく、その{法律|ほうりつ}を{決|き}めた{国会|こっかい}です。'})
fix('s.bestämmelse.1', explanation={
    'sv': 'En lag består av många bestämmelser. Varje bestämmelse säger vad som gäller i en viss situation. Ordet används också om regler i avtal och i andra viktiga papper.',
    'ja': '{法律|ほうりつ}はたくさんの「bestämmelse（{規定|きてい}）」でできています。それぞれの{規定|きてい}は、ある{場合|ばあい}に{何|なに}が{適用|てきよう}されるかを{示|しめ}します。{契約|けいやく}やほかの{大切|たいせつ}な{書類|しょるい}の{決|き}まりにも{使|つか}います。'})
fix('s.föreskrift.1', defSv='En regel som man måste följa och som en myndighet har beslutat, när riksdagen eller de som styr landet har gett den rätt att göra det.',
    explanation={'sv': 'Föreskrifter är regler från myndigheter. En myndighet får bara besluta föreskrifter om riksdagen eller de som styr landet har gett den rätt att göra det. Föreskrifterna måste följas, precis som lagar. Ordet kan också betyda råd om vad man ska göra, till exempel läkarens föreskrifter.',
                 'ja': '「föreskrift」は{官庁|かんちょう}が{決|き}める{規則|きそく}です。{官庁|かんちょう}は、{国会|こっかい}か{政府|せいふ}から{権限|けんげん}をもらったときだけ{規則|きそく}をつくれます。{法律|ほうりつ}と{同|おな}じように、{守|まも}らなければなりません。「läkarens föreskrifter（{医師|いし}の{指示|しじ}）」のように、{何|なに}をすべきかの{指示|しじ}の{意味|いみ}でも{使|つか}います。'})
fix('s.utfärda.1', explanation={
    'sv': 'Att utfärda betyder att en myndighet eller de som styr landet officiellt ger ut något. Man utfärdar pass och körkort, men också regler som förordningar. Man säger också att en myndighet utfärdar en varning, till exempel för dåligt väder.',
    'ja': '「utfärda」は、{官庁|かんちょう}や{政府|せいふ}が{公式|こうしき}に{何|なに}かを{出|だ}すことです。パスポートや{運転免許証|うんてんめんきょしょう}のほか、{政令|せいれい}のような{規則|きそく}にも{使|つか}います。{悪天候|あくてんこう}などの{警報|けいほう}を{出|だ}すときにも「utfärda en varning」と{言|い}います。'},
    frame={'subject': 'Myndigheten', 'complement': 'ett pass'})
fix('s.författning.1', examples=[
    {'sv': 'Riksdagen och myndigheterna beslutar många nya författningar varje år.', 'ja': '{国会|こっかい}と{役所|やくしょ}は{毎年|まいとし}たくさんの{新|あたら}しい{法令|ほうれい}を{決|き}めます。'},
    {'sv': 'Alla nya författningar finns på nätet, så att alla kan läsa dem.', 'ja': '{新|あたら}しい{法令|ほうれい}はすべてインターネットにあり、だれでも{読|よ}むことができます。'}],
    explanation={'sv': 'I Sverige är författningar ett samlat ord för alla skrivna regler som man måste följa: lagar, förordningar och föreskrifter. Alla nya författningar samlas på ett ställe, så att alla kan läsa dem. I andra länder kan ordet också betyda landets grundlag, till exempel Japans författning.',
                 'ja': 'スウェーデンでは「författning」は、{法律|ほうりつ}、{政令|せいれい}、{官庁|かんちょう}の{規則|きそく}など、{文書|ぶんしょ}になった{守|まも}らなければならない{決|き}まりをまとめた{言葉|ことば}です。{新|あたら}しい{法令|ほうれい}はすべて、{誰|だれ}でも{読|よ}めるように{一|ひと}か{所|しょ}にまとめられます。ほかの{国|くに}については、「Japans författning（{日本国憲法|にほんこくけんぽう}）」のように{憲法|けんぽう}の{意味|いみ}にもなります。'})
fix('s.lagbok.1', examples=[
    {'sv': 'En ny lagbok kommer ut varje år.', 'ja': '{新|あたら}しい{法令集|ほうれいしゅう}は{毎年|まいとし}{出|で}ます。'},
    {'sv': 'Studenten slog upp regeln i lagboken.', 'ja': '{学生|がくせい}は{法令集|ほうれいしゅう}でその{規則|きそく}を{調|しら}べました。'}])
fix('s.bindande.1', explanation={
    'sv': 'Ett beslut eller ett avtal som är bindande måste följas. Man kan inte bara låta bli att följa det. Ett beslut som bara är ett råd är inte bindande. Man säger till exempel att ett köp är bindande när man har skrivit under.',
    'ja': '{拘束力|こうそくりょく}のある{決定|けってい}や{契約|けいやく}には{従|したが}わなければならず、{従|したが}わないでいることはできません。ただの{助言|じょげん}である{決定|けってい}には{拘束力|こうそくりょく}がありません。たとえば、{署名|しょめい}した{後|あと}の{購入|こうにゅう}は「bindande」だと{言|い}います。'})

reading = ('Vem bestämmer reglerna?', [
 'Kenji går en kurs om svensk lag på kvällarna. I dag pratar läraren, Anders, om skillnaden mellan lag och förordning.',
 '– Lagar stiftas av riksdagen, säger Anders. Riksdagen är alltså vår lagstiftare. Viktigast av alla lagar är de fyra grundlagarna. Det är i stället de som styr landet som utfärdar förordningar. En förordning har ofta bestämmelser om hur en lag ska användas i vardagen. Även EU kan besluta förordningar, och de gäller direkt i alla medlemsländer.',
 '– Även myndigheter kan besluta regler, fortsätter han. De kallas föreskrifter. Men en myndighet får bara göra det om riksdagen eller de som styr landet har gett den rätt till det. Ett samlat ord för lagar, förordningar och föreskrifter är författningar. Alla är bindande, så man måste följa dem.',
 'Anders visar en tjock lagbok. – Här står till exempel att alla som arbetar har rätt till semester. Enligt lag är det 25 dagar om året.',
 'Lagstiftningen ändras hela tiden. Nya lagar börjar gälla, och ibland tar riksdagen bort en lag som inte behövs längre. – Därför kommer det en ny lagbok varje år, säger Anders.'],
 [ch('q1', 'detail', 'Vem utfärdar förordningar i Sverige?', ['De som styr landet', 'Riksdagen', 'Myndigheterna', 'Polisen'],
     'Det är i stället de som styr landet som utfärdar förordningar.', '{政令|せいれい}を{出|だ}すのは、{国|くに}を{治|おさ}める{政府|せいふ}です。'),
  ch('q2', 'usage', 'Vad är författningar?', ['Ett samlat ord för lagar, förordningar och föreskrifter', 'Böcker om svensk historia', 'Förslag till nya lagar', 'Regler som bara gäller i en kommun'],
     'Ett samlat ord för lagar, förordningar och föreskrifter är författningar.', '{法律|ほうりつ}、{政令|せいれい}、{官庁|かんちょう}の{規則|きそく}をまとめて「författningar」と{言|い}います。'),
  ch('q3', 'detail', 'När får en myndighet besluta föreskrifter?', ['När riksdagen eller de som styr landet har gett den rätt till det', 'När myndigheten själv vill', 'Bara när det är val', 'Aldrig'],
     'Men en myndighet får bara göra det om riksdagen eller de som styr landet har gett den rätt till det.', '{国会|こっかい}か{政府|せいふ}が{権限|けんげん}を{与|あた}えたときだけです。'),
  tf('q4', 'detail', 'Man måste följa lagar, men inte förordningar och föreskrifter.', False,
     'Alla är bindande, så man måste följa dem.', 'どれも{拘束力|こうそくりょく}があるので、{守|まも}らなければなりません。'),
  tf('q5', 'inference', 'Lagboken ser likadan ut år efter år.', False,
     'Därför kommer det en ny lagbok varje år, säger Anders.', '{法律|ほうりつ}はいつも{変|か}わるので、{法令集|ほうれいしゅう}も{毎年|まいとし}{新|あたら}しくなります。')])
conv = ('Ni pratar om lagar och regler i Sverige och i Japan.',
 ['Vilken lag tycker du är viktigast i ditt land?', 'Vilka regler från en myndighet följer du i vardagen?',
  'Har du någon gång läst i en lagbok eller på en sida med lagar på nätet?', 'Är det bra att lagar ändras ofta? Varför eller varför inte?'])
gk(99, 'lag-och-forordning', 'Lag och förordning', '{法律|ほうりつ}と{政令|せいれい}',
   'Lär dig vem som bestämmer vilka regler i Sverige: riksdagens lagar, förordningar och myndigheternas föreskrifter, och varför alla måste följas.',
   'スウェーデンでだれがどの{規則|きそく}を{決|き}めるのか、つまり{国会|こっかい}の{法律|ほうりつ}、{政令|せいれい}、{官庁|かんちょう}の{規則|きそく}について、そしてなぜそれらすべてを{守|まも}らなければならないのかを{学|まな}びます。',
   'B2', reading, conv, tags=['juridik', 'lag'],
   factSources=[('Riksdagen stiftar lag, och regeringen beslutar förordningar. Myndigheter får meddela föreskrifter när riksdagen eller regeringen har bemyndigat dem.', 'Regeringsformen 1 kap. 4 § och 8 kap. (riksdagen.se)', 'årligen'),
                ('Sverige har fyra grundlagar: regeringsformen, successionsordningen, tryckfrihetsförordningen och yttrandefrihetsgrundlagen.', 'Regeringsformen 1 kap. 3 § (riksdagen.se)', 'årligen'),
                ('En EU-förordning gäller direkt i alla medlemsländer.', 'Fördraget om Europeiska unionens funktionssätt, artikel 288', 'årligen'),
                ('En arbetstagare har rätt till 25 semesterdagar per år.', 'Semesterlagen (1977:480) 4 § (riksdagen.se)', 'årligen')])
