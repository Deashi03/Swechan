import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v2 import *

reading = ('Var ska vi ställa bilen?', [
 'Lars och Yuki ska åka in till stan och handla på lördagen. Det är svårt att hitta en ledig parkering i centrum, så de bestämmer sig för att ställa bilen i parkeringshuset vid torget.',
 'På en skylt står det vad det kostar att parkera per timme. – Det är ganska dyrt, säger Yuki. – Ja, men vi stannar bara i två timmar, svarar Lars.',
 'Det finns en parkeringsautomat på varje våning, men Lars betalar hellre med parkeringsappen i mobilen. Då kan han se hur länge han har stått där och lägga till mer tid om de behöver.',
 'På vägen hem stannar de vid ett litet kafé på en liten gata. Där behöver man inte betala någon parkeringsavgift, men man får bara stå i en timme. Lars lägger p-skivan innanför vindrutan och ställer den på deras ankomsttid.',
 'När de kommer ut efter en kopp kaffe och en bulle ser de en bil som står för nära ett övergångsställe. Den har fått en lapp på vindrutan. – Den föraren felparkerade, säger Yuki. – Det blir en dyr fika.',
 ], [
  ch('q1', 'detail', 'Var ställer Lars och Yuki bilen i centrum?', ['I parkeringshuset vid torget', 'På gatan', 'Hemma hos en vän', 'Vid kaféet'],
     'Det är svårt att hitta en ledig parkering i centrum, så de bestämmer sig för att ställa bilen i parkeringshuset vid torget.', '{中心街|ちゅうしんがい}では{空|あ}いている{駐車場|ちゅうしゃじょう}を{見|み}つけにくいので、{広場|ひろば}の{近|ちか}くの{立体駐車場|りったいちゅうしゃじょう}に{止|と}めます。'),
  ch('q2', 'usage', 'Varför betalar Lars med appen?', ['Han kan se tiden och lägga till mer tid.', 'Parkeringsautomaten är trasig.', 'Det är gratis med appen.', 'Yuki vill det.'],
     'Då kan han se hur länge han har stått där och lägga till mer tid om de behöver.', 'アプリなら{駐車|ちゅうしゃ}した{時間|じかん}が{分|わ}かり、{必要|ひつよう}なら{時間|じかん}を{延長|えんちょう}できます。'),
  tf('q3', 'detail', 'Vid kaféet kostar det pengar att parkera.', False,
     'Där behöver man inte betala någon parkeringsavgift, men man får bara stå i en timme.', 'カフェの{前|まえ}では{駐車|ちゅうしゃ}{料金|りょうきん}は{要|い}りませんが、1{時間|じかん}しか{止|と}められません。'),
  ch('q4', 'usage', 'Vad visar p-skivan?', ['När de kom dit', 'Hur mycket de har betalat', 'Var de bor', 'När affären stänger'],
     'Lars lägger p-skivan innanför vindrutan och ställer den på deras ankomsttid.', 'パーキングディスクは、{車|くるま}が{着|つ}いた{時刻|じこく}を{示|しめ}します。'),
  tf('q5', 'inference', 'Föraren av den andra bilen måste nog betala för att han parkerade fel.', True,
     'Den har fått en lapp på vindrutan.', 'フロントガラスに{紙|かみ}が{貼|は}られているので、{違法|いほう}{駐車|ちゅうしゃ}の{罰金|ばっきん}を{払|はら}わなければならないでしょう。'),
 ])
conv = ('Du ska åka bil in till stan och behöver parkera.',
 ['Var brukar du parkera när du åker in till stan?', 'Betalar du hellre med en app eller i en automat?', 'Har du fått betala för att du parkerade fel?', 'Hur skiljer sig parkering i Japan och i Sverige?'])
v2(164, 'parkera-och-betala-i-stan', 'Parkera och betala i stan', '{駐車|ちゅうしゃ}して{料金|りょうきん}を{払|はら}う',
   'Lär dig hitta en plats för bilen, förstå vad det kostar och betala rätt, så att du inte får betala för att du har parkerat fel.',
   '{車|くるま}を{止|と}める{場所|ばしょ}を{見|み}つけ、{料金|りょうきん}を{理解|りかい}して{正|ただ}しく{払|はら}い、{違法|いほう}{駐車|ちゅうしゃ}にならないようにできるようになります。',
   'B1', reading, conv, tags=['bil', 'parkering', 'stan'])
