import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
fix('s.immun.1', examples=[
 {'sv': 'Efter vissa sjukdomar är man immun.', 'ja': 'ある{種|しゅ}の{病気|びょうき}にかかったあとは{免疫|めんえき}があります。'},
 {'sv': 'Den som har haft sjukdomen en gång blir ofta immun mot den.', 'ja': 'その{病気|びょうき}に{一度|いちど}かかった{人|ひと}は、たいてい{免疫|めんえき}ができます。'}],
 explanation={'sv': 'Den som är immun mot en sjukdom blir inte sjuk av den, eftersom immunförsvaret redan känner igen den, efter att man har haft sjukdomen eller fått en spruta mot den. Man kan också säga att man är immun mot något annat, alltså att det inte påverkar en.',
  'ja': 'ある{病気|びょうき}に「immun」な{人|ひと}は、その{病気|びょうき}にかかったり、{予防|よぼう}の{注射|ちゅうしゃ}を{受|う}けたりして{免疫|めんえき}がすでにそれを{知|し}っているので、{病気|びょうき}になりません。{何|なに}かに{影響|えいきょう}されないという{意味|いみ}でも{使|つか}います。'})
fix('s.vårta.1', defSv='En liten och hård del av huden som sticker upp, ofta på händer eller fötter. Den orsakas av ett virus.')
reading = ('Små och okända', [
 'Många vanliga sjukdomar orsakas av virus. Det gäller både förkylning och magsjuka, som ger kräkningar och diarré och sprids lätt på vintern. Även munsår och vårtor kommer av virus. Munsår är små blåsor vid läppen, och vårtor är små och hårda delar av huden som sticker upp, ofta på händer eller fötter.',
 'När ett virus har kommit in i kroppen, dröjer det en tid innan man känner sig sjuk. Den tiden kallas inkubationstid. För en förkylning är den ofta ungefär ett dygn, men för andra sjukdomar kan den vara flera veckor. Under inkubationstiden kan man ibland smitta andra utan att veta om det.',
 'Efter vissa virusinfektioner blir man immun, alltså skyddad mot just det viruset. Ett vaccin ger samma skydd utan att man behöver bli sjuk först. Mässling är ett bra exempel. Sjukdomen är mycket smittsam och kan vara farlig, men alla barn i Sverige erbjuds vaccin mot den.',
 'Det finns också små organismer som nästan ingen har hört talas om, nämligen arkéer. De är encelliga och saknar cellkärna, precis som bakterier. Länge trodde man att de var bakterier. Men på 1970-talet upptäckte forskare att deras gener är helt annorlunda. Arkéerna är alltså en egen grupp av liv.',
 'Många arkéer är värmeälskande och trivs där andra organismer dör. De lever till exempel i varma källor, där vattnet kan vara nära 100 grader. Men arkéer finns också i jord, i hav och i magen hos kor. Ingen känd arké gör människor sjuka.'],
 [ch('q1', 'detail', 'Vad är inkubationstid?', ['Tiden innan man känner sig sjuk', 'Tiden som man är sjuk', 'Tiden som ett vaccin skyddar', 'Tiden som det tar att bli frisk'],
     'När ett virus har kommit in i kroppen, dröjer det en tid innan man känner sig sjuk. Den tiden kallas inkubationstid.', 'ウイルスが{体|からだ}に{入|はい}ってから{具合|ぐあい}が{悪|わる}くなるまでの{期間|きかん}を{潜伏期間|せんぷくきかん}と{言|い}います。'),
  tf('q2', 'inference', 'Man kan smitta andra innan man själv känner sig sjuk.', True,
     'Under inkubationstiden kan man ibland smitta andra utan att veta om det.', '{潜伏期間|せんぷくきかん}の{間|あいだ}に、{知|し}らないうちにほかの{人|ひと}にうつすことがあります。'),
  ch('q3', 'usage', 'Vad betyder det att vara immun mot en sjukdom?', ['Att vara skyddad mot den', 'Att ha sjukdomen just nu', 'Att lätt smitta andra', 'Att aldrig ha hört om den'],
     'Efter vissa virusinfektioner blir man immun, alltså skyddad mot just det viruset.', '「immun」とは、そのウイルスから{守|まも}られているという{意味|いみ}です。'),
  ch('q4', 'detail', 'Vad upptäckte forskarna om arkéerna på 1970-talet?', ['Att deras gener är helt annorlunda än bakteriernas', 'Att de har en cellkärna', 'Att de gör människor sjuka', 'Att de bara lever i varma källor'],
     'Men på 1970-talet upptäckte forskare att deras gener är helt annorlunda.', '1970{年代|ねんだい}に、{古細菌|こさいきん}の{遺伝子|いでんし}がまったく{違|ちが}うことがわかりました。'),
  tf('q5', 'detail', 'Arkéer finns bara på mycket varma ställen.', False,
     'Men arkéer finns också i jord, i hav och i magen hos kor.', '{古細菌|こさいきん}は{土|つち}や{海|うみ}、{牛|うし}の{胃|い}の{中|なか}にもいます。')])
conv = ('Ni pratar om vanliga sjukdomar, vaccin och om liv på extrema ställen.',
 ['Vilka vaccin fick du som barn i Japan?', 'Vad gör du för att inte få magsjuka på vintern?',
  'Har du badat i en varm källa? Hur varmt var vattnet?', 'Varför tror du att arkéer var okända så länge?'])
fd(245, 'virussjukdomar-och-arkeer', 'Virussjukdomar och arkéer', 'ウイルスの{病気|びょうき}と{古細菌|こさいきん}',
   'Lär dig prata om vanliga sjukdomar som orsakas av virus och om hur man blir skyddad, och förklara vad arkéer är och var de lever.',
   'ウイルスによるよくある{病気|びょうき}と、どうすれば{守|まも}られるかについて{話|はな}し、{古細菌|こさいきん}とは{何|なに}か、どこにすんでいるかを{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['biologi', 'sjukdomar'])
