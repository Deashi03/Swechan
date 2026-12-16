import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fo import *
fix('s.språng.1', explanation={
 'sv': 'Ett språng är ett stort hopp. I matematik har en graf ett språng där värdet plötsligt hoppar, så att man måste lyfta pennan för att fortsätta rita. Grafen har alltså ett avbrott där. Ordet används också om stora framsteg: ett stort språng framåt.',
 'ja': '「språng」は{大|おお}きなジャンプのことです。{数学|すうがく}では、{値|あたい}が{急|きゅう}に{跳|と}んで、ペンを{離|はな}さないと{続|つづ}きが{描|か}けないところを{言|い}います。つまり、グラフはそこで{途切|とぎ}れています。「ett stort språng framåt（{大|おお}きな{飛躍|ひやく}）」のように、{大|おお}きな{進歩|しんぽ}にも{使|つか}います。'})
fix('s.slutet-intervall.1',
 examples=[{'sv': 'I det slutna intervallet [1, 3] är talet 3 med.', 'ja': '{閉区間|へいくかん} [1, 3] には 3 が{含|ふく}まれます。'},
  {'sv': 'Vi ritar grafen i det slutna intervallet 0 ≤ x ≤ 5.', 'ja': '{閉区間|へいくかん} 0 ≤ x ≤ 5 でグラフを{描|か}きます。'}],
 explanation={
 'sv': 'I ett slutet intervall är ändpunkterna med. Man skriver det med raka parenteser, [1, 3], eller med ≤. På en tallinje ritar man ändpunkterna som fyllda prickar. Motsatsen är ett öppet intervall.',
 'ja': '「slutet intervall」は、{両端|りょうはし}の{点|てん}を{含|ふく}む{区間|くかん}です。[1, 3] のように{角|かく}かっこで{書|か}くか、≤ の{記号|きごう}を{使|つか}います。{数直線|すうちょくせん}では、{端|はし}の{点|てん}を{塗|ぬ}りつぶした{丸|まる}で{表|あらわ}します。{反対|はんたい}は「öppet intervall（{開区間|かいくかん}）」です。'})
reading = ('Att närma sig ett tal', [
 'Ett av de viktigaste begreppen i matematiken är gränsvärde. Ett gränsvärde är det tal som ett uttryck kommer närmare och närmare. Ta talföljden 1, 1/2, 1/4, 1/8 och så vidare. Varje tal är hälften av det förra. Talen blir aldrig exakt noll, men skillnaden mot noll blir till slut försumbar. Man säger att talföljden konvergerar mot noll och att gränsvärdet är noll.',
 'Alla talföljder har inte ett gränsvärde. Talföljden 1, 2, 4, 8 och så vidare blir större och större i oändlighet. Den divergerar. Även en talföljd som hoppar fram och tillbaka, som 1, −1, 1, −1, divergerar, eftersom den inte närmar sig något bestämt tal.',
 'Gränsvärden syns också i grafer. Titta på grafen till funktionen 1/x. När x blir större och större kommer kurvan närmare och närmare x-axeln, men den når den aldrig. Linjen y = 0 är därför en asymptot till grafen. Funktionen är odefinierad för x = 0, eftersom man inte kan dela med noll. Där finns ingen punkt på grafen.',
 'Många grafer kan man rita utan att lyfta pennan. Men en del grafer har ett språng, alltså ett ställe där värdet plötsligt hoppar upp eller ner. Ett exempel är priset för att skicka ett brev: när brevet blir tyngre än en viss vikt hoppar priset till nästa nivå.',
 'När man studerar en funktion säger man ofta i vilket intervall man tittar på den. I ett slutet intervall, till exempel 1 ≤ x ≤ 3, är båda ändpunkterna med. Man tar alltså också med värdena för x = 1 och x = 3.'],
 [ch('q1', 'detail', 'Vad är gränsvärdet för talföljden 1, 1/2, 1/4, 1/8 …?', ['Noll', 'Ett', 'Två', 'Det finns inget gränsvärde'],
     'Man säger att talföljden konvergerar mot noll och att gränsvärdet är noll.', 'この{数列|すうれつ}は 0 に{収束|しゅうそく}し、{極限|きょくげん}は 0 です。'),
  tf('q2', 'detail', 'Talföljden 1, −1, 1, −1 … konvergerar.', False,
     'Även en talföljd som hoppar fram och tillbaka, som 1, −1, 1, −1, divergerar, eftersom den inte närmar sig något bestämt tal.', '{決|き}まった{数|かず}に{近|ちか}づかないので、{発散|はっさん}します。'),
  ch('q3', 'usage', 'Vad kallas linjen y = 0 för grafen till 1/x?', ['En asymptot', 'Ett språng', 'Ett gränsvärde', 'Ett slutet intervall'],
     'Linjen y = 0 är därför en asymptot till grafen.', '{直線|ちょくせん} y = 0 は 1/x のグラフの{漸近線|ぜんきんせん}です。'),
  tf('q4', 'inference', 'Grafen till 1/x har en punkt där x = 0.', False,
     'Funktionen är odefinierad för x = 0, eftersom man inte kan dela med noll.', '0 で{割|わ}ることはできないので、x = 0 では{定義|ていぎ}されず、グラフに{点|てん}はありません。'),
  ch('q5', 'inference', 'Varför måste man lyfta pennan när man ritar grafen för priset på ett brev?', ['Priset hoppar plötsligt till nästa nivå', 'Priset närmar sig noll', 'Priset är odefinierat', 'Priset blir större i oändlighet'],
     'Ett exempel är priset för att skicka ett brev: när brevet blir tyngre än en viss vikt hoppar priset till nästa nivå.', '{手紙|てがみ}がある{重|おも}さを{超|こ}えると、{料金|りょうきん}が{急|きゅう}に{次|つぎ}の{段階|だんかい}に{跳|と}ぶからです。')])
conv = ('Ni pratar om saker som närmar sig ett värde eller plötsligt hoppar.',
 ['Kan du komma på något i vardagen som närmar sig ett värde utan att nå det?', 'Vilka priser hoppar i steg, som priset på ett brev?',
  'Hur skulle du förklara oändlighet för ett barn?', 'Varför tror du att man inte kan dela med noll?'])
fo(6, 'gransvarden-och-grafer', 'Gränsvärden och grafer', '{極限|きょくげん}とグラフ',
   'Lär dig förklara när en talföljd närmar sig ett tal och när den inte gör det, och beskriva hur en graf beter sig nära en linje, ett hopp eller ett tal där den saknar värde.',
   '{数列|すうれつ}がある{数|かず}に{近|ちか}づくときとそうでないときを{説明|せつめい}し、グラフが{直線|ちょくせん}や{跳|と}び、{値|あたい}のない{点|てん}の{近|ちか}くでどうなるかを{述|の}べられるようになります。',
   'C1', reading, conv, tags=['matematik', 'analys'])
