import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from vd import *
fix('s.vinka-av.1', examples=[{'sv': 'Vi vinkade av dem när tåget gick.', 'ja': '{電車|でんしゃ}が{出|で}るとき、{私|わたし}たちは{手|て}を{振|ふ}って{彼|かれ}らを{見送|みおく}りました。'}])
fix('s.skiljas.1', examples=[{'sv': 'Vi skildes utanför skolan.', 'ja': '{私|わたし}たちは{学校|がっこう}の{前|まえ}で{別|わか}れました。'}])
reading = ('Besök från Göteborg', [
 'Lena och hennes son Albin har hälsat på hos Lenas syster Karin i tre dagar. Albin är sex år och mycket frågvis. – Varför har du så många böcker? Varför är katten svart? Var bor fåglarna på vintern? Karin skrattar och svarar så gott hon kan.',
 'Sista morgonen dricker Lena och Karin kaffe i köket. – Det har varit så skönt att ses, eller hur? säger Lena. – Samma här, svarar Karin. Jag har inte skrattat så mycket på länge. – Jag vill inte åka hem i dag, säger Albin. – Inte jag heller, säger Lena.',
 'Sedan berättar Lena att hon kanske ska byta jobb. Hon vill arbeta mindre och vara mer hemma med Albin. – Om jag förstår dig rätt vill du sluta på kontoret och börja i en butik nära hemmet? frågar Karin. – Ja, det stämmer, säger Lena.',
 '– Jag vill också jobba i en butik, säger Albin. – Jag med! säger Karin. Då kan jag äta glass hela dagen. Alla skrattar.',
 'Vid tolv bär de ut väskorna till bilen. Albin tar Karins hand och säger mycket formellt: – Adjö, kära moster. – Hej då, kör försiktigt! säger Karin. De skiljs utanför huset, och Karin står kvar och vinkar av dem tills bilen inte syns längre.'],
 [ch('q1', 'detail', 'Hur gammal är Albin?', ['Sex år', 'Tre år', 'Tio år', 'Tolv år'],
     'Albin är sex år och mycket frågvis.', 'アルビンは6{歳|さい}です。'),
  ch('q2', 'usage', 'Vad svarar Lena när Albin säger att han inte vill åka hem?', ['Inte jag heller', 'Jag med', 'Samma här', 'Eller hur'],
     '– Inte jag heller, säger Lena.', 'アルビンの{文|ぶん}に「inte」があるので、「inte jag heller（{私|わたし}も{帰|かえ}りたくない）」と{答|こた}えます。'),
  tf('q3', 'detail', 'Lena vill arbeta mer än förut.', False,
     'Hon vill arbeta mindre och vara mer hemma med Albin.', 'レーナは{仕事|しごと}を{減|へ}らして、アルビンともっと{家|いえ}にいたいと{思|おも}っています。'),
  ch('q4', 'usage', 'Varför säger Karin ”Om jag förstår dig rätt”?', ['Hon vill se om hon har förstått Lena', 'Hon tycker inte om Lenas plan', 'Hon har inte hört vad Lena sa', 'Hon vill avsluta samtalet'],
     '– Om jag förstår dig rätt vill du sluta på kontoret och börja i en butik nära hemmet? frågar Karin.', 'カリンはレーナの{話|はなし}を{自分|じぶん}の{言葉|ことば}で{言|い}い{直|なお}して、{正|ただ}しく{理解|りかい}したか{確|たし}かめています。'),
  tf('q5', 'inference', 'Albin säger adjö på skämt.', True,
     'Albin tar Karins hand och säger mycket formellt: – Adjö, kära moster.', '6{歳|さい}の{子|こ}どもが{改|あらた}まった「adjö」を{使|つか}うのは、ふざけているからです。')])
conv = ('En vän har hälsat på hos dig och ska åka hem. Ni pratar en sista gång och säger hej då.',
 ['Hur säger du att du håller med någon? Ge några exempel.', 'När säger du jag med och när säger du inte jag heller?',
  'Hur säger man hej då i Japan när någon åker iväg? Vinkar man av dem?', 'Var du ett frågvist barn? Vad frågade du om?'])
vd(103, 'halla-med-och-saga-hej-da', 'Hålla med och säga hej då', '{同意|どうい}して{別|わか}れのあいさつをする',
   'Lär dig säga att du tycker eller känner samma sak som någon, kontrollera att du har förstått rätt och säga hej då på olika sätt.',
   '{相手|あいて}と{同|おな}じように{思|おも}う、{感|かん}じると{伝|つた}え、{正|ただ}しく{理解|りかい}したか{確|たし}かめ、いろいろな{言|い}い{方|かた}で{別|わか}れのあいさつができるようになります。',
   'B1', reading, conv, tags=['samtal', 'hålla med', 'hälsningar'])
