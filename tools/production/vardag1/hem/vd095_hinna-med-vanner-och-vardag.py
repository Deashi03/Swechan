import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from vd import *
reading = ('Lunch i parken', [
 'Maria har en stressig vecka på jobbet. På måndag smsar hennes vän Elin: ”Ska vi luncha på torsdag?” Maria svarar: ”Gärna! Vi hörs på onsdag.”',
 'Men det blir mycket att göra. Allt annat får Maria lägga åt sidan, och hon arbetar sent varje kväll. Hon struntar i att träna och väljer bort en fest med kollegorna.',
 'På onsdag glömmer hon att ringa Elin. På torsdag missar hon bussen och kommer sent till jobbet.',
 'Klockan tolv är det någon som dyker upp på hennes jobb: Elin, med två smörgåsar och kaffe. – Du svarade inte, så jag kom hit i stället, säger hon. De lunchar tillsammans i parken.',
 'På fredag är arbetet klart. Maria tar igen allt hon har missat: hon tränar, ringer sin mamma och köper blommor till sig själv. – Lite vardagslyx, säger hon och ler.'],
 [ch('q1', 'detail', 'Vem frågar om de ska luncha?', ['Elin', 'Maria', 'Marias kollega', 'Marias mamma'],
     'På måndag smsar hennes vän Elin: ”Ska vi luncha på torsdag?”', '{月曜日|げつようび}にエリンが「{木曜日|もくようび}にランチしない？」とメッセージを{送|おく}ります。'),
  tf('q2', 'detail', 'Maria går på festen med kollegorna.', False,
     'Hon struntar i att träna och väljer bort en fest med kollegorna.', 'マリアは{同僚|どうりょう}とのパーティーには{行|い}かないことにします。'),
  ch('q3', 'usage', 'Elin dyker upp på Marias jobb. Vad betyder det här?', ['Hon kommer dit utan att ha sagt det.', 'Hon ringer till jobbet.', 'Hon skickar ett sms.', 'Hon går hem från jobbet.'],
     '– Du svarade inte, så jag kom hit i stället, säger hon.', '「dyka upp」は、{知|し}らせずに{急|きゅう}に{来|く}ることです。エリンは{連絡|れんらく}なしで{職場|しょくば}に{来|き}ました。'),
  tf('q4', 'inference', 'Elin vill hjälpa Maria under den stressiga veckan.', True,
     'Klockan tolv är det någon som dyker upp på hennes jobb: Elin, med två smörgåsar och kaffe.', 'エリンはサンドイッチとコーヒーを{持|も}って{来|き}てくれました。{忙|いそが}しいマリアを{気|き}にかけています。'),
  ch('q5', 'detail', 'Vad köper Maria till sig själv på fredag?', ['Blommor', 'En kaka', 'En ny jacka', 'Kaffe'],
     'Maria tar igen allt hon har missat: hon tränar, ringer sin mamma och köper blommor till sig själv.', 'マリアは{運動|うんどう}をして、{母|はは}に{電話|でんわ}をかけ、{自分|じぶん}のために{花|はな}を{買|か}います。')])
conv = ('Ni pratar om veckor med mycket att göra och om vad ni väljer bort och tar igen.',
 ['Vad lägger du åt sidan när du har mycket att göra?', 'Hur ofta lunchar du med vänner eller kollegor?',
  'Vad är vardagslyx för dig?', 'Smsar eller ringer du helst när du ska bestämma en tid med någon?'])
vd(95, 'hinna-med-vanner-och-vardag', 'Hinna med vänner och vardag', '{友達|ともだち}と{日常|にちじょう}の{時間|じかん}をやりくりする',
   'Lär dig bestämma en tid med en vän, berätta vad du väljer bort när du inte hinner och vad du gör sedan.',
   '{友達|ともだち}と{会|あ}う{時間|じかん}を{決|き}め、{時間|じかん}がないときに{何|なに}をやめるか、そのあと{何|なに}をするかを{話|はな}せるようになります。',
   'B1', reading, conv, tags=['vardag', 'planering', 'vänner'])
