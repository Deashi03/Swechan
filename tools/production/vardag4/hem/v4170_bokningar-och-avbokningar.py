import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v4 import *
reading = ('Avboka i tid', [
 'Aiko vill klippa sig. Hos frisören kan man boka online i ett bokningssystem. Men frisören är fullbokad hela veckan. Någon har bokat upp alla tider.',
 'Aiko ställer sig på väntelistan. På onsdag får hon ett sms: ”En tid är ledig på fredag klockan tio.” Hon bokar den och får en bokningsbekräftelse.',
 'På torsdag blir Leo sjuk, och Aiko måste stanna hemma. Hon vill boka om tiden. Om det inte går måste hon avboka.',
 'Hon läser avbokningsreglerna: ”Avbokningen är gratis fram till 24 timmar innan. Vid sen avbokning tar vi ut en avbokningsavgift på 300 kronor. För ett uteblivet besök får man betala hela priset.”',
 'Det är fortfarande mer än 24 timmar kvar, så Aiko avbokar gratis. Någon på väntelistan blir glad.',
 'Erik lämnar in sin vinterjacka till en skräddare, för han vill byta dragkedja i den. Samma vecka har han bjudit vänner på middag. Två lämnar återbud, eftersom de är sjuka. ”Två återbud – då blir det mer mat till oss!” säger Leo.'],
 [ch('q1', 'detail', 'Varför står Aiko på väntelistan?', ['Frisören är fullbokad', 'Hon vill avboka', 'Hon är sjuk', 'Bokningssystemet fungerar inte'],
     'Men frisören är fullbokad hela veckan.', 'その{週|しゅう}は{美容院|びよういん}の{予約|よやく}がいっぱいなので、アイコはキャンセル{待|ま}ちのリストに{入|はい}ります。'),
  ch('q2', 'detail', 'När blir en tid ledig?', ['På fredag klockan tio', 'På onsdag', 'På torsdag', 'På lördag'],
     '”En tid är ledig på fredag klockan tio.”', 'SMSによると、{金曜日|きんようび}の10{時|じ}が{空|あ}きました。'),
  ch('q3', 'usage', 'Vad är en sen avbokning?', ['När man avbokar kort tid innan.', 'När man inte kommer alls.', 'När man bokar om tiden.', 'När man bokar online.'],
     'Vid sen avbokning tar vi ut en avbokningsavgift på 300 kronor.', '「sen avbokning」は{直前|ちょくぜん}のキャンセルのことです。この{美容院|びよういん}では、24{時間前|じかんまえ}を{過|す}ぎると300クローナのキャンセル{料|りょう}がかかります。'),
  tf('q4', 'detail', 'Aiko måste betala för avbokningen.', False,
     'Det är fortfarande mer än 24 timmar kvar, så Aiko avbokar gratis.', 'まだ24{時間|じかん}{以上前|いじょうまえ}なので、アイコは{無料|むりょう}でキャンセルできます。'),
  tf('q5', 'inference', 'Leo är glad att några lämnar återbud.', True,
     '”Två återbud – då blir det mer mat till oss!” säger Leo.', 'レオは、{来|こ}ない{人|ひと}がいると{自分|じぶん}たちの{食|た}べ{物|もの}が{増|ふ}えるので{喜|よろこ}んでいます。')])
conv = ('Ni pratar om bokningar och avbokningar: hur ni bokar tider, vad som händer om man avbokar sent och hur man lämnar återbud.',
 ['Bokar du helst online eller i telefon?', 'Har du någon gång fått betala en avbokningsavgift?', 'Har du stått på en väntelista?', 'Hur lämnar man återbud artigt i Japan?'])
v4(170, 'bokningar-och-avbokningar', 'Bokningar och avbokningar', '{予約|よやく}とキャンセル',
   'Lär dig boka en tid, boka om eller avboka i tid, och förstå vad det kostar att avboka för sent.',
   '{予約|よやく}の{取|と}り{方|かた}、{変更|へんこう}や{早|はや}めのキャンセルの{仕方|しかた}、{遅|おそ}すぎるキャンセルにいくらかかるかを{学|まな}びます。',
   'B1', reading, conv, tags=['tjänster', 'tid'])
