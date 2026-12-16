import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v2 import *

reading = ('En helg med problem', [
 'Det är lördag kväll, och Ali ska diska. Plötsligt börjar det rinna vatten under diskbänken. Han lägger handdukar på golvet och torkar upp med en svamp, men vattnet slutar inte.',
 'Det här är akut, så han kan inte vänta till måndag. På hyresvärdens hemsida står det att jouren har öppet dygnet runt. Ali ringer, och en kvinna svarar.',
 '– Vi skickar någon inom en timme, säger hon. Stäng av vattnet under diskbänken så länge. Efter fyrtio minuter kommer en fastighetsskötare och lagar röret.',
 'På söndagen går Ali ut med soporna i sin gamla noppiga tröja. Men dörren går igen bakom honom, och nycklarna ligger kvar inne. Han tänker först ringa en låssmed, men det är dyrt på en söndag.',
 'Han ringer jouren igen. – Vicevärden bor i huset bredvid, säger mannen som svarar. Han har en huvudnyckel. Tio minuter senare öppnar vicevärden dörren. – Det här händer oftare än man tror, säger han och ler.',
 'På måndag gör Ali en felanmälan på hemsidan om något annat: en garderobsdörr som inte går att stänga. Det är inte akut, så det får vänta några dagar.',
 ], [
  ch('q1', 'detail', 'Varför ringer Ali jouren på lördagen?', ['Det rinner vatten under diskbänken.', 'Lampan är trasig.', 'Han har tappat bort nycklarna.', 'Grannen stör.'],
     'Plötsligt börjar det rinna vatten under diskbänken.', '{突然|とつぜん}、{流|なが}し{台|だい}の{下|した}から{水|みず}が{流|なが}れ{出|だ}したからです。'),
  tf('q2', 'usage', 'Jouren har bara öppet på dagtid.', False,
     'På hyresvärdens hemsida står det att jouren har öppet dygnet runt.', '{緊急窓口|きんきゅうまどぐち}は24{時間対応|じかんたいおう}です。'),
  ch('q3', 'detail', 'Vem lagar röret?', ['En fastighetsskötare', 'Vicevärden', 'En låssmed', 'Ali själv'],
     'Efter fyrtio minuter kommer en fastighetsskötare och lagar röret.', '40{分後|ぷんご}に{保守係|ほしゅがかり}が{来|き}て、{管|かん}を{直|なお}します。'),
  ch('q4', 'inference', 'Varför ringer Ali inte en låssmed?', ['Det är dyrt på en söndag.', 'Han känner ingen låssmed.', 'Telefonen är inne.', 'Dörren är öppen.'],
     'Han tänker först ringa en låssmed, men det är dyrt på en söndag.', '{日曜日|にちようび}に{鍵屋|かぎや}を{呼|よ}ぶと{高|たか}いからです。'),
  tf('q5', 'inference', 'Garderobsdörren måste lagas samma dag.', False,
     'Det är inte akut, så det får vänta några dagar.', 'クローゼットのドアは{緊急|きんきゅう}ではないので、{数日|すうじつ}{待|ま}っても{大丈夫|だいじょうぶ}です。'),
 ])
conv = ('Något har gått sönder i din lägenhet.',
 ['Vem ringer du om något går sönder hemma?', 'Vad är akut, och vad kan vänta?', 'Har du låst dig ute någon gång? Vad gjorde du?', 'Hur gör man i Japan när något går sönder i en hyreslägenhet?'])
v2(247, 'felanmalan-och-service', 'Felanmälan och service', '{故障|こしょう}の{届|とど}け{出|で}とサービス',
   'Lär dig avgöra vad som är akut, ringa rätt person när något går sönder hemma och göra en felanmälan.',
   '{何|なに}が{緊急|きんきゅう}かを{判断|はんだん}し、{家|いえ}で{何|なに}かが{壊|こわ}れたときに{正|ただ}しい{相手|あいて}に{電話|でんわ}し、{修理|しゅうり}を{依頼|いらい}できるようになります。',
   'B1', reading, conv, tags=['hem', 'boende', 'hyresrätt'])
