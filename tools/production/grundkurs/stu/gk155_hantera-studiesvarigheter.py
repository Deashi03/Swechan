import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from gk import *
fix('s.studiesvårighet.1', examples=[
 {'sv': 'Många har studiesvårigheter någon gång.', 'ja': '{多|おお}くの{人|ひと}が、いつか{勉強|べんきょう}でつまずきます。'},
 {'sv': 'Skolan har en lärare som hjälper elever med studiesvårigheter.', 'ja': 'その{学校|がっこう}には、{学習|がくしゅう}に{困難|こんなん}がある{生徒|せいと}を{助|たす}ける{先生|せんせい}がいます。'}])
fix('s.tappa-motivationen.1', examples=[{'sv': 'Han tappade motivationen i november.', 'ja': '{十一月|じゅういちがつ}に、{彼|かれ}はやる{気|き}をなくしました。'}])
fix('s.prokrastinera.1', usageNote={
 'sv': 'Prokrastinera beskriver vad man gör, inte vilken sorts person man är. Ett vardagligare sätt att säga det är skjuta upp.',
 'ja': 'prokrastinera は、どんな{人|ひと}かではなく、{何|なに}をするかを{表|あらわ}します。もっと{日常的|にちじょうてき}な{言|い}い{方|かた}は skjuta upp です。'})
# odisciplinerad är okänt på vägen: länkas i stället för att nämnas (K5)
fix('s.prokrastinera.1', synonyms=[{'senseId': 's.odisciplinerad.1', 'relation': 'related'}])
fix('s.dyslexi.1', explanation={
 'sv': 'Den som har dyslexi har svårt att koppla ihop bokstäver och ljud. Därför går det långsamt att läsa, och det blir lätt fel när man skriver. Dyslexi betyder inte att man har svårt att tänka. Med hjälp av ljudböcker och en dator som läser texten högt kan man studera som alla andra.',
 'ja': 'ディスレクシアがある{人|ひと}は、{文字|もじ}と{音|おと}を{結|むす}びつけることが{苦手|にがて}です。そのため、{読|よ}むのに{時間|じかん}がかかり、{書|か}くときに{間違|まちが}えやすくなります。ディスレクシアは、{考|かんが}える{力|ちから}が{弱|よわ}いということではありません。オーディオブックや、{文章|ぶんしょう}を{読|よ}み{上|あ}げるコンピューターを{使|つか}えば、ほかの{人|ひと}と{同|おな}じように{勉強|べんきょう}できます。'})
fix('s.koncentrationssvårighet.1', examples=[
 {'sv': 'Hon har koncentrationssvårigheter och pluggar i korta pass.', 'ja': '{彼女|かのじょ}は{集中|しゅうちゅう}するのが{苦手|にがて}なので、{短|みじか}い{時間|じかん}に{区切|くぎ}って{勉強|べんきょう}します。'},
 {'sv': 'Den som sover för lite kan få koncentrationssvårigheter.', 'ja': '{寝|ね}る{時間|じかん}が{足|た}りないと、{集中|しゅうちゅう}しにくくなることがあります。'}],
 explanation={
 'sv': 'Den som har koncentrationssvårigheter tappar lätt fokus och har svårt att sitta still med en uppgift länge. Det kan bero på stress, sömnbrist eller till exempel ADHD. Korta studiepass, studiero och tydliga planer kan hjälpa. Ordet används oftast i plural.',
 'ja': '「koncentrationssvårigheter」がある{人|ひと}は、すぐに{集中|しゅうちゅう}が{切|き}れて、ひとつの{課題|かだい}に{長|なが}く{取|と}り{組|く}むのが{難|むずか}しくなります。ストレスや{睡眠不足|すいみんぶそく}、ADHDなどが{原因|げんいん}になることがあります。{短|みじか}い{勉強時間|べんきょうじかん}、{静|しず}かな{環境|かんきょう}、わかりやすい{計画|けいかく}が{役立|やくだ}つことがあります。たいてい{複数形|ふくすうけい}で{使|つか}います。'})
reading = ('Johan får hjälp', [
 'Johan läser på universitetet. I november började han ligga efter. Han körde fast i en svår kurs och tappade motivationen. I stället för att plugga prokrastinerade han och tittade på film.',
 'Studiestressen blev stor. När han såg alla böcker visste han inte var han skulle börja, och hans självförtroende blev sämre. Till slut bestämde han sig för att be om hjälp.',
 'Han pratade med en studievägledare. Hon lyssnade och sa att många har studiesvårigheter av olika slag. Vissa har dyslexi och läser långsamt. Andra har koncentrationssvårigheter och kan inte sitta länge med samma uppgift. – Det finns hjälp att få, sa hon.',
 'Johan fick träffa en person som testade hur han läser och skriver. Det visade sig att han har dyslexi. Nu lyssnar han på kursböckerna som ljudböcker, och han kan få mer tid på proven.',
 'Johan tar nu en sak i taget, steg för steg. Efter jul har han gjort allt som han låg efter med. Han tror på sig själv igen och känner sig redo för nästa kurs.'],
 [ch('q1', 'detail', 'Vad gjorde Johan i stället för att plugga?', ['Han tittade på film', 'Han sov', 'Han arbetade', 'Han läste en bok'],
     'I stället för att plugga prokrastinerade han och tittade på film.', '{勉強|べんきょう}を{先延|さきの}ばしにして、{映画|えいが}を{見|み}ていました。'),
  tf('q2', 'inference', 'Johan bad om hjälp direkt när han började ligga efter.', False,
     'Till slut bestämde han sig för att be om hjälp.', 'ヨハンは、しばらくしてから、やっと{助|たす}けを{求|もと}めることにしました。'),
  ch('q3', 'usage', 'Vad har den som har koncentrationssvårigheter svårt med, enligt texten?', ['Att sitta länge med samma uppgift', 'Att läsa bokstäver', 'Att träffa människor', 'Att sova'],
     'Andra har koncentrationssvårigheter och kan inte sitta länge med samma uppgift.', '{集中|しゅうちゅう}しにくい{人|ひと}は、{同|おな}じ{課題|かだい}に{長|なが}く{取|と}り{組|く}むことができません。'),
  tf('q4', 'detail', 'Johan lyssnar nu på kursböckerna.', True,
     'Nu lyssnar han på kursböckerna som ljudböcker, och han kan få mer tid på proven.', '{今|いま}は{教科書|きょうかしょ}をオーディオブックで{聞|き}いています。'),
  ch('q5', 'usage', 'Hur känner sig Johan inför nästa kurs?', ['Redo', 'Trött', 'Rädd', 'Arg'],
     'Han tror på sig själv igen och känner sig redo för nästa kurs.', 'また{自分|じぶん}を{信|しん}じられるようになり、{次|つぎ}の{講座|こうざ}の{準備|じゅんび}ができたと{感|かん}じています。')])
conv = ('Ni pratar om problem med studierna och var man kan få hjälp.',
 ['Har du någon gång kört fast i en kurs? Vad gjorde du då?', 'Vad prokrastinerar du helst med?',
  'Vad kan man göra när man har tappat motivationen?', 'Vilken hjälp får studenter med dyslexi i Japan?'])
gk(155, 'hantera-studiesvarigheter', 'Hantera studiesvårigheter', '{勉強|べんきょう}のつまずきに{対処|たいしょ}する',
   'Lär dig prata om problem med studierna, till exempel stress, dyslexi och svårt att koncentrera sig, och om vilken hjälp som finns.',
   'ストレス、ディスレクシア、{集中|しゅうちゅう}しにくいことなど、{勉強|べんきょう}でつまずいたときの{問題|もんだい}と、{受|う}けられる{助|たす}けについて{話|はな}せるようになります。',
   'B1', reading, conv, tags=['utbildning', 'studieteknik', 'stöd'])
