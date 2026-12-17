import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from gk import *
fix('s.kompromiss.1', defSv='Ett sätt att lösa ett problem där alla får lite av det de vill.',
    defJa='みんなが{望|のぞ}みを{少|すこ}しずつかなえる、{問題|もんだい}の{解決|かいけつ}のしかた。')
fix('s.respektera.1', explanation={
    'sv': 'Att respektera någon betyder att man tar personens tankar och val på allvar, också när man inte håller med. Man kan respektera andras tro, beslut eller sätt att leva.',
    'ja': '「respektera」は、{自分|じぶん}は{賛成|さんせい}でなくても、{相手|あいて}の{考|かんが}えや{選択|せんたく}を{真剣|しんけん}に{受|う}け{止|と}めることです。ほかの{人|ひと}の{信仰|しんこう}や{決定|けってい}、{生|い}き{方|かた}を{尊重|そんちょう}することができます。'})
fix('s.diskriminera.1', examples=[
    {'sv': 'Man får inte diskriminera någon på jobbet.', 'ja': '{職場|しょくば}で{人|ひと}を{差別|さべつ}してはいけません。'},
    {'sv': 'Hon kände sig diskriminerad på grund av sin ålder.', 'ja': '{彼女|かのじょ}は{年齢|ねんれい}のせいで{差別|さべつ}されたと{感|かん}じました。'}],
    explanation={'sv': 'Att diskriminera betyder att man behandlar en person orättvist för att hen hör till en viss grupp, till exempel för sin religion, sin ålder eller landet som hen kommer från. I Sverige säger lagen att man inte får diskriminera.',
                 'ja': '「diskriminera」は、ある{集団|しゅうだん}に{属|ぞく}しているという{理由|りゆう}で、{人|ひと}を{不公平|ふこうへい}に{扱|あつか}うことです。たとえば{宗教|しゅうきょう}、{年齢|ねんれい}、{出身国|しゅっしんこく}などによる{差別|さべつ}があります。スウェーデンでは、{差別|さべつ}してはいけないと{法律|ほうりつ}で{決|き}められています（{差別禁止法|さべつきんしほう}）。'})
fix('s.minoritetsspråk.1', explanation={
    'sv': 'I Sverige finns fem minoritetsspråk som lagen skyddar särskilt, och finska är ett av dem. Lagen säger att samhället ska skydda dessa språk och hjälpa dem som talar dem. Barn som hör till en nationell minoritet kan till exempel få lektioner i sitt språk i skolan.',
    'ja': 'スウェーデンには、{法律|ほうりつ}で{特別|とくべつ}に{守|まも}られている{少数言語|しょうすうげんご}が{五|いつ}つあり、フィンランド{語|ご}はその{一|ひと}つです。{社会|しゃかい}はこれらの{言葉|ことば}を{守|まも}り、それを{話|はな}す{人|ひと}を{助|たす}けなければならないと{法律|ほうりつ}で{定|さだ}められています。たとえば、{少数民族|しょうすうみんぞく}の{子|こ}どもは、{学校|がっこう}で{自分|じぶん}の{言葉|ことば}の{授業|じゅぎょう}を{受|う}けられます。'})
fix('s.urfolk.1', explanation={
    'sv': 'Ett urfolk har levt i ett område i mycket lång tid och har en egen kultur och ofta ett eget språk. I Sverige är samerna ett urfolk. Makthavare har ofta förtryckt och diskriminerat urfolk. I dag har urfolk i många länder en särskild rätt till sitt språk och sin kultur.',
    'ja': '「urfolk」は、ある{地域|ちいき}にとても{長|なが}く{住|す}み、{独自|どくじ}の{文化|ぶんか}と、{多|おお}くの{場合|ばあい}{独自|どくじ}の{言葉|ことば}を{持|も}つ{民族|みんぞく}です。スウェーデンではサーミが{先住民族|せんじゅうみんぞく}です。{権力者|けんりょくしゃ}は{先住民族|せんじゅうみんぞく}をよく{抑圧|よくあつ}し、{差別|さべつ}してきました。{今|いま}では{多|おお}くの{国|くに}で、{先住民族|せんじゅうみんぞく}は{自分|じぶん}たちの{言葉|ことば}と{文化|ぶんか}に{対|たい}する{特別|とくべつ}な{権利|けんり}を{持|も}っています。'})

reading = ('Demokrati är mer än att rösta', [
 'I en demokrati bestämmer majoriteten. Men en bra demokrati måste också respektera dem som är färre. Ofta försöker man hitta en kompromiss, så att fler grupper får lite av det de vill. Att visa hänsyn mot andra är en viktig del av demokratin.',
 'I Sverige finns fem nationella minoriteter. De har levt i landet i mycket lång tid, och varje grupp har ett eget språk, till exempel finska. Dessa minoritetsspråk har ett särskilt skydd i lagen. Barnen kan till exempel få lektioner i sitt språk i skolan.',
 'Samerna är också ett urfolk. De levde i norra Skandinavien långt innan staten började styra där. Under lång tid förtryckte och diskriminerade makthavarna samerna, till exempel i skolan, där barnen ofta inte fick tala sitt eget språk. I dag säger lagen att ingen får diskrimineras.',
 'Ett annat sätt att skydda demokratin är maktfördelning. Idén är att man ska fördela makten, så att ingen person eller grupp kan bestämma allt. Man brukar tala om tre statsmakter: de som stiftar lagar, de som styr landet och de som bestämmer om straff. I Sverige stiftar riksdagen lagarna.',
 'De tre statsmakterna ska kontrollera varandra. Om en grupp får all makt, finns det ingen som kan skydda minoriteterna. I en diktatur finns det därför ingen riktig maktfördelning.'],
 [ch('q1', 'detail', 'Vad gör riksdagen i Sverige?', ['Stiftar lagarna', 'Bestämmer om straff', 'Väljer kungen', 'Styr skolorna'],
     'I Sverige stiftar riksdagen lagarna.', 'スウェーデンでは{国会|こっかい}が{法律|ほうりつ}を{作|つく}ります。'),
  tf('q2', 'detail', 'Under lång tid fick samernas barn alltid tala sitt språk i skolan.', False,
     'Under lång tid förtryckte och diskriminerade makthavarna samerna, till exempel i skolan, där barnen ofta inte fick tala sitt eget språk.', '{長|なが}い{間|あいだ}、サーミの{子|こ}どもたちは{学校|がっこう}で{自分|じぶん}たちの{言葉|ことば}を{話|はな}させてもらえないことがよくありました。'),
  ch('q3', 'usage', 'Vilket ord passar? ”Alla fick lite av det de ville. Det blev en bra …”', ['kompromiss', 'statsmakt', 'maktfördelning', 'urfolk'],
     'Ofta försöker man hitta en kompromiss, så att fler grupper får lite av det de vill.', 'みんなが{少|すこ}しずつ{望|のぞ}みをかなえる{解決|かいけつ}を「kompromiss（{妥協|だきょう}）」と{言|い}います。'),
  ch('q4', 'inference', 'Varför är maktfördelning viktig för minoriteter?', ['Om en grupp har all makt kan ingen skydda minoriteterna', 'Minoriteter får fler röster', 'Minoriteter får stifta lagar', 'Den gör att alla talar samma språk'],
     'Om en grupp får all makt, finns det ingen som kan skydda minoriteterna.', '{一|ひと}つのグループがすべての{権力|けんりょく}を{持|も}つと、{少数派|しょうすうは}を{守|まも}る{人|ひと}がいなくなるからです。'),
  tf('q5', 'inference', 'En diktator måste lyssna på de andra statsmakterna.', False,
     'I en diktatur finns det därför ingen riktig maktfördelning.', '{独裁国家|どくさいこっか}には{本当|ほんとう}の{権力分立|けんりょくぶんりつ}がないので、{独裁者|どくさいしゃ}はほかの{権力|けんりょく}に{従|したが}う{必要|ひつよう}がありません。')])
conv = ('Ni pratar om hur en demokrati kan skydda minoriteter och dela makten.',
 ['Finns det minoriteter eller urfolk i ditt land? Vad vet du om dem?', 'Varför är det viktigt att barn kan lära sig sitt eget språk i skolan?',
  'När har du själv gjort en kompromiss?', 'Vad kan hända om en person får all makt i ett land?'])
gk(43, 'minoriteter-och-maktfordelning', 'Minoriteter och maktfördelning', '{少数派|しょうすうは}と{権力分立|けんりょくぶんりつ}',
   'Lär dig hur en demokrati skyddar dem som är färre, både genom lagar om minoriteter och genom att makten delas så att ingen kan bestämma allt.',
   '{民主主義|みんしゅしゅぎ}が、{少数派|しょうすうは}を{守|まも}る{法律|ほうりつ}と、だれもすべてを{決|き}められないように{権力|けんりょく}を{分|わ}けるしくみによって、{数|かず}の{少|すく}ない{人|ひと}たちをどう{守|まも}るのかを{学|まな}びます。',
   'B2', reading, conv, tags=['politik', 'demokrati'],
   factSources=[('Sveriges nationella minoriteter är judar, romer, samer, sverigefinnar och tornedalingar, och de nationella minoritetsspråken är finska, jiddisch, meänkieli, romani chib och samiska.', 'Lag (2009:724) om nationella minoriteter och minoritetsspråk (riksdagen.se, minoritet.se)', 'årligen'),
                ('Samerna är Sveriges urfolk; samiska barn i nomadskolan fick under lång tid ofta inte använda sitt språk.', 'Sametinget (sametinget.se); Forum för levande historia, ”Samerna och nomadskolan”', 'aldrig'),
                ('Riksdagen stiftar lagar i Sverige.', 'Regeringsformen 1 kap. 4 § (riksdagen.se)', 'årligen'),
                ('Diskriminering är förbjuden enligt diskrimineringslagen.', 'Diskrimineringslagen (2008:567) (riksdagen.se, do.se)', 'årligen')])
