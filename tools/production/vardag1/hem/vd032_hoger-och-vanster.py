import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from vd import *
fix('s.svänga.1', defSv='Börja gå, cykla eller köra åt ett annat håll.',
    defJa='{歩|ある}いたり、{自転車|じてんしゃ}や{車|くるま}で{進|すす}んだりしているときに、{別|べつ}の{方向|ほうこう}へ{向|む}きを{変|か}える。')
fix('s.höger-om.1', examples=[{'sv': 'Skolan ligger höger om banken.', 'ja': '{学校|がっこう}は{銀行|ぎんこう}の{右|みぎ}にあります。'}])
fix('s.förbi.1', examples=[{'sv': 'Gå förbi kyrkan och sväng höger.', 'ja': '{教会|きょうかい}を{通|とお}り{過|す}ぎて{右|みぎ}に{曲|ま}がってください。'}])
fix('s.i-hörnet.1', examples=[{'sv': 'Affären ligger i hörnet.', 'ja': 'お{店|みせ}は{角|かど}にあります。'}])
reading = ('Var ligger hotellet?', [
 'En man med en karta stannar Sara på gatan. – Hej, kan du hjälpa mig? Var ligger hotellet?',
 '– Gå rakt fram till kyrkan. Sväng åt vänster där. Gå förbi skolan. Sedan ser du en park på höger hand.',
 '– Ta den andra gatan efter parken och sväng åt höger. Hotellet är det stora gula huset i hörnet, vänster om banken.',
 '– Och om jag går åt höger vid kyrkan? – Då går du fel. Men om du kommer till ett stort gatuhörn med en affär på vänster hand, har du gått för långt.',
 '– Jag kan också följa med, säger Sara. Jag ska åt samma håll.',
 'De går tillsammans och svänger åt vänster vid kyrkan. Efter tio minuter står de framför hotellet. Banken ligger höger om den.'],
 [ch('q1', 'detail', 'Vart vill mannen gå?', ['Till hotellet', 'Till kyrkan', 'Till banken', 'Till skolan'],
     'Var ligger hotellet?', 'ホテルへの{道|みち}を{聞|き}いています。'),
  ch('q2', 'detail', 'Vad ska mannen göra vid kyrkan?', ['Svänga åt vänster', 'Svänga åt höger', 'Gå tillbaka', 'Stanna och vänta'],
     'Sväng åt vänster där.', '{教会|きょうかい}のところで{左|ひだり}に{曲|ま}がります。'),
  ch('q3', 'usage', 'Mannen ser parken ”på höger hand”. Var är parken?', ['På hans högra sida', 'Bakom honom', 'På hans vänstra sida', 'Långt fram'],
     'Sedan ser du en park på höger hand.', '「på höger hand」は{歩|ある}いている{人|ひと}から{見|み}て{右側|みぎがわ}という{意味|いみ}です。'),
  tf('q4', 'inference', 'Om mannen ser en affär på vänster hand vid ett stort gatuhörn, har han gått för långt.', True,
     'Men om du kommer till ett stort gatuhörn med en affär på vänster hand, har du gått för långt.', '{大|おお}きな{街角|まちかど}で{左手|ひだりて}にお{店|みせ}が{見|み}えたら、{行|い}き{過|す}ぎです。'),
  tf('q5', 'inference', 'Sara ska till en annan plats än mannen.', False,
     'Jag ska åt samma håll.', 'サラも{同|おな}じ{方向|ほうこう}に{行|い}くので、いっしょに{歩|ある}きます。')])
conv = ('Ni övar på att förklara vägen. En av er frågar efter en plats och den andra beskriver vägen med höger, vänster och rakt fram.',
 ['Hur går man från din bostad till närmaste busshållplats?', 'Vad finns i hörnet nära där du bor?',
  'Har du någon gång gått fel i en ny stad? Vad hände?', 'Vilket är svårast: höger om eller på höger hand?'])
vd(32, 'hoger-och-vanster', 'Höger och vänster', '{右|みぎ}と{左|ひだり}',
   'Lär dig fråga efter vägen och förklara åt vilket håll någon ska gå.',
   '{道|みち}を{尋|たず}ねたり、どちらの{方向|ほうこう}に{行|い}けばいいかを{説明|せつめい}したりできるようになります。',
   'A2', reading, conv, tags=['vägen', 'riktning'])
