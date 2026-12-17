import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fo import *
fix('s.skolplacering.1', examples=[
    {'sv': 'I april fick vi svar om skolplaceringen.', 'ja': '4{月|がつ}に{就学先|しゅうがくさき}の{決定|けってい}についての{返事|へんじ}が{来|き}ました。'},
    {'sv': 'Familjen var inte nöjd med skolplaceringen och bad kommunen att tänka om.', 'ja': 'その{家族|かぞく}は{就学先|しゅうがくさき}の{決定|けってい}に{満足|まんぞく}せず、{市|し}に{考|かんが}え{直|なお}すよう{頼|たの}みました。'}])
fix('s.gymnasieval.1', defSv='När eleverna i årskurs 9 väljer vilken utbildning och vilken skola de vill gå på gymnasiet.',
    defJa='9{年生|ねんせい}の{生徒|せいと}が、{高校|こうこう}でどの{課程|かてい}とどの{学校|がっこう}に{進|すす}むかを{選|えら}ぶこと。',
    explanation={'sv': 'Gymnasievalet gör man på vintern i nian, oftast på nätet. Man väljer flera utbildningar och skolor i den ordning man helst vill gå där.',
                 'ja': '{高校|こうこう}の{進路選択|しんろせんたく}は9{年生|ねんせい}の{冬|ふゆ}に、たいていインターネットで{行|おこな}います。いくつかの{課程|かてい}と{学校|がっこう}を、{行|い}きたい{順|じゅん}に{選|えら}びます。'})
fix('s.nationellt-program.1', defSv='En av de utbildningar på gymnasiet som är likadana i hela landet, till exempel en utbildning i ekonomi.',
    defJa='{国|くに}{全体|ぜんたい}で{同|おな}じ{内容|ないよう}になっている{高校|こうこう}の{教育課程|きょういくかてい}。たとえば{経済|けいざい}の{課程|かてい}。',
    examples=[{'sv': 'Det finns 18 nationella program på gymnasiet.', 'ja': '{高校|こうこう}には18の{全国共通|ぜんこくきょうつう}プログラムがあります。'},
              {'sv': 'Den som inte är behörig till ett nationellt program kan först läsa in de ämnen som saknas.', 'ja': '{全国共通|ぜんこくきょうつう}プログラムに{出願|しゅつがん}する{資格|しかく}がない{人|ひと}は、まず{足|た}りない{科目|かもく}を{勉強|べんきょう}できます。'}],
    explanation={'sv': 'Gymnasieskolan är delad i olika utbildningar, och ett nationellt program är en av de 18 som finns i hela Sverige. Var och en har sina egna ämnen och mål, till exempel ekonomi eller el och energi. Man väljer ett nationellt program när man söker till gymnasiet. En del förbereder för att studera vidare, andra för ett yrke.',
                 'ja': 'スウェーデンの{高校|こうこう}はいろいろな{課程|かてい}に{分|わ}かれていて、「nationellt program」は{国|くに}{全体|ぜんたい}にある18の{課程|かてい}の{一|ひと}つです。{経済|けいざい}や{電気|でんき}・エネルギーのように、それぞれに{独自|どくじ}の{科目|かもく}と{目標|もくひょう}があります。{高校|こうこう}に{出願|しゅつがん}するときに{選|えら}びます。{進学|しんがく}のための{準備|じゅんび}をするものと、{職業|しょくぎょう}のための{準備|じゅんび}をするものがあります。'})
fix('s.högskoleförberedande.1', examples=[
    {'sv': 'Hon går en högskoleförberedande utbildning.', 'ja': '{彼女|かのじょ}は{大学進学|だいがくしんがく}{向|む}けの{課程|かてい}に{通|かよ}っています。'},
    {'sv': 'Efter en högskoleförberedande examen kan man söka till universitetet direkt.', 'ja': '{大学進学準備|だいがくしんがくじゅんび}の{卒業資格|そつぎょうしかく}があれば、すぐに{大学|だいがく}に{出願|しゅつがん}できます。'}],
    explanation={'sv': 'En högskoleförberedande utbildning på gymnasiet förbereder eleverna för att studera vidare på universitet eller högskola. Sex av de nationella programmen är högskoleförberedande. Den som tar examen från en sådan utbildning har grundläggande behörighet till högskolan.',
                 'ja': '「högskoleförberedande」は、{大学|だいがく}などでの{勉強|べんきょう}に{向|む}けて{準備|じゅんび}するという{意味|いみ}です。{全国共通|ぜんこくきょうつう}プログラムのうち6つがこのタイプです。この{課程|かてい}を{修了|しゅうりょう}すると、{大学|だいがく}への{基礎的|きそてき}な{入学資格|にゅうがくしかく}が{得|え}られます。'})
fix('s.yrkesprogram.1', defSv='En utbildning på gymnasiet där man lär sig ett yrke, till exempel bygg eller vård.')
fix('s.naturvetenskapsprogram.1', defSv='En högskoleförberedande utbildning på gymnasiet med mycket matematik, biologi, fysik och kemi.')
reading = ('Att välja skola i Sverige', [
 'I Sverige får familjer själva välja skola. Innan barnet börjar i förskoleklass gör föräldrarna ett skolval. De kan önska en kommunal skola eller en friskola. Om det inte finns plats för alla, får de barn som bor närmast skolan oftast gå först. Kommunens beslut kallas skolplacering, och det är inte säkert att familjen får den skola som den helst ville ha.',
 'För yngre barn är det viktigt att skolan har ett fritidshem. Där kan eleverna vara före och efter lektionerna medan föräldrarna arbetar. Ett par gånger om året har klassen föräldramöte, där läraren berättar om arbetet i skolan och föräldrarna kan ställa frågor.',
 'I årskurs 9 kommer nästa stora val. Gymnasieskolan är frivillig, men nästan alla ungdomar går där. Gymnasievalet gör man på vintern, oftast på nätet. Eleven väljer flera utbildningar och skolor i den ordning som hon helst vill gå där.',
 'Det finns 18 nationella program. Sex av dem är högskoleförberedande, till exempel naturvetenskapsprogrammet, där man läser mycket matematik, biologi, fysik och kemi. De andra tolv är yrkesprogram, där man lär sig ett yrke, till exempel inom bygg eller vård.',
 'För att komma in på ett nationellt program måste man ha godkända betyg i flera ämnen, bland annat svenska, engelska och matematik. Den som saknar ett sådant betyg kan få läsa in ämnet på gymnasiet först.'],
 [ch('q1', 'detail', 'Vilka barn får oftast gå först om det inte finns plats för alla?', ['De som bor närmast skolan', 'De som har bäst betyg', 'De som söker först', 'De som har syskon på skolan'],
     'Om det inte finns plats för alla, får de barn som bor närmast skolan oftast gå först.', '{全員|ぜんいん}が{入|はい}れないときは、たいてい{学校|がっこう}のいちばん{近|ちか}くに{住|す}む{子|こ}どもが{優先|ゆうせん}されます。'),
  tf('q2', 'detail', 'Gymnasieskolan är obligatorisk.', False,
     'Gymnasieskolan är frivillig, men nästan alla ungdomar går där.', '{高校|こうこう}は{義務|ぎむ}ではありませんが、ほとんどの{若者|わかもの}が{通|かよ}います。'),
  ch('q3', 'usage', 'Vilket ord passar? En utbildning på gymnasiet där man lär sig ett yrke är ett …', ['yrkesprogram', 'fritidshem', 'föräldramöte', 'skolval'],
     'De andra tolv är yrkesprogram, där man lär sig ett yrke, till exempel inom bygg eller vård.', '{職業|しょくぎょう}を{学|まな}ぶ{高校|こうこう}の{課程|かてい}は「yrkesprogram（{職業|しょくぎょう}プログラム）」です。'),
  tf('q4', 'inference', 'Den som vill studera vidare på universitetet kan välja naturvetenskapsprogrammet.', True,
     'Sex av dem är högskoleförberedande, till exempel naturvetenskapsprogrammet, där man läser mycket matematik, biologi, fysik och kemi.', '{自然科学|しぜんかがく}プログラムは{大学進学|だいがくしんがく}{向|む}けなので、{大学|だいがく}で{学|まな}びたい{人|ひと}に{合|あ}っています。'),
  ch('q5', 'inference', 'Varför behöver yngre elever ett fritidshem?', ['Föräldrarna arbetar före och efter lektionerna', 'De har inga lektioner', 'De måste göra läxor där', 'Föräldramötet är där'],
     'Där kan eleverna vara före och efter lektionerna medan föräldrarna arbetar.', '{親|おや}が{働|はたら}いている{間|あいだ}、{授業|じゅぎょう}の{前|まえ}と{後|あと}に{子|こ}どもが{過|す}ごせる{場所|ばしょ}が{必要|ひつよう}だからです。')])
conv = ('Ni jämför hur man väljer skola i Sverige och i Japan.',
 ['Är det bra att familjer får välja skola själva? Varför eller varför inte?', 'Hur valde du gymnasium eller högskola i Japan?',
  'Vad tycker du om att man väljer ett yrke redan när man är sexton år?', 'Vad skulle du vilja fråga på ett föräldramöte?'])
fo(52, 'fran-skolval-till-gymnasieval', 'Från skolval till gymnasieval', '{学校選択|がっこうせんたく}から{高校|こうこう}の{進路選択|しんろせんたく}まで',
   'Lär dig förstå hur svenska familjer väljer skola, från den första skolan till gymnasiet, och vilka utbildningar gymnasiet har.',
   'スウェーデンの{家族|かぞく}が、{最初|さいしょ}の{学校|がっこう}から{高校|こうこう}までどのように{学校|がっこう}を{選|えら}ぶか、そして{高校|こうこう}にどんな{課程|かてい}があるかを{理解|りかい}できるようになります。',
   'B2', reading, conv, tags=['skola', 'utbildning', 'gymnasiet'])
