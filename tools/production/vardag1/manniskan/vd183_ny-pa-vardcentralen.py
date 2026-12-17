import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from vd import *
fix('s.barnavårdscentral.1', examples=[
    {'sv': 'Vi går till barnavårdscentralen när bebisen är en månad.', 'ja': '{赤|あか}ちゃんが1か{月|げつ}になったら{乳幼児健診|にゅうようじけんしん}センターに{行|い}きます。'},
    {'sv': 'På BVC vägde de bebisen och mätte hur lång hon var.', 'ja': 'BVCで{赤|あか}ちゃんの{体重|たいじゅう}を{量|はか}り、{身長|しんちょう}を{測|はか}りました。'}],
    explanation={
    'sv': 'Barnavårdscentralen, som nästan alla kallar BVC, är gratis för alla barn i Sverige från födseln tills de börjar skolan. Där väger och mäter man barnet, ger skydd mot vissa sjukdomar och pratar med föräldrarna om mat och om hur barnet sover och växer. Det finns ofta också grupper där nya föräldrar kan träffa varandra.',
    'ja': '「barnavårdscentral」は、ほとんどの{人|ひと}が「BVC」と{呼|よ}ぶ{施設|しせつ}で、スウェーデンの{子|こ}どもは{生|う}まれてから{学校|がっこう}に{入|はい}るまで{無料|むりょう}で{利用|りよう}できます。{子|こ}どもの{体重|たいじゅう}や{身長|しんちょう}を{測|はか}り、いくつかの{病気|びょうき}を{予防|よぼう}する{処置|しょち}をし、{食事|しょくじ}や{子|こ}どもの{眠|ねむ}り{方|かた}・{育|そだ}ち{方|かた}について{親|おや}と{話|はな}します。{新|あたら}しい{親|おや}どうしが{会|あ}えるグループもよくあります。'})
reading = ('Ny i Uppsala', [
 'Hiroshi och Naoko har just flyttat till Uppsala med sin dotter, som är fyra månader. Först läser de på vårdcentralens webbsida. Där står öppettider, telefonnummer och hur man väljer vårdcentral. Efter några minuter är de listade där.',
 'Barnavårdscentralen ligger i samma hus. Där träffar de en sjuksköterska som väger och mäter dottern. – Hon växer fint, säger hon. Vi ses igen om en månad.',
 'En vecka senare har Hiroshi ont i ryggen. Han ringer och får en tid för ett läkarbesök. Han sitter en halvtimme i väntrummet med många andra. Sedan ropar en allmänläkare hans namn, och han går in på mottagningen.',
 '– Det är inget farligt, säger läkaren. Gå en promenad varje dag. Hiroshi frågar vad vården kostar. – Om man går till läkaren många gånger under ett år får man till slut ett frikort, säger hon. Sedan behöver man inte betala på ett tag.',
 '– Men om du blir svårt sjuk på natten, när vi har stängt, ska du åka till akutmottagningen på sjukhuset. Du kan också ringa 1177 och prata med en sjuksköterska. Hiroshi skriver upp numret i telefonen.'],
 [ch('q1', 'detail', 'Vad gör sjuksköterskan på barnavårdscentralen?', ['Hon väger och mäter dottern', 'Hon ger Hiroshi en tid', 'Hon tittar på Hiroshis rygg', 'Hon ger dem ett frikort'],
     'Där träffar de en sjuksköterska som väger och mäter dottern.', '{看護師|かんごし}は{娘|むすめ}の{体重|たいじゅう}と{身長|しんちょう}を{測|はか}ります。'),
  tf('q2', 'detail', 'Hiroshi får komma in direkt utan att vänta.', False,
     'Han sitter en halvtimme i väntrummet med många andra.', 'ヒロシは{待合室|まちあいしつ}で30{分|ぷん}{待|ま}ちます。'),
  ch('q3', 'usage', 'Vem träffar Hiroshi på mottagningen?', ['En allmänläkare', 'En tandläkare', 'En lärare', 'En polis'],
     'Sedan ropar en allmänläkare hans namn, och han går in på mottagningen.', 'ヒロシは{一般医|いっぱんい}に{診|み}てもらいます。'),
  tf('q4', 'inference', 'Med frikort behöver man inte betala för läkarbesök på ett tag.', True,
     'Sedan behöver man inte betala på ett tag.', '「frikort」があれば、しばらくの{間|あいだ}{受診|じゅしん}にお{金|かね}を{払|はら}う{必要|ひつよう}がありません。'),
  ch('q5', 'inference', 'Vart ska Hiroshi åka om han blir svårt sjuk på natten?', ['Till akutmottagningen', 'Till barnavårdscentralen', 'Till vårdcentralen', 'Till jobbet'],
     '– Men om du blir svårt sjuk på natten, när vi har stängt, ska du åka till akutmottagningen på sjukhuset.', '{夜|よる}に{重|おも}い{病気|びょうき}になったら、{病院|びょういん}の{救急外来|きゅうきゅうがいらい}に{行|い}くように{言|い}われました。')])
conv = ('Ni pratar om att gå till läkaren.',
 ['Hur gör man när man vill träffa en läkare i Japan? Och i Sverige?', 'Hur länge brukar man sitta i väntrummet?',
  'När tycker du att man ska åka till akutmottagningen?', 'Vad tycker du om att alla är listade på en vårdcentral?'])
vd(183, 'ny-pa-vardcentralen', 'Ny på vårdcentralen', '{初|はじ}めての{地域|ちいき}の{診療所|しんりょうじょ}',
   'Lär dig hitta rätt i vården när du har flyttat, boka ett läkarbesök och förstå vart du ska vända dig när det är bråttom.',
   '{引|ひ}っ{越|こ}したあとに{医療|いりょう}の{仕組|しく}みがわかり、{受診|じゅしん}の{予約|よやく}をして、{急|いそ}ぐときにどこへ{行|い}けばよいか{理解|りかい}できるようになります。',
   'B1', reading, conv, tags=['hälsa', 'vård', 'vårdcentral'])
