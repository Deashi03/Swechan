import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from vd import *
fix('s.havsfisk.1', examples=[{'sv': 'I affären kan man köpa både havsfisk och fisk från sjöar.', 'ja': 'お{店|みせ}では{海水魚|かいすいぎょ}も{湖|みずうみ}の{魚|さかな}も{買|か}えます。'}])
fix('s.kolja.1', defSv='En grå havsfisk med en svart fläck på sidan. Den är vanlig att äta i Sverige.',
    defJa='{体|からだ}の{横|よこ}に{黒|くろ}い{斑点|はんてん}がある{灰色|はいいろ}の{海水魚|かいすいぎょ}。スウェーデンではよく{食|た}べられる。')
fix('s.stim.1', examples=[{'sv': 'Ett stim med små fiskar simmade förbi båten.', 'ja': '{小|ちい}さな{魚|さかな}の{群|む}れが{船|ふね}のそばを{泳|およ}いでいきました。'}])
fix('s.marulk.1', defSv='En stor och ful havsfisk med en mycket stor mun. Den lever på botten och har något på huvudet som ser ut som mat för små fiskar.',
    defJa='{口|くち}がとても{大|おお}きい、{大|おお}きくて{見|み}た{目|め}の{悪|わる}い{海水魚|かいすいぎょ}。{海|うみ}の{底|そこ}にすみ、{頭|あたま}に{小|ちい}さな{魚|さかな}のえさのように{見|み}えるものがついている。',
    examples=[{'sv': 'Marulken får små fiskar att komma nära och äter sedan upp dem.', 'ja': 'アンコウは{小|ちい}さな{魚|さかな}を{近|ちか}くにおびき{寄|よ}せて、それから{食|た}べてしまいます。'}])
reading = ('En morgon på fiskebåten', [
 'Olle är fiskare på västkusten. Varje morgon åker han ut med sin fiskebåt innan det blir ljust. I dag får hans barnbarn Elin följa med.',
 'Ute på havet ser Elin ett stort stim med små fiskar som simmar under båten. – Vad många de är! säger hon. Sedan drar Olle upp näten. I dem finns det kolja och flera plattfiskar.',
 'Olle visar skillnaden. – Det här är en flundra. Den är brun och vanlig längs hela kusten. Och den här är en rödspätta. Ser du de röda prickarna? Båda har ögonen på samma sida av huvudet, eftersom de ligger på botten.',
 'Sedan får Elin syn på en konstig fisk med en jättestor mun. – Usch, vad ful den är! – Det är en marulk, skrattar Olle. Den ser hemsk ut, men den är god att äta.',
 'Hemma i köket visar Olle hur man tar bort fjällen på en fisk. Han drar kniven längs fisken, och de små blanka fjällen flyger överallt. – Nu vet du hur det är att jobba med havsfisk, säger han.'],
 [ch('q1', 'detail', 'Vad ser Elin under båten?', ['Ett stort stim med små fiskar', 'En marulk', 'En annan fiskebåt', 'En rödspätta'],
     'Ute på havet ser Elin ett stort stim med små fiskar som simmar under båten.', '{海|うみ}に{出|で}ると、エリンは{船|ふね}の{下|した}を{泳|およ}ぐ{小|ちい}さな{魚|さかな}の{大|おお}きな{群|む}れを{見|み}ます。'),
  ch('q2', 'usage', 'Hur känner man igen en rödspätta?', ['Den har röda prickar', 'Den har en svart fläck', 'Den har en jättestor mun', 'Den simmar i stim'],
     'Ser du de röda prickarna?', 'プレイス（rödspätta）には{赤|あか}い{斑点|はんてん}があります。'),
  tf('q3', 'detail', 'Plattfiskar har ögonen på var sin sida av huvudet.', False,
     'Båda har ögonen på samma sida av huvudet, eftersom de ligger på botten.', 'カレイの{仲間|なかま}は{海|うみ}の{底|そこ}に{横|よこ}たわるので、{両目|りょうめ}が{頭|あたま}の{同|おな}じ{側|がわ}にあります。'),
  tf('q4', 'inference', 'Olle tycker att marulken är en bra fisk, fast den är ful.', True,
     'Den ser hemsk ut, men den är god att äta.', '{見|み}た{目|め}はひどいけれど、{食|た}べるとおいしいとオッレは{言|い}っています。'),
  ch('q5', 'detail', 'Vad gör Olle med kniven i köket?', ['Han tar bort fjällen', 'Han skär upp en marulk', 'Han lagar näten', 'Han gör rent båten'],
     'Hemma i köket visar Olle hur man tar bort fjällen på en fisk.', '{家|いえ}の{台所|だいどころ}で、オッレは{魚|さかな}のウロコの{取|と}り{方|かた}を{見|み}せます。')])
conv = ('Ni pratar om fisk, hav och fiske.',
 ['Vilka havsfiskar äter man ofta i Japan? Och i Sverige?', 'Har du någon gång varit ute med en fiskebåt eller fiskat själv?',
  'Vilken fisk tycker du ser konstigast ut?', 'Skulle du vilja jobba som fiskare? Varför eller varför inte?'])
vd(35, 'havsfiskar', 'Havsfiskar', '{海水魚|かいすいぎょ}',
   'Lär dig namnen på några vanliga fiskar i havet runt Sverige och att berätta hur de ser ut och hur fiskare arbetar.',
   'スウェーデンの{周|まわ}りの{海|うみ}でよく{見|み}られる{魚|さかな}の{名前|なまえ}を{覚|おぼ}え、その{見|み}た{目|め}や{漁師|りょうし}の{仕事|しごと}について{話|はな}せるようになります。',
   'B1', reading, conv, tags=['natur', 'djur', 'fiskar'])
