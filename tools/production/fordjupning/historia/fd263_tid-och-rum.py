import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
fix('s.linjär.1', explanation={'sv': 'Linjär betyder att något går rakt fram, steg för steg. En linjär tidssyn betyder att tiden går som en pil från det som har hänt mot det som ska hända och aldrig kommer tillbaka. Motsatsen är en tidssyn där allt går runt och börjar om, som årstiderna.',
    'ja': '「linjär」は、{一歩|いっぽ}ずつまっすぐ{進|すす}むことを{表|あらわ}します。「{直線的|ちょくせんてき}な{時間観|じかんかん}」とは、{時間|じかん}が{矢|や}のように{過去|かこ}から{未来|みらい}へ{進|すす}み、{二度|にど}と{戻|もど}らないという{考|かんが}え{方|かた}です。{反対|はんたい}は、{季節|きせつ}のようにすべてが{巡|めぐ}ってくり{返|かえ}すという{時間観|じかんかん}です。'})
reading = ('Hur har människor tänkt om tiden?', [
 'Allt som händer, händer någonstans i tid och rum. Rummet har tre dimensioner: längd, bredd och höjd. Tiden är svårare att beskriva. Vi kan inte se den eller ta på den, men vi märker att allt förändras.',
 'Många gamla kulturer hade en cyklisk syn på tiden. De såg hur dag följde på natt och hur våren kom tillbaka efter vintern, och de tänkte att allt går runt och börjar om. I den nordiska myten går världen under i Ragnarök, men sedan växer en ny värld fram.',
 'Judendomen och kristendomen gav i stället en linjär syn på tiden. Världen har en början och ett slut, och tiden går som en pil framåt. Bara Gud ansågs vara evig, utan början och slut. I dag tänker vi oftast på tiden som något rumsligt, som en linje som man kan rita på ett papper.',
 'Newton menade att tiden går lika fort överallt, som en klocka som går i hela universum. Men i början av 1900-talet visade Einstein att tiden kan gå olika fort beroende på hur snabbt man rör sig. Många tycker att det låter overkligt, men det har visats i försök med mycket exakta klockor.',
 'Redan Platon frågade om det vi ser bara är ett sken av verkligheten. Einsteins upptäckt visar att han hade en poäng: tiden verkar vara likadan för alla, men skenet bedrar.',
 ], [
  ch('q1', 'detail', 'Vilka tre dimensioner har rummet enligt texten?', ['Längd, bredd och höjd', 'Tid, rum och ljus', 'Början, mitt och slut', 'Dag, natt och år'],
     'Rummet har tre dimensioner: längd, bredd och höjd.', '{空間|くうかん}には{長|なが}さ・{幅|はば}・{高|たか}さという{三|みっ}つの{次元|じげん}があります。'),
  ch('q2', 'usage', 'Vad betyder en cyklisk syn på tiden?', ['Att allt går runt och börjar om', 'Att tiden går som en pil', 'Att tiden går lika fort överallt', 'Att bara Gud är evig'],
     'De såg hur dag följde på natt och hur våren kom tillbaka efter vintern, och de tänkte att allt går runt och börjar om.', '{昼|ひる}と{夜|よる}、{冬|ふゆ}と{春|はる}がくり{返|かえ}すのを{見|み}て、すべては{巡|めぐ}って{初|はじ}めからくり{返|かえ}されると{考|かんが}えました。'),
  tf('q3', 'detail', 'Enligt kristendomen har världen en början och ett slut.', True,
     'Världen har en början och ett slut, och tiden går som en pil framåt.', '{世界|せかい}には{始|はじ}まりと{終|お}わりがあり、{時間|じかん}は{矢|や}のように{前|まえ}へ{進|すす}みます。'),
  tf('q4', 'detail', 'Einstein visade att tiden går lika fort överallt.', False,
     'Men i början av 1900-talet visade Einstein att tiden kan gå olika fort beroende på hur snabbt man rör sig.', 'アインシュタインは、{動|うご}く{速|はや}さによって{時間|じかん}の{進|すす}み{方|かた}が{変|か}わることを{示|しめ}しました。'),
  ch('q5', 'inference', 'Varför säger texten att skenet bedrar när det gäller tiden?', ['Tiden verkar vara likadan för alla, men den är det inte', 'Klockor går alltid fel', 'Tiden går i en cirkel', 'Platon hade fel'],
     'Einsteins upptäckt visar att han hade en poäng: tiden verkar vara likadan för alla, men skenet bedrar.', '{時間|じかん}は{誰|だれ}にとっても{同|おな}じように{見|み}えますが、{実際|じっさい}はそうではないからです。'),
 ])
conv = ('Ni pratar om hur människor har tänkt om tid.',
 ['Ser du tiden mest som en linje eller som en cirkel? Varför?', 'Vilka tankar om tid finns i japansk tradition och buddhism?', 'Har du varit med om något som kändes overkligt?', 'Vad skulle du göra om du kunde resa i tiden?'])
fd(263, 'tid-och-rum', 'Tid och rum', '{時間|じかん}と{空間|くうかん}',
   'Lär dig berätta hur människor i olika tider har tänkt om tid och rum, från gamla myter till Einstein. Du kan också jämföra på svenska en tid som går runt med en tid som går rakt fram.',
   '{古|ふる}い{神話|しんわ}からアインシュタインまで、さまざまな{時代|じだい}の{人々|ひとびと}が{時間|じかん}と{空間|くうかん}をどう{考|かんが}えてきたかを{説明|せつめい}できるようになります。また、{巡|めぐ}る{時間|じかん}とまっすぐ{進|すす}む{時間|じかん}を、スウェーデン{語|ご}で{比|くら}べられるようになります。',
   'B2', reading, conv, tags=['historia', 'filosofi', 'tid'])
