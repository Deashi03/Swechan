import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from vd import *
fix('s.duka.1', defSv='Ställa fram tallrik, glas, kniv och gaffel för varje person på bordet innan man äter.',
    defJa='{食事|しょくじ}の{前|まえ}に、{一人|ひとり}ずつの{皿|さら}、グラス、ナイフ、フォークをテーブルに{並|なら}べる。')
fix('s.duka-av.1', defSv='Ta bort tallrikar, glas och annat från bordet efter maten.',
    defJa='{食事|しょくじ}のあと、{皿|さら}やグラスなどをテーブルから{下|さ}げる。')
fix('s.kuvert.1', defSv='Tallrik, glas, kniv och gaffel för en person vid bordet.',
    defJa='テーブルの{一人分|ひとりぶん}の{皿|さら}、グラス、ナイフ、フォーク。')
fix('s.servettring.1', defSv='En liten ring runt den duk av tyg eller papper som man torkar munnen med när man äter.',
    defJa='{食事|しょくじ}のときに{口|くち}をふく{布|ぬの}や{紙|かみ}（ナプキン）をまとめる{小|ちい}さな{輪|わ}。')
reading = ('Att duka till fest', [
 'Aiko och Erik har flyttat till ett radhus och ska ha fest. Tolv gäster kommer, och Aiko ska duka. Hon har aldrig dukat till en svensk fest förut.',
 'Erik visar hur man gör. Först lägger de en vit bordsduk på bordet. Sedan dukar de tolv kuvert. – Gaffeln ligger till vänster om tallriken, och kniven till höger, säger Erik.',
 'Vid varje tallrik lägger Aiko en servettring av silver. På bordet ställer hon blommor och levande ljus.',
 'Aiko gör också en bordsplacering. Hon skriver gästernas namn på små kort. – Då vet alla var de ska sitta, säger hon.',
 'Efter maten hjälper alla till att duka av. Erik ska koka kaffe, men ingenting händer. Stickkontakten sitter inte i väggen! Sedan bär han in kaffet på en bricka och ställer kopparna på underlägg, så att bordsduken inte blir smutsig.',
 '– Vilken vacker dukning! säger Eriks mamma. Aiko blir glad.'],
 [ch('q1', 'detail', 'Hur många kuvert dukar de?', ['Tolv', 'Sex', 'Tio', 'Två'],
     'Sedan dukar de tolv kuvert.', '12{人分|にんぶん}の{食器|しょっき}を{並|なら}べます。'),
  ch('q2', 'detail', 'Var ligger gaffeln?', ['Till vänster om tallriken', 'Till höger om tallriken', 'På tallriken', 'I servettringen'],
     'Gaffeln ligger till vänster om tallriken, och kniven till höger, säger Erik.', 'フォークは{皿|さら}の{左|ひだり}、ナイフは{右|みぎ}です。'),
  ch('q3', 'usage', 'Varför skriver Aiko namn på små kort?', ['Hon gör en bordsplacering.', 'Gästerna ska få en present.', 'Hon vill lära sig namnen.', 'Erik har bett henne.'],
     'Då vet alla var de ska sitta, säger hon.', '{席順|せきじゅん}を{決|き}めて、みんなが{座|すわ}る{場所|ばしょ}がわかるようにします。'),
  tf('q4', 'inference', 'Kaffet blir inte klart först, för att Erik har glömt att sätta i stickkontakten.', True,
     'Stickkontakten sitter inte i väggen!', 'プラグが{壁|かべ}に{差|さ}さっていなかったので、{最初|さいしょ}はコーヒーができませんでした。'),
  tf('q5', 'inference', 'Eriks mamma tycker om hur Aiko har dukat.', True,
     'Vilken vacker dukning!', '「なんてすてきなテーブルセッティング！」とほめています。')])
conv = ('Ni pratar om att duka och ha gäster: hur man dukar i Sverige och i Japan, bordsplacering och vad som gör ett festbord fint.',
 ['Hur dukar man bordet hemma hos dig?', 'Hur dukar man till en fest i Japan?',
  'Tycker du om att ha bordsplacering på fester?', 'Vem dukar av hemma hos dig?'])
vd(47, 'duka-till-fest', 'Duka till fest', 'パーティーの{食卓|しょくたく}を{整|ととの}える',
   'Lär dig berätta hur du dukar bordet när du har gäster och hur du dukar av efter maten.',
   'お{客|きゃく}さんが{来|く}るときにテーブルをどう{整|ととの}えるか、{食後|しょくご}にどう{片付|かたづ}けるかを{話|はな}せるようになります。',
   'B1', reading, conv, tags=['hemmet', 'mat'])
