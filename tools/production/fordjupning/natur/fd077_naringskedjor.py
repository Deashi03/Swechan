import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
fix('s.ihålig.1', explanation={
 'sv': 'Gamla träd blir ofta ihåliga, och i hålen kan ugglor och andra fåglar bo. Man kan också säga att en boll eller ett rör är ihåligt.',
 'ja': '{古|ふる}い{木|き}はよく{中|なか}が{空洞|くうどう}になり、その{穴|あな}にフクロウやほかの{鳥|とり}がすむことがあります。ボールや{管|くだ}も「ihålig」と{言|い}えます。'})
fix('s.skogsbryn.1', explanation={
 'sv': 'Skogsbryn är kanten på en skog, där träden slutar och det öppna landskapet börjar. Här finns ofta många buskar och blommor, och djur som rådjur och fåglar trivs där. Ordet används mest när man skriver, till exempel när man beskriver naturen.',
 'ja': '「skogsbryn」は、{木|き}が{終|お}わって{開|ひら}けた{景色|けしき}が{始|はじ}まる、{森|もり}の{縁|ふち}のことです。そこには{低木|ていぼく}や{花|はな}が{多|おお}く、ノロジカや{鳥|とり}などの{動物|どうぶつ}が{好|この}んで{集|あつ}まります。おもに{文章|ぶんしょう}で、たとえば{自然|しぜん}を{描写|びょうしゃ}するときに{使|つか}われます。'})
fix('s.näringskedja.1', explanation={
 'sv': 'En näringskedja visar vem som äter vem. Den börjar nästan alltid med en växt, som får sin energi från solen. Sedan kommer en växtätare och efter den ett eller flera djur som äter andra djur. Man ritar ofta en näringskedja med pilar: gräs → hare → räv.',
 'ja': '「näringskedja（{食物連鎖|しょくもつれんさ}）」は、{誰|だれ}が{誰|だれ}を{食|た}べるかを{示|しめ}します。ほとんどいつも、{太陽|たいよう}からエネルギーを{得|え}る{植物|しょくぶつ}から{始|はじ}まり、{次|つぎ}に{草食動物|そうしょくどうぶつ}、そのあとにほかの{動物|どうぶつ}を{食|た}べる{動物|どうぶつ}が{一|ひと}つかいくつか{続|つづ}きます。よく{矢印|やじるし}で「{草|くさ} → ノウサギ → キツネ」のように{描|か}きます。'})
fix('s.köttätare.1', examples=[{'sv': 'Vargen är en köttätare.', 'ja': 'オオカミは{肉食動物|にくしょくどうぶつ}です。'}],
 explanation={'sv': 'Ordet är bildat av kött och ätare, alltså en som äter. Vargen, räven och katten är köttätare. Motsatsen är växtätare.',
  'ja': '「kött（{肉|にく}）」と「ätare（{食|た}べるもの）」からできた{言葉|ことば}です。オオカミ、キツネ、ネコは{肉食動物|にくしょくどうぶつ}です。{反対|はんたい}は「växtätare（{草食動物|そうしょくどうぶつ}）」です。'})
reading = ('Vem äter vem i skogen?', [
 'En näringskedja visar vem som äter vem i naturen. Den börjar nästan alltid med en växt, som får sin energi från solen. Sedan kommer en växtätare, till exempel en hare som äter gräs. Sist kommer en köttätare, till exempel en räv som äter haren. Gräs, hare och räv är alltså en enkel näringskedja.',
 'I en skog med lövträd finns det många sådana kedjor. En gammal ek kan vara hem för hundratals arter. Insekter äter bladen, och fåglar äter insekterna. När eken blir mycket gammal blir den ofta ihålig, och då kan ugglor bo i hålet.',
 'Även död ved är viktig. När ett träd dör får det helst ligga kvar i skogen. Svampar och små djur bryter ner den döda veden, och tusentals arter lever av den. En hackspett letar efter insekter i död ved och slår hål i trädet med näbben. Hålen blir senare hem för andra fåglar.',
 'Död ved finns inte bara i träd som har fallit. En stubbe som står kvar efter att man har tagit ner ett träd blir också ett hem för insekter och svampar. När det är fuktigt bryts den döda veden ner snabbare, eftersom svampar trivs när det är blött.',
 'I skogsbrynet, där skogen slutar och ängen börjar, finns ofta särskilt många arter. Där finns både ljus och skydd. Rådjur äter av buskarna på kvällen, och räven jagar möss i gräset. På så sätt hänger alla delar av skogen ihop.'],
 [ch('q1', 'detail', 'Med vad börjar nästan alla näringskedjor?', ['Med en växt', 'Med en köttätare', 'Med en hackspett', 'Med död ved'],
     'Den börjar nästan alltid med en växt, som får sin energi från solen.', '{食物連鎖|しょくもつれんさ}は、ほとんどいつも{太陽|たいよう}からエネルギーを{得|え}る{植物|しょくぶつ}から{始|はじ}まります。'),
  ch('q2', 'usage', 'Vad är haren i näringskedjan gräs, hare och räv?', ['En växtätare', 'En köttätare', 'En stubbe', 'En växt'],
     'Sedan kommer en växtätare, till exempel en hare som äter gräs.', '{草|くさ}を{食|た}べるノウサギは「växtätare（{草食動物|そうしょくどうぶつ}）」です。'),
  tf('q3', 'detail', 'Hackspettens hål kan bli hem för andra fåglar.', True,
     'Hålen blir senare hem för andra fåglar.', 'キツツキのあけた{穴|あな}は、あとでほかの{鳥|とり}の{住|す}みかになります。'),
  tf('q4', 'inference', 'Det är bäst för naturen att ta bort alla döda träd från skogen.', False,
     'När ett träd dör får det helst ligga kvar i skogen.', '{枯|か}れた{木|き}は、できれば{森|もり}にそのまま{残|のこ}すほうがよいのです。'),
  ch('q5', 'inference', 'Varför bryts död ved ner snabbare när det är fuktigt?', ['Svampar trivs när det är blött', 'Insekterna flyttar därifrån', 'Hackspettar slår fler hål', 'Solen värmer den döda veden'],
     'När det är fuktigt bryts den döda veden ner snabbare, eftersom svampar trivs när det är blött.', 'キノコなどの{菌類|きんるい}はぬれたところを{好|この}むので、{湿|しめ}っていると{木|き}が{早|はや}く{分解|ぶんかい}されます。')])
conv = ('Ni pratar om djur och växter i skogen.',
 ['Vilka djur har du sett i en skog i Sverige eller i Japan?', 'Kan du rita en näringskedja från en skog eller en sjö?',
  'Varför tror du att många vill ta bort döda träd från skogen?', 'Har du hört en hackspett? Hur lät det?'])
fd(77, 'naringskedjor', 'Näringskedjor', '{食物連鎖|しょくもつれんさ}',
   'Lär dig förklara hur växter och djur i skogen hänger ihop genom vad de äter, och varför gamla och döda träd är viktiga för många arter.',
   '{森|もり}の{植物|しょくぶつ}と{動物|どうぶつ}が{食|た}べるものを{通|つう}じてどうつながっているか、そして{古|ふる}い{木|き}や{枯|か}れた{木|き}がなぜ{多|おお}くの{種|しゅ}にとって{大切|たいせつ}なのかを{説明|せつめい}できるようになります。',
   'B1', reading, conv, tags=['biologi', 'ekologi', 'skog'])
