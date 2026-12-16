import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v3 import *
fix('s.sätta-upp.1', defSv='Sätta något på en vägg eller högt upp så att det sitter fast.',
    defJa='{何|なに}かを{壁|かべ}や{高|たか}いところに{取|と}り{付|つ}けて、{落|お}ちないようにする。')
fix('s.sätta-upp.2', examples=[
    {'sv': 'Teatern sätter upp en pjäs av Strindberg i höst.', 'ja': 'その{劇場|げきじょう}は{今年|ことし}の{秋|あき}、ストリンドベリの{劇|げき}を{上演|じょうえん}します。'},
    {'sv': 'Pjäsen har satts upp i många länder i Europa.', 'ja': 'その{劇|げき}は、ヨーロッパの{多|おお}くの{国|くに}で{上演|じょうえん}されてきました。'}])
reading = ('Kenji går med i fotoklubben', [
 'Kenji har länge tyckt om att fotografera. En dag ser han en affisch på biblioteket: ”Fotoklubben söker nya medlemmar!” Klubben håller till i källaren under biblioteket och träffas varje torsdag.',
 'På torsdagen går Kenji ner till klubblokalen. Det är ett stort rum med bord, gamla kameror och bilder på väggarna. – Hej, är du ny? frågar en kvinna. Jag heter Karin. Vi tycker om nykomlingar!',
 'Karin berättar att alla i klubben är amatörer. Ingen får betalt för sina bilder. Men några är riktiga entusiaster som fotograferar varje dag. En av dem har fördjupat sig i gamla japanska kameror och vill gärna prata med Kenji om dem.',
 'I vår planerar klubben ett större arrangemang: en utställning i biblioteket. Temat är ”Staden på natten”. Alla medlemmar får visa två bilder.',
 'Innan Kenji går hem hjälper han Karin att sätta upp en affisch om utställningen i hallen. Sedan skriver han sitt namn på anmälningslistan som sitter på dörren. Nu måste han bara ta en riktigt bra bild!'],
 [ch('q1', 'detail', 'Var håller fotoklubben till?', ['I källaren under biblioteket', 'I skolans matsal', 'Hemma hos Karin', 'I en park'],
     'Klubben håller till i källaren under biblioteket och träffas varje torsdag.', 'クラブは{図書館|としょかん}の{地下|ちか}を{拠点|きょてん}にしていて、{毎週|まいしゅう}{木曜日|もくようび}に{集|あつ}まります。'),
  tf('q2', 'detail', 'Medlemmarna får betalt för sina bilder.', False,
     'Ingen får betalt för sina bilder.', 'メンバーは{全員|ぜんいん}アマチュアで、{写真|しゃしん}でお{金|かね}をもらう{人|ひと}はいません。'),
  ch('q3', 'usage', 'Vad betyder det att en medlem har fördjupat sig i gamla japanska kameror?', ['Han vet mycket om dem och har lagt mycket tid på dem.', 'Han har just köpt en sådan kamera.', 'Han har tappat bort sin kamera.', 'Han säljer gamla kameror.'],
     'En av dem har fördjupat sig i gamla japanska kameror och vill gärna prata med Kenji om dem.', '「fördjupa sig」は、あることにたくさんの{時間|じかん}を{使|つか}って{深|ふか}く{学|まな}ぶことです。その{人|ひと}は{古|ふる}い{日本|にほん}のカメラにとても{詳|くわ}しいのです。'),
  tf('q4', 'inference', 'Kenji vill vara med på utställningen.', True,
     'Sedan skriver han sitt namn på anmälningslistan som sitter på dörren.', 'ケンジは{申込者名簿|もうしこみしゃめいぼ}に{名前|なまえ}を{書|か}いたので、{展示会|てんじかい}に{参加|さんか}したいとわかります。'),
  ch('q5', 'detail', 'Vad är temat för utställningen?', ['Staden på natten', 'Gamla kameror', 'Sommar i Sverige', 'Djur i skogen'],
     'Temat är ”Staden på natten”.', '{展示会|てんじかい}のテーマは「{夜|よる}の{町|まち}」です。')])
conv = ('Ni pratar om klubbar och föreningar för fritiden.',
 ['Är du med i en klubb eller förening? Vad gör ni där?', 'Hur känns det att vara nykomling i en ny grupp?',
  'Finns det något du vill fördjupa dig i på din fritid?', 'Vilka hobbyklubbar är vanliga i Japan och i Sverige?'])
v3(187, 'hobbyklubbar', 'Hobbyklubbar', '{趣味|しゅみ}のクラブ',
   'Lär dig berätta om en klubb för din hobby: var den håller till, vilka som är med och hur du anmäler dig till något som klubben ordnar.',
   '{趣味|しゅみ}のクラブについて、どこで{集|あつ}まるか、どんな{人|ひと}がいるか、クラブの{催|もよお}しにどう{申|もう}し{込|こ}むかを{話|はな}せるようになります。',
   'B1', reading, conv, tags=['fritid', 'hobby', 'förening'])
