import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fo import *

fix('s.inträdesprov.1', explanation={'sv': 'Ett inträdesprov bestämmer vem som får börja på en skola eller en utbildning. I många länder, till exempel Japan och Kina, är inträdesproven mycket viktiga. I Sverige kommer man oftast in med hjälp av sina betyg, men vissa utbildningar har egna prov.',
    'ja': '{入学試験|にゅうがくしけん}は、{学校|がっこう}や{教育|きょういく}プログラムに{入|はい}れる{人|ひと}を{決|き}めるものです。{日本|にほん}や{中国|ちゅうごく}など{多|おお}くの{国|くに}では、{入試|にゅうし}がとても{重要|じゅうよう}です。スウェーデンではたいてい{成績|せいせき}で{入学|にゅうがく}しますが、{独自|どくじ}の{試験|しけん}がある{教育|きょういく}プログラムもあります。'})

reading = ('Proven som bestämmer framtiden', [
 'I Sverige kommer man in på gymnasiet och universitetet med hjälp av sina betyg. De nationella proven hjälper lärarna att sätta rättvisa betyg. Den som vill kan också skriva högskoleprovet, ett standardiserat prov för alla som vill studera vidare.',
 'Alla ämnen har inte prov. I idrott och hälsa bedömer läraren vad eleverna gör på lektionerna. Ibland gör en klass ett ämnesövergripande arbete, till exempel om vatten i biologi, geografi och svenska. Då kan arbetet visa vad eleverna kan i flera ämnen samtidigt.',
 'I många andra länder är proven viktigare. I Japan måste eleverna göra ett inträdesprov för att komma in på gymnasiet, och sedan ett nytt prov inför universitetet. Konkurrensen om platserna på de bästa skolorna är hård. Många tar privatlektioner eller går i en kvällsskola efter vanliga lektioner.',
 'I Finland skriver eleverna studentexamen i slutet av gymnasiet. Det är ett stort avgångsprov, och provresultatet är viktigt när man söker till universitetet. I Frankrike gör eleverna också ett avgångsprov.',
 'Så mycket press kan ge prestationsångest. En del elever försöker fuska med en fusklapp eller mobilen. När prov görs på distans måste eleverna därför ofta sitta i bild hela tiden, så att läraren ser vad de gör. Den som fuskar blir oftast underkänd. – Det är bättre att kugga och göra om provet än att fuska, säger en lärare.',
 ], [
 ch('q1', 'detail', 'Hur kommer man oftast in på gymnasiet i Sverige?', ['Med hjälp av sina betyg', 'Med ett inträdesprov', 'Med privatlektioner', 'Med en studentexamen'],
    'I Sverige kommer man in på gymnasiet och universitetet med hjälp av sina betyg.',
    'スウェーデンでは{成績|せいせき}で{入学|にゅうがく}します。', correct=3),
 ch('q2', 'detail', 'Vad gör många elever i Japan för att klara inträdesproven?', ['De tar privatlektioner eller går i kvällsskola', 'De byter land', 'De fuskar', 'De slutar skolan'],
    'Många tar privatlektioner eller går i en kvällsskola efter vanliga lektioner.',
    '{個人|こじん}レッスンを{受|う}けたり、{夜|よる}の{学校|がっこう}に{通|かよ}ったりします。', correct=0),
 ch('q3', 'usage', 'Vad betyder det att kugga?', ['Att inte klara ett prov', 'Att få högsta betyg', 'Att skriva ett prov', 'Att läsa mycket'],
    'Det är bättre att kugga och göra om provet än att fuska, säger en lärare.',
    '「kugga」は{試験|しけん}に{落|お}ちることです。', correct=3),
 tf('q4', 'detail', 'Finland har studentexamen i slutet av gymnasiet.', True,
    'I Finland skriver eleverna studentexamen i slutet av gymnasiet.',
    'フィンランドでは{高校|こうこう}の{最後|さいご}に{試験|しけん}があります。'),
 tf('q5', 'inference', 'I idrott och hälsa är det ett stort prov som bestämmer betyget.', False,
    'I idrott och hälsa bedömer läraren vad eleverna gör på lektionerna.',
    '{体育|たいいく}では、{大|おお}きな{試験|しけん}ではなく、{授業|じゅぎょう}での{取|と}り{組|く}みが{評価|ひょうか}されます。'),
 ])
conv = ('Ni jämför prov och examina i olika länder.', ['Vilket prov var svårast för dig?', 'Är det bättre med ett stort avgångsprov eller med betyg?', 'Har du någon gång haft prestationsångest?', 'Varför fuskar en del elever, tror du?'])
fo(195, 'prov-och-examina', 'Prov och examina', '{試験|しけん}と{卒業資格|そつぎょうしかく}',
   'Du lär dig hur elever kommer in på gymnasiet och universitetet i olika länder, med betyg, inträdesprov eller avgångsprov, och hur man pratar om att klara, kugga och fuska på prov.',
   '{国|くに}によって、{成績|せいせき}、{入試|にゅうし}、{卒業試験|そつぎょうしけん}など、{高校|こうこう}や{大学|だいがく}に{入|はい}る{方法|ほうほう}がどう{違|ちが}うかを{学|まな}びます。また、{試験|しけん}に{合格|ごうかく}する、{落|お}ちる、カンニングをするといった{言|い}い{方|かた}も{学|まな}びます。',
   'B2', reading, conv, tags=['skola', 'utbildning', 'världen'], factSources=[{'text': 'I Sverige sker antagningen till gymnasiet och högskolan i första hand på betyg. Nationella prov ska stödja en likvärdig betygssättning, och högskoleprovet är ett frivilligt standardiserat prov som ger en egen urvalsgrupp.', 'source': 'Skolverket; Universitets- och högskolerådet (UHR)', 'checked': '2026-12-03', 'recheck': 'årligen'}, {'text': 'I Japan sker antagningen till gymnasiet och universitetet oftast genom inträdesprov, för universitet bland annat det gemensamma provet (daigaku nyūgaku kyōtsū tesuto). Många elever går i privata kvällsskolor (juku).', 'source': 'Monbukagakushō (Japans utbildningsministerium); Daigaku nyūshi sentā', 'checked': '2026-12-03', 'recheck': 'årligen'}, {'text': 'Den finländska studentexamen avläggs i slutet av gymnasiet och har varit helt digital sedan 2019. Den bedöms av Studentexamensnämnden och används vid antagning till högskolan.', 'source': 'Studentexamensnämnden (Finland)', 'checked': '2026-12-03', 'recheck': 'årligen'}, {'text': 'I Frankrike är baccalauréat ett avgångsprov i slutet av gymnasiet (lycée) som ger tillträde till högre utbildning.', 'source': 'Ministère de l’Éducation nationale (Frankrike)', 'checked': '2026-12-03', 'recheck': 'årligen'}, {'text': 'Sverige avskaffade studentexamen 1968.', 'source': 'Nationalencyklopedin, uppslagsordet ”studentexamen”', 'checked': '2026-12-03', 'recheck': 'aldrig'}, {'text': 'Plural av examen är examina (eller examen).', 'source': 'SAOL', 'checked': '2026-12-03', 'recheck': 'aldrig'}])
