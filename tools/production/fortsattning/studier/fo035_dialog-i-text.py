import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fo import *
fix('s.målande.1', explanation={
    'sv': 'En målande text är så tydlig att man ser bilden framför sig, nästan som en tavla. Författaren använder färger, ljud och lukter i stället för vanliga ord som fin och bra. Ordet kommer från måla, men man använder det om språk och inte om tavlor. En text med många detaljer kan vara noggrann utan att vara målande.',
    'ja': '「målande」な{文章|ぶんしょう}は、まるで{絵|え}のように{情景|じょうけい}が{目|め}の{前|まえ}に{浮|う}かぶほどはっきりしています。{作者|さくしゃ}は「fin（すてきな）」や「bra（よい）」のようなありふれた{言葉|ことば}ではなく、{色|いろ}や{音|おと}、においを{使|つか}います。「måla（{描|えが}く、{塗|ぬ}る）」から{来|き}た{言葉|ことば}ですが、{絵|え}ではなく{言葉|ことば}について{使|つか}います。{細|こま}かいことがたくさん{書|か}かれた{文章|ぶんしょう}は{正確|せいかく}でも、{生|い}き{生|い}きとしているとは{限|かぎ}りません。'})
fix('s.manus.1', defSv='En text med allt som ska sägas och göras i en film, på teatern eller på tv.',
    defJa='{映画|えいが}や{劇|げき}、テレビで{言|い}うことやすることが、すべて{書|か}かれた{文章|ぶんしょう}。')
fix('s.direkt-tal.1', explanation={
    'sv': 'Direkt tal visar orden precis som de sades, med jag och nu: ”Jag kommer i morgon”, sa hon. Om man i stället berättar vad någon sa, använder man att: Hon sa att hon skulle komma dagen efter. Direkt tal gör en text mer levande.',
    'ja': '{直接話法|ちょくせつわほう}は、{言葉|ことば}を{言|い}われたとおりに、「jag（{私|わたし}）」や「nu（{今|いま}）」のまま{伝|つた}えます：「{明日|あした}{行|い}きます」と{彼女|かのじょ}は{言|い}った。{誰|だれ}かが{言|い}ったことを{自分|じぶん}の{言葉|ことば}で{伝|つた}えるときは、「att」を{使|つか}います：{彼女|かのじょ}は{翌日|よくじつ}{来|く}ると{言|い}った。{直接話法|ちょくせつわほう}を{使|つか}うと、{文章|ぶんしょう}が{生|い}き{生|い}きとします。'})
reading = ('Hur man skriver dialog', [
 'En berättelse blir mer levande om läsaren får använda sina sinnen. En målande beskrivning visar vad personerna ser, hör och känner. Men lika viktigt är att läsaren får höra personerna själva. Det gör författaren med dialog.',
 'En dialog består av repliker. En replik är det som en person säger innan någon annan tar över. I svenska böcker börjar varje replik oftast med ett talstreck på en ny rad: – Kommer du i kväll? Citattecken finns också, men de är vanligare i tidningar. I japanska böcker använder man i stället 「」.',
 'När man skriver exakt de ord som någon säger, kallas det direkt tal. Om man i stället berättar med egna ord vad någon har sagt, kallas det indirekt tal. Repliken – Jag är trött, sa Ali blir då: Ali sa att han var trött. Direkt tal gör texten mer levande, medan indirekt tal är kortare och vanligt i nyheter.',
 'Verbet efter en replik säger mycket om hur något sägs. Den som muttrar talar lågt och är ofta irriterad. Den som utbrister säger något plötsligt och högt: – Men det är ju du! Om författaren bara skriver sa hela tiden, blir texten lätt tråkig.',
 'Ett manus till en film eller till teatern ser annorlunda ut. Där står bara namnet på personen och repliken, och ibland en kort beskrivning av vad som händer. De som spelar visar själva med rösten hur något ska sägas.'],
 [ch('q1', 'detail', 'Hur börjar en replik oftast i svenska böcker?', ['Med ett talstreck på en ny rad', 'Med citattecken', 'Med 「」', 'Med personens namn'],
     'I svenska böcker börjar varje replik oftast med ett talstreck på en ny rad: – Kommer du i kväll?', 'スウェーデンの{本|ほん}では、{台詞|せりふ}はたいてい{新|あたら}しい{行|ぎょう}のダッシュで{始|はじ}まります。'),
  tf('q2', 'detail', 'Indirekt tal är vanligt i nyheter.', True,
     'Direkt tal gör texten mer levande, medan indirekt tal är kortare och vanligt i nyheter.', '{間接話法|かんせつわほう}は{短|みじか}く、ニュースでよく{使|つか}われます。'),
  ch('q3', 'usage', 'Vilket ord passar? – Typiskt, … han tyst när bussen inte kom.', ['muttrade', 'utbrast', 'sjöng', 'skrattade'],
     'Den som muttrar talar lågt och är ofta irriterad.', '{小|ちい}さな{声|こえ}で、いらいらして{言|い}うのは「muttra（ぶつぶつ{言|い}う）」です。'),
  tf('q4', 'inference', 'I ett manus står det alltid ett verb som visar hur en replik ska sägas.', False,
     'Där står bara namnet på personen och repliken, och ibland en kort beskrivning av vad som händer.', '{台本|だいほん}には{人物|じんぶつ}の{名前|なまえ}と{台詞|せりふ}だけが{書|か}かれていて、{言|い}い{方|かた}を{示|しめ}す{動詞|どうし}はありません。'),
  ch('q5', 'inference', 'När blir en text lätt tråkig, enligt texten?', ['När författaren bara skriver sa hela tiden', 'När den har mycket dialog', 'När den använder talstreck', 'När den är målande'],
     'Om författaren bara skriver sa hela tiden, blir texten lätt tråkig.', 'いつも「sa（{言|い}った）」だけを{使|つか}うと、{文章|ぶんしょう}は{退屈|たいくつ}になりがちです。')])
conv = ('Ni läser en kort dialog högt och pratar om hur man skriver repliker.',
 ['Vad är skillnaden mellan att skriva dialog på japanska och på svenska?', 'Gillar du böcker med mycket dialog eller mycket beskrivning?',
  'Skriv om en mening i direkt tal till indirekt tal och läs den för din partner.', 'Vilka verb kan man använda i stället för sa? Visa med rösten hur de låter.'])
fo(35, 'dialog-i-text', 'Dialog i text', '{文章|ぶんしょう}の{中|なか}の{会話|かいわ}',
   'Lär dig förstå och skriva dialog på svenska: hur repliker skrivs, skillnaden mellan direkt och indirekt tal och vilka verb som visar hur något sägs.',
   'スウェーデン{語|ご}の{会話文|かいわぶん}を{理解|りかい}して{書|か}けるようになります。{台詞|せりふ}の{書|か}き{方|かた}、{直接話法|ちょくせつわほう}と{間接話法|かんせつわほう}の{違|ちが}い、{言|い}い{方|かた}を{表|あらわ}す{動詞|どうし}を{学|まな}びます。',
   'B2', reading, conv, tags=['litteratur', 'dialog', 'texttyper'])
