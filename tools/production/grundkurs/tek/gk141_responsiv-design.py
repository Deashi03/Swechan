import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from gk import *
fix('s.tillägg.3', defSv='En liten del som man lägger till i webbläsaren, så att den kan göra fler saker.',
    defJa='ブラウザにできることを{増|ふ}やすために{追加|ついか}する{小|ちい}さな{部品|ぶひん}。')
fix('s.aktivera.1', defSv='Sätta på något i en app, en dator eller en maskin, så att det börjar fungera.',
    defJa='アプリやパソコン、{機械|きかい}で、ある{機能|きのう}が{働|はたら}くようにする。')
fix('s.surfplatta.1', defSv='En platt dator som man använder genom att röra vid den med fingret.',
    defJa='{指|ゆび}で{触|さわ}って{使|つか}う、{薄|うす}くて{平|たい}らなパソコン。')
fix('s.pekskärm.1', defSv='Den del av en mobil eller en dator som visar bilder och text, och som man trycker på med fingret.',
    defJa='スマホやパソコンの、{画像|がぞう}や{文字|もじ}が{表示|ひょうじ}される{部分|ぶぶん}で、{指|ゆび}で{触|さわ}って{操作|そうさ}するもの。')
fix('s.mobilanpassad.1', examples=[
    {'sv': 'Kommunens nya webbplats är mobilanpassad.', 'ja': '{市|し}の{新|あたら}しいウェブサイトはスマホに{対応|たいおう}しています。'},
    {'sv': 'Sidan är inte mobilanpassad, så texten är för liten i mobilen.', 'ja': 'そのページはスマホに{対応|たいおう}していないので、スマホでは{文字|もじ}が{小|ちい}さすぎます。'}],
    explanation={
    'sv': 'Öppnar du en mobilanpassad webbplats på mobilen blir texten lagom stor och menyn samlas på ett ställe. Man behöver inte göra texten större med fingrarna eller dra sidan åt sidan. Man talar mest om mobilanpassade webbplatser och sidor. En mobilanpassad webbplats är inte en app: man öppnar den i webbläsaren och behöver inte hämta något.',
    'ja': 'スマホ{対応|たいおう}のウェブサイトをスマホで{開|ひら}くと、{文字|もじ}がちょうどよい{大|おお}きさになり、メニューは{一|ひと}つにまとまります。{指|ゆび}で{文字|もじ}を{大|おお}きくしたり、ページを{横|よこ}にずらしたりする{必要|ひつよう}がありません。おもにウェブサイトやページについて{使|つか}います。スマホ{対応|たいおう}のウェブサイトは「app（アプリ）」とは{違|ちが}います。ブラウザで{開|ひら}くので、{何|なに}もダウンロードする{必要|ひつよう}がありません。'})
fix('s.responsiv.1', explanation={
    'sv': 'En responsiv webbplats har samma innehåll på alla enheter, men delarna flyttas och ändrar storlek efter skärmstorleken. På en stor dator kan det finnas tre kolumner, i mobilen bara en. Mobilanpassad betyder att sidan fungerar bra i mobilen; responsiv betyder att den passar alla skärmstorlekar.',
    'ja': 'レスポンシブなウェブサイトは、どの{機器|きき}でも{内容|ないよう}は{同|おな}じですが、{画面|がめん}サイズに{合|あ}わせて{各部分|かくぶぶん}の{位置|いち}や{大|おお}きさが{変|か}わります。{大|おお}きなパソコンでは{三列|さんれつ}でも、スマホでは{一列|いちれつ}になることがあります。「mobilanpassad」はスマホでうまく{表示|ひょうじ}されることを、「responsiv」はどの{画面|がめん}サイズにも{合|あ}うことを{表|あらわ}します。'})

reading = ('En sida för alla enheter', [
 'Förr öppnade de flesta webbplatser i en stor dator. I dag använder många människor i stället en mobil eller en surfplatta. Dessa enheter har en pekskärm, och man styr dem med fingret i stället för med en mus. Skärmstorleken kan vara allt från en liten mobil till en stor dator.',
 'En webbplats som bara är gjord för en stor dator blir svår att använda i mobilen. Texten blir för liten, och knapparna ligger så nära varandra att man trycker på fel knapp. Därför är många webbplatser i dag mobilanpassade: de är lätta att läsa och använda i en mobil.',
 'Ännu bättre är en responsiv webbplats. Den har samma innehåll på alla enheter, men layouten är flexibel. Delarna flyttas och ändrar storlek av sig själva efter skärmstorleken. På en stor dator kan sidan ha tre kolumner, och i mobilen ligger samma kolumner under varandra. Den som bygger sidan behöver alltså inte göra en egen sida för varje enhet, utan sidan anpassar sig själv.',
 'När man testar en sida måste man tänka på att alla besökare inte har samma webbläsare. Många har till exempel ett tillägg som stoppar reklam. Ett sådant tillägg kan ibland ta bort delar av sidan. Därför kan man inaktivera tillägget en stund och se om sidan ser annorlunda ut. Efter testet aktiverar man det igen.'],
 [ch('q1', 'detail', 'Hur styr man en enhet med pekskärm?', ['Med fingret', 'Med en mus', 'Med rösten', 'Med ett tillägg'],
     'Dessa enheter har en pekskärm, och man styr dem med fingret i stället för med en mus.', 'タッチパネルのついた{機器|きき}は、マウスではなく{指|ゆび}で{操作|そうさ}します。'),
  tf('q2', 'detail', 'En responsiv webbplats har olika innehåll i mobilen och i datorn.', False,
     'Den har samma innehåll på alla enheter, men layouten är flexibel.', 'レスポンシブなサイトは、どの{機器|きき}でも{内容|ないよう}は{同|おな}じで、レイアウトだけが{変|か}わります。'),
  ch('q3', 'usage', 'Vilket ord passar? ”Jag vill se om tillägget gör sidan långsam, så jag … det en stund.”', ['inaktiverar', 'aktiverar', 'anpassar', 'centrerar'],
     'Därför kan man inaktivera tillägget en stund och se om sidan ser annorlunda ut.', '{拡張機能|かくちょうきのう}が{原因|げんいん}かどうかを{確|たし}かめるときは、しばらく{無効|むこう}にします。'),
  tf('q4', 'inference', 'Med en responsiv sida behöver man inte bygga en egen sida för mobilen.', True,
     'Den som bygger sidan behöver alltså inte göra en egen sida för varje enhet, utan sidan anpassar sig själv.', 'レスポンシブなページは{自分|じぶん}で{画面|がめん}に{合|あ}わせるので、{機器|きき}ごとに{別|べつ}のページを{作|つく}る{必要|ひつよう}はありません。'),
  ch('q5', 'inference', 'Varför trycker man lätt på fel knapp på en sida som inte är mobilanpassad?', ['Knapparna ligger för nära varandra', 'Webbläsaren är för gammal', 'Tillägget är aktiverat', 'Sidan har för många kolumner i mobilen'],
     'Texten blir för liten, och knapparna ligger så nära varandra att man trycker på fel knapp.', 'スマホに{対応|たいおう}していないページでは、ボタンどうしが{近|ちか}すぎて、{間違|まちが}ったボタンを{押|お}してしまいます。')])
conv = ('Ni pratar om hur ni använder webbplatser i mobilen, i surfplattan och i datorn.',
 ['Vilken enhet använder du mest för att läsa på nätet? Varför?', 'Har du använt en webbplats som inte var mobilanpassad? Hur var det?',
  'Vilka tillägg har du i din webbläsare, och vad gör de?', 'Är det bättre att en butik har en app eller en responsiv webbplats, tycker du?'])
gk(141, 'responsiv-design', 'Responsiv design', 'レスポンシブデザイン',
   'Lär dig förklara hur en webbplats kan fungera bra både i mobilen och i datorn, och hur man testar den med olika inställningar i webbläsaren.',
   'ウェブサイトがスマホでもパソコンでもうまく{使|つか}えるしくみと、ブラウザのいろいろな{設定|せってい}でそれを{確|たし}かめる{方法|ほうほう}を{説明|せつめい}できるようになります。',
   'B1', reading, conv, tags=['webb', 'design', 'teknik'])
