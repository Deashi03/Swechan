import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v2 import *

reading = ('Från ko till kyl', [
 'Mias klass åker till en gård på landet. Bonden visar hur hon mjölkar korna. Det gör hon med en maskin, två gånger om dagen.',
 '– Var tar mjölken vägen sedan? frågar Mia. – En bil hämtar den och kör den till mejeriet, säger bonden. Där gör de mjölk, grädde, ost och mycket annat.',
 'När Mia kommer hem öppnar hon kylen och tittar. Där står mellanmjölk, som de flesta i familjen dricker, och lättmjölk till Erik. Han vill ha så lite fett som möjligt.',
 'Längst in står filmjölk och yoghurt till frukost. Det finns också en burk kvarg, som Aiko äter efter träningen, och keso till salladen.',
 '– Allt det här kommer från kor, säger Mia förvånad. Erik nickar. – Och i kväll gör jag en sås med grädde till fisken, och vi har gräddfil till potatisen.',
 'Aiko skrattar. – När jag kom från Japan förstod jag inte varför det fanns så många sorter av mjölk i affären. Nu vet jag vad allt heter.',
 ], [
  ch('q1', 'detail', 'Hur ofta mjölkar bonden korna?', ['Två gånger om dagen', 'En gång i veckan', 'En gång om dagen', 'Tre gånger i veckan'],
     'Det gör hon med en maskin, två gånger om dagen.', '{農家|のうか}の{人|ひと}は1{日|にち}に2{回|かい}、{機械|きかい}で{牛|うし}の{乳|ちち}をしぼります。'),
  ch('q2', 'detail', 'Vart kör bilen mjölken?', ['Till mejeriet', 'Till affären', 'Till skolan', 'Till en annan gård'],
     '– En bil hämtar den och kör den till mejeriet, säger bonden.', '{車|くるま}が{牛乳|ぎゅうにゅう}を{集|あつ}めて{乳製品工場|にゅうせいひんこうじょう}へ{運|はこ}びます。'),
  ch('q3', 'usage', 'Varför dricker Erik lättmjölk?', ['Han vill ha så lite fett som möjligt.', 'Den är godare.', 'Den är billigare.', 'Barnen tycker om den.'],
     'Han vill ha så lite fett som möjligt.', '{低脂肪乳|ていしぼうにゅう}は{脂肪分|しぼうぶん}がとても{低|ひく}いからです。'),
  tf('q4', 'detail', 'Aiko äter keso efter träningen.', False,
     'Det finns också en burk kvarg, som Aiko äter efter träningen, och keso till salladen.', 'アイコがトレーニングのあとに{食|た}べるのはクワルクです。カッテージチーズはサラダ{用|よう}です。'),
  tf('q5', 'inference', 'Aiko tyckte att det var svårt att välja mjölk i början.', True,
     '– När jag kom från Japan förstod jag inte varför det fanns så många sorter av mjölk i affären.', '{日本|にほん}から{来|き}たばかりのころ、{牛乳|ぎゅうにゅう}の{種類|しゅるい}が{多|おお}すぎてわかりませんでした。'),
 ])
conv = ('Ni pratar om mjölk, ost och annat som görs av mjölk.',
 ['Vilken mjölk dricker du, om du dricker mjölk?', 'Har du ätit filmjölk? Vad tyckte du?', 'Vad äter du till frukost av det som görs av mjölk?', 'Är det skillnad mellan mjölken i Japan och i Sverige?'])
v2(118, 'mejeriprodukter-och-alternativ', 'Mjölk, grädde och fil', '{牛乳|ぎゅうにゅう}、{生|なま}クリーム、フィール',
   'Lär dig vad olika sorter av mjölk, grädde och ost heter i Sverige och prata om var de kommer ifrån och när man äter dem.',
   'スウェーデンでのいろいろな{牛乳|ぎゅうにゅう}、クリーム、チーズの{名前|なまえ}を{覚|おぼ}え、それがどこから{来|く}るのか、いつ{食|た}べるのかについて{話|はな}せるようになります。',
   'B1', reading, conv, tags=['mat', 'mejeri', 'handla'])
