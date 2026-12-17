import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from gk import *
fix('s.särskild-behörighet.1', explanation={
 'sv': 'Förutom den grundläggande behörigheten behöver man särskild behörighet till många utbildningar. Det betyder att man måste ha läst vissa kurser på gymnasiet, till exempel fysik eller en högre nivå i matte. Om man saknar en kurs kan man läsa den i en skola för vuxna.',
 'ja': '{多|おお}くの{教育課程|きょういくかてい}では、{基礎入学資格|きそにゅうがくしかく}に{加|くわ}えて「särskild behörighet」が{必要|ひつよう}です。{高校|こうこう}で{物理|ぶつり}やより{高|たか}いレベルの{数学|すうがく}など、{決|き}まった{科目|かもく}を{学|まな}んでいなければなりません。{足|た}りない{科目|かもく}は、{大人|おとな}のための{学校|がっこう}で{学|まな}ぶことができます。'})
fix('s.behörighet.1',
 examples=[{'sv': 'Hon saknar behörighet i matte.', 'ja': '{彼女|かのじょ}は{数学|すうがく}の{入学資格|にゅうがくしかく}が{足|た}りません。'},
           {'sv': 'Efter ett år i en skola för vuxna fick han behörighet till utbildningen.', 'ja': '{大人|おとな}のための{学校|がっこう}で1{年|ねん}{勉強|べんきょう}して、{彼|かれ}はその{課程|かてい}の{入学|にゅうがく}{資格|しかく}を{得|え}ました。'}],
 explanation={'sv': 'För att få börja på högskolan behöver man godkända betyg i vissa kurser från gymnasiet. Det kallas behörighet. Vissa utbildningar vill också att man har läst mer, till exempel mer matte. Den som saknar behörighet kan läsa de kurserna senare, i en skola för vuxna eller på folkhögskola.',
              'ja': '{大学|だいがく}に{入|はい}るには、{高校|こうこう}のいくつかの{科目|かもく}で{合格|ごうかく}の{成績|せいせき}が{必要|ひつよう}です。これを「behörighet（{入学資格|にゅうがくしかく}）」と{言|い}います。{課程|かてい}によっては、たとえば{数学|すうがく}をもっと{多|おお}く{学|まな}んでいることも{求|もと}められます。{資格|しかく}が{足|た}りない{人|ひと}は、あとで{大人|おとな}のための{学校|がっこう}やフォルクハイスコーラでその{科目|かもく}を{学|まな}べます。'})
fix('s.grundläggande-behörighet.1',
 examples=[{'sv': 'Med en examen från gymnasiet har man grundläggande behörighet.', 'ja': '{高校|こうこう}の{卒業資格|そつぎょうしかく}があれば、{基礎入学資格|きそにゅうがくしかく}があります。'},
           {'sv': 'Hon läste svenska i en skola för vuxna för att få grundläggande behörighet.', 'ja': '{彼女|かのじょ}は{基礎入学資格|きそにゅうがくしかく}を{得|え}るため、{大人|おとな}のための{学校|がっこう}でスウェーデン{語|ご}を{学|まな}びました。'}],
 explanation={'sv': 'Grundläggande behörighet är kravet för att alls få söka till universitetet. Man får det oftast med en examen från gymnasiet, men vuxna kan också läsa in det i en skola för vuxna. Man måste också kunna svenska och engelska på en viss nivå.',
              'ja': '「grundläggande behörighet」は、そもそも{大学|だいがく}に{出願|しゅつがん}するための{条件|じょうけん}です。たいていは{高校|こうこう}の{卒業資格|そつぎょうしかく}で{得|え}られますが、{大人|おとな}は{大人|おとな}のための{学校|がっこう}で{取|と}ることもできます。スウェーデン{語|ご}と{英語|えいご}も{一定|いってい}のレベルが{必要|ひつよう}です。'})
fix('s.uppdragsgivare.1',
 examples=[{'sv': 'Uppdragsgivaren för mitt exjobb är ett stort företag i Malmö.', 'ja': '{私|わたし}の{卒業研究|そつぎょうけんきゅう}の{依頼主|いらいぬし}は、マルメの{大|おお}きな{会社|かいしゃ}です。'},
           {'sv': 'Hennes uppdragsgivare ville veta hur kunderna använde appen.', 'ja': '{彼女|かのじょ}の{依頼主|いらいぬし}は、{客|きゃく}がアプリをどう{使|つか}っているかを{知|し}りたがっていました。'}],
 explanation={'sv': 'Många exjobb görs åt en uppdragsgivare, till exempel ett företag, en kommun eller en myndighet. Uppdragsgivaren har en fråga som de vill ha svar på, och studenten försöker hitta svaret. Det kan leda till ett jobb efter examen.',
              'ja': '{多|おお}くの{卒業研究|そつぎょうけんきゅう}は、{会社|かいしゃ}、{自治体|じちたい}、{役所|やくしょ}などの{依頼主|いらいぬし}のために{行|おこな}われます。{依頼主|いらいぬし}には{答|こた}えを{知|し}りたい{問|と}いがあり、{学生|がくせい}がその{答|こた}えを{探|さが}します。{卒業後|そつぎょうご}の{就職|しゅうしょく}につながることもあります。'})
fix('s.studievägledning.1',
 examples=[{'sv': 'Universitetet erbjuder studievägledning för alla studenter.', 'ja': '{大学|だいがく}はすべての{学生|がくせい}に{履修相談|りしゅうそうだん}を{提供|ていきょう}しています。'},
           {'sv': 'Han gick till studievägledningen när han ville byta utbildning.', 'ja': '{彼|かれ}は{課程|かてい}を{変|か}えたくなったとき、{履修相談|りしゅうそうだん}の{窓口|まどぐち}に{行|い}きました。'}],
 explanation={'sv': 'Alla svenska universitet har studievägledning. Dit kan man gå om man inte vet vilka kurser man ska välja, om man vill byta utbildning eller om det inte går bra att studera. Det kostar inget, och man kan ofta boka ett möte på nätet.',
              'ja': 'スウェーデンの{大学|だいがく}にはどこにも「studievägledning」があります。どの{科目|かもく}を{選|えら}べばよいかわからないとき、{課程|かてい}を{変|か}えたいとき、{勉強|べんきょう}がうまくいかないときに{行|い}くことができます。{無料|むりょう}で、たいていインターネットで{予約|よやく}できます。'})
fix('s.studievägledare.1',
 examples=[{'sv': 'Studievägledaren hjälpte mig att välja kurser.', 'ja': '{履修|りしゅう}アドバイザーが、{科目|かもく}を{選|えら}ぶのを{手伝|てつだ}ってくれました。'},
           {'sv': 'Studievägledaren förklarade vilka kurser hon behövde för att få söka.', 'ja': '{履修|りしゅう}アドバイザーは、{出願|しゅつがん}するために{彼女|かのじょ}にどの{科目|かもく}が{必要|ひつよう}かを{説明|せつめい}しました。'}],
 explanation={'sv': 'En studievägledare på universitetet vet mycket om kurser, utbildningar och regler. Hen lyssnar på vad studenten vill och hjälper till att hitta en väg. Studievägledaren har tystnadsplikt, så man kan också berätta om problem.',
              'ja': '{大学|だいがく}の「studievägledare」は、{科目|かもく}、{課程|かてい}、{規則|きそく}についてよく{知|し}っています。{学生|がくせい}の{希望|きぼう}を{聞|き}き、{道|みち}を{見|み}つける{手助|てだす}けをします。{守秘義務|しゅひぎむ}があるので、{悩|なや}みを{話|はな}すこともできます。'})
fix('s.vägleda.1', examples=[
 {'sv': 'Hennes handledare vägledde henne under det första året.', 'ja': '{彼女|かのじょ}の{指導者|しどうしゃ}は、{最初|さいしょ}の1{年|ねん}の{間|あいだ}{彼女|かのじょ}を{導|みちび}きました。'},
 {'sv': 'Läraren vägledde henne när hon skulle välja skola.', 'ja': '{学校|がっこう}を{選|えら}ぶとき、{先生|せんせい}が{彼女|かのじょ}を{導|みちび}きました。'}],
 explanation={'sv': 'Att vägleda betyder att man hjälper någon att hitta rätt, ungefär som när man visar vägen för någon som inte hittar rätt väg. Ordet används ofta om viktiga val, till exempel vad man ska studera eller vilket jobb man ska söka. Den som vägleder bestämmer inte, utan hjälper den andra att tänka.',
              'ja': '「vägleda」は、{道|みち}がわからない{人|ひと}に{道|みち}を{教|おし}えるように、{誰|だれ}かが{正|ただ}しい{方向|ほうこう}を{見|み}つけられるよう{助|たす}けることです。{何|なに}を{勉強|べんきょう}するか、どんな{仕事|しごと}に{応募|おうぼ}するかなど、{大切|たいせつ}な{選択|せんたく}についてよく{使|つか}います。{導|みちび}く{人|ひと}は{決|き}めるのではなく、{相手|あいて}が{自分|じぶん}で{考|かんが}えられるように{手助|てだす}けします。'})
fix('s.studieval.1',
 examples=[{'sv': 'Studievalet är svårt när man är intresserad av allt.', 'ja': '{何|なに}にでも{興味|きょうみ}があると、{進路|しんろ}を{選|えら}ぶのは{難|むずか}しいです。'},
           {'sv': 'Hennes studieval blev till slut en utbildning i socialt arbete.', 'ja': '{彼女|かのじょ}が{最終的|さいしゅうてき}に{選|えら}んだのは、{社会福祉|しゃかいふくし}の{課程|かてい}でした。'}],
 explanation={'sv': 'Studieval är ett ord som man ofta hör i skolan och på universitetet. Ett studieval kan vara stort, som att välja ett utbildningsprogram på fem år, eller mindre, som att välja en kurs. Inför viktiga studieval kan man få hjälp av en studievägledare.',
              'ja': '「studieval」は{学校|がっこう}や{大学|だいがく}でよく{聞|き}く{言葉|ことば}です。5{年間|ねんかん}の{課程|かてい}を{選|えら}ぶような{大|おお}きな{選択|せんたく}も、{一|ひと}つの{科目|かもく}を{選|えら}ぶような{小|ちい}さな{選択|せんたく}もあります。{大切|たいせつ}な{選択|せんたく}の{前|まえ}には、アドバイザーに{助|たす}けてもらえます。'})
fix('s.behörighet.2',
 defSv='Rätt att använda något, till exempel när en app får använda saker i mobilen.',
 defJa='{何|なに}かを{使|つか}う{権利|けんり}。たとえば、アプリがスマホの{中|なか}のものを{使|つか}えるようにすること。',
 examples=[{'sv': 'Appen ber om behörighet att se var du är.', 'ja': 'そのアプリは、あなたの{居場所|いばしょ}を{見|み}る{許可|きょか}を{求|もと}めています。'},
           {'sv': 'Gå in i inställningarna och ta bort appens behörighet till dina kontakter.', 'ja': '{設定|せってい}を{開|ひら}いて、アプリの{連絡先|れんらくさき}へのアクセス{許可|きょか}を{取|と}り{消|け}してください。'}])
fix('s.särskild-behörighet.1',
 defSv='De extra kurser och betyg som man behöver för en viss utbildning, till exempel mer matte för att läsa teknik.',
 defJa='ある{教育課程|きょういくかてい}のために{必要|ひつよう}な{追加|ついか}の{科目|かもく}や{成績|せいせき}。{例|たと}えば、{工学|こうがく}を{学|まな}ぶためのより{多|おお}くの{数学|すうがく}。',
 examples=[{'sv': 'För att läsa medicin behöver man särskild behörighet i kemi och biologi.', 'ja': '{医学|いがく}を{学|まな}ぶには、{化学|かがく}と{生物|せいぶつ}の{特別入学資格|とくべつにゅうがくしかく}が{必要|ひつよう}です。'},
           {'sv': 'Han saknade särskild behörighet i fysik och kunde inte söka utbildningen.', 'ja': '{彼|かれ}は{物理|ぶつり}の{特別入学資格|とくべつにゅうがくしかく}がなかったので、その{課程|かてい}に{出願|しゅつがん}できませんでした。'}])
reading = ('Att välja rätt', [
 'Många studenter vet inte vad de ska läsa. Då kan de få studievägledning. Alla svenska universitet har studievägledare, som vet mycket om kurser, utbildningar och regler. Studievägledaren bestämmer inte åt studenten, utan vägleder och hjälper studenten att tänka själv.',
 'Man kan boka ett vägledningssamtal, ofta på nätet. Ett sådant samtal tar ungefär en timme. Studievägledaren frågar vad man är intresserad av och vad man vill bli. Det är bra att skriva ner sina frågor innan, så att man får hjälp med sitt studieval.',
 'En vanlig fråga gäller behörighet. För att alls få söka till universitetet behöver man grundläggande behörighet, oftast godkända betyg från gymnasiet. Många utbildningar vill också att man har särskild behörighet, alltså vissa extra kurser. Den som vill läsa medicin måste till exempel ha läst mer kemi och biologi.',
 'Studievägledaren kan också svara på frågor om examensarbetet. Vissa studenter gör sitt arbete åt en uppdragsgivare, till exempel ett företag eller en kommun. Det kan leda till ett jobb efter examen.',
 'Andra vill veta hur ett slutseminarium går till. Där har varje uppsats en opposition: en annan student har läst texten noga och ställer frågor om den inför gruppen.'],
 [ch('q1', 'detail', 'Vad gör en studievägledare?', ['Hjälper studenten att tänka själv', 'Bestämmer vad studenten ska läsa', 'Skriver studentens uppsats', 'Ger betyg på kurser'],
     'Studievägledaren bestämmer inte åt studenten, utan vägleder och hjälper studenten att tänka själv.',
     'アドバイザーは{学生|がくせい}の{代|か}わりに{決|き}めず、{学生|がくせい}が{自分|じぶん}で{考|かんが}えられるよう{手助|てだす}けします。'),
  tf('q2', 'detail', 'Ett vägledningssamtal tar ungefär en timme.', True,
     'Ett sådant samtal tar ungefär en timme.', '{相談|そうだん}の{面談|めんだん}はだいたい1{時間|じかん}です。'),
  ch('q3', 'usage', 'Vad behöver alla för att få söka till universitetet?', ['Grundläggande behörighet', 'Särskild behörighet', 'En uppdragsgivare', 'En opposition'],
     'För att alls få söka till universitetet behöver man grundläggande behörighet, oftast godkända betyg från gymnasiet.',
     '{大学|だいがく}に{出願|しゅつがん}するには、まず{基礎入学資格|きそにゅうがくしかく}が{必要|ひつよう}です。'),
  tf('q4', 'inference', 'Den som inte har läst mer kemi och biologi kan inte börja läsa medicin direkt.', True,
     'Den som vill läsa medicin måste till exempel ha läst mer kemi och biologi.',
     '{医学|いがく}には{化学|かがく}と{生物|せいぶつ}の{特別入学資格|とくべつにゅうがくしかく}が{必要|ひつよう}なので、それがないとすぐには{始|はじ}められません。'),
  ch('q5', 'usage', 'Vilket ord passar? ”Företaget är … för hennes exjobb.”', ['uppdragsgivare', 'studievägledare', 'opposition', 'behörighet'],
     'Vissa studenter gör sitt arbete åt en uppdragsgivare, till exempel ett företag eller en kommun.', '{卒業研究|そつぎょうけんきゅう}を{頼|たの}む{会社|かいしゃ}は「uppdragsgivare（{依頼主|いらいぬし}）」です。')])
conv = ('Ni pratar om hur man väljer utbildning.',
 ['Vem hjälpte dig när du valde utbildning?', 'Skulle du vilja boka ett vägledningssamtal? Vad skulle du fråga om?',
  'Finns det något som liknar behörighet för att komma in på universitetet i Japan?', 'Vad är viktigast för dig när du gör ett studieval?'])
gk(93, 'studievagledning-och-behorighet', 'Studievägledning och behörighet', '{履修相談|りしゅうそうだん}と{入学資格|にゅうがくしかく}',
   'Lär dig var man kan få hjälp när man ska välja utbildning, vad man behöver för att få söka till universitetet och vilka frågor studenter ofta har.',
   '{教育課程|きょういくかてい}を{選|えら}ぶときにどこで{助|たす}けてもらえるか、{大学|だいがく}に{出願|しゅつがん}するために{何|なに}が{必要|ひつよう}か、そして{学生|がくせい}がよく{持|も}つ{疑問|ぎもん}について{学|まな}びます。',
   'B2', reading, conv, tags=['utbildning', 'universitet'])
