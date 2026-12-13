import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from vd import *
fix('s.värme.3', defSv='Det som värmer upp ett hus eller en lägenhet på vintern.',
    defJa='{冬|ふゆ}に{家|いえ}やアパートを{暖|あたた}かくするもの。')
fix('s.svettas.1', examples=[{'sv': 'Han svettas när han äter stark mat.', 'ja': '{彼|かれ}は{辛|から}いものを{食|た}べると{汗|あせ}をかきます。'}])
fix('s.mild.1', examples=[{'sv': 'Den här såsen är mild, inte stark.', 'ja': 'このソースは{辛|から}くなく、マイルドです。'}])
fix('s.kvav.1', defSv='Varm och fuktig, så att luften känns tung.',
    defJa='{暑|あつ}くて{湿|しめ}っていて、{空気|くうき}が{重|おも}く{感|かん}じられる。',
    explanation={
    'sv': 'Kvav luft är varm och fuktig och står helt stilla. Luften känns tung, och man blir trött. Man säger ofta att det är kvavt före ett regn på sommaren, eller i ett rum där fönstren har varit stängda länge.',
    'ja': '「kvav」は、{暑|あつ}くて{湿|しめ}っていて、{空気|くうき}がまったく{動|うご}かない{状態|じょうたい}です。{空気|くうき}が{重|おも}く{感|かん}じられ、{疲|つか}れてしまいます。{夏|なつ}の{雨|あめ}の{前|まえ}や、{窓|まど}を{長|なが}い{間|あいだ}{閉|し}めていた{部屋|へや}について「det är kvavt」とよく{言|い}います。'})
reading = ('Från plusgrader till minusgrader', [
 'Lena bor i Kiruna, men hennes syster Maja bor i Malmö. De ringer varandra varje söndag och pratar om vädret. Sverige är ett långt land, så temperaturen kan vara väldigt olika i norr och i söder.',
 'I juli var det stekhett i Malmö. Termometern visade trettiotvå plusgrader. – Jag svettas hela tiden, sa Maja. Det är så kvavt att jag inte kan sova. Hon väntade på kvällens svalka. I Kiruna var det tjugo grader och skönt.',
 'I januari var det tvärtom. I Malmö var det mild vinter med fyra plusgrader, men det var råkallt och blåsigt. I Kiruna kom en köldknäpp med trettio minusgrader. – Det är hundkallt, sa Lena. Jag fryser så fort jag går ut, och vinden är isande.',
 '– Jag tycker ändå att kyla är bättre än hetta, sa Lena. Man kan alltid ta på sig mer kläder. – Inte jag, svarade Maja. Jag älskar värme, bara det inte är för kvavt. Men en kylig vind tycker jag inte alls om!'],
 [ch('q1', 'detail', 'Hur varmt var det i Malmö i juli?', ['Trettiotvå plusgrader', 'Tjugo grader', 'Fyra plusgrader', 'Trettio minusgrader'],
     'Termometern visade trettiotvå plusgrader.', '{温度計|おんどけい}は32{度|ど}を{示|しめ}していました。'),
  ch('q2', 'inference', 'Varför kunde Maja inte sova?', ['Det var så kvavt', 'Det var för kallt', 'Det blåste för mycket', 'Hon väntade på Lena'],
     'Det är så kvavt att jag inte kan sova.', '{蒸|む}し{暑|あつ}くて、{眠|ねむ}れなかったからです。'),
  ch('q3', 'usage', 'Vad är en köldknäpp?', ['En kort tid när det plötsligt blir mycket kallt', 'En varm vind från söder', 'En sorts termometer', 'En dag med mycket snö'],
     'I Kiruna kom en köldknäpp med trettio minusgrader.', '「köldknäpp」は{急|きゅう}にとても{寒|さむ}くなる{短|みじか}い{期間|きかん}です。キルナではマイナス30{度|ど}になりました。'),
  tf('q4', 'detail', 'I januari var det minusgrader i Malmö.', False,
     'I Malmö var det mild vinter med fyra plusgrader, men det var råkallt och blåsigt.', 'マルメはプラス4{度|ど}の{暖|あたた}かい{冬|ふゆ}でしたが、じめじめと{冷|つめ}たく、{風|かぜ}が{強|つよ}かったです。'),
  tf('q5', 'inference', 'Lena tycker bättre om kallt väder än om varmt väder.', True,
     '– Jag tycker ändå att kyla är bättre än hetta, sa Lena.', 'レーナは{暑|あつ}さより{寒|さむ}さのほうがいいと{言|い}っています。')])
conv = ('Ni pratar om värme och kyla och om vilket väder ni tycker bäst om.',
 ['Tycker du bäst om värme eller kyla?', 'Vad gör du när det är stekhett ute?', 'Vad är det kallaste du har varit med om?', 'Fryser du lätt?'])
vd(118, 'varme-och-kyla', 'Värme och kyla', '{暑|あつ}さと{寒|さむ}さ',
   'Lär dig att prata om temperatur och om hur värme och kyla känns, från kvav sommarhetta till råkalla vinterdagar, och om skillnaden mellan norra och södra Sverige.',
   '{蒸|む}し{暑|あつ}い{夏|なつ}から、じめじめと{冷|つめ}たい{冬|ふゆ}の{日|ひ}まで、{気温|きおん}と{暑|あつ}さ・{寒|さむ}さの{感|かん}じ{方|かた}を{表|あらわ}す{言葉|ことば}と、スウェーデンの{北|きた}と{南|みなみ}の{違|ちが}いを{学|まな}びます。',
   'B1', reading, conv, tags=['natur', 'väder'])
