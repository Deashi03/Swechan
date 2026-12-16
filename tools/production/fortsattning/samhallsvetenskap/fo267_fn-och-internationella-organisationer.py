import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fo import *
reading = ('FN och världen', [
 'FN bildades 1945, efter andra världskriget, för att länderna skulle kunna lösa sina konflikter utan krig. Sverige har varit medlem sedan 1946, och i dag är 193 länder medlemmar.',
 'I generalförsamlingen möts alla medlemsländer, och varje land har en röst. Där antar länderna varje år många resolutioner om de stora frågorna i världen. De flesta av dem är inte bindande, men de visar vad världens länder tycker.',
 'Säkerhetsrådet har ansvar för fred och säkerhet. Det har 15 medlemmar, och fem av dem är permanenta. Varje stormakt bland dem kan stoppa ett beslut. Säkerhetsrådet kan till exempel bestämma att länderna ska frysa tillgångar som en regering som har startat ett krig har utomlands.',
 'FN:s generalsekreterare leder arbetet på FN:s kontor och talar för FN i världen. En svensk hade uppdraget på 1950-talet.',
 'FN är inte överstatligt på samma sätt som EU, men det gör mycket praktiskt arbete. FN har fredsbevarande uppdrag i områden där det har varit krig, och FN ger bistånd till människor som har drabbats av katastrofer eller fattigdom.'],
 [ch('q1', 'detail', 'När blev Sverige medlem i FN?', ['1946', '1945', '1950', '1995'],
     'Sverige har varit medlem sedan 1946, och i dag är 193 länder medlemmar.', 'スウェーデンは1946{年|ねん}から{国連|こくれん}に{加盟|かめい}しています。'),
  tf('q2', 'detail', 'Generalförsamlingens resolutioner är för det mesta bindande.', False,
     'De flesta av dem är inte bindande, men de visar vad världens länder tycker.', '{総会|そうかい}の{決議|けつぎ}のほとんどは{拘束力|こうそくりょく}を{持|も}ちません。'),
  ch('q3', 'detail', 'Hur många av medlemmarna i säkerhetsrådet är permanenta?', ['Fem', 'Femton', 'Tio', 'Alla'],
     'Det har 15 medlemmar, och fem av dem är permanenta.', '15か{国|こく}のうち5か{国|こく}が{常任理事国|じょうにんりじこく}です。'),
  ch('q4', 'usage', 'Vad betyder det att frysa tillgångar?', ['Att pengarna inte får användas eller flyttas', 'Att pengarna ges som bistånd', 'Att pengarna delas ut till folket', 'Att pengarna flyttas till FN'],
     'Säkerhetsrådet kan till exempel bestämma att länderna ska frysa tillgångar som en regering som har startat ett krig har utomlands.', '{資産|しさん}を{凍結|とうけつ}すると、そのお{金|かね}は{使|つか}ったり{動|うご}かしたりできなくなります。'),
  tf('q5', 'inference', 'FN arbetar både med fred och med hjälp till människor som behöver det.', True,
     'FN har fredsbevarande uppdrag i områden där det har varit krig, och FN ger bistånd till människor som har drabbats av katastrofer eller fattigdom.', '{国連|こくれん}は{平和維持|へいわいじ}の{任務|にんむ}を{行|おこな}い、{困|こま}っている{人|ひと}に{援助|えんじょ}もしています。')])
conv = ('Du och en vän diskuterar en nyhet om att säkerhetsrådet inte kunde komma överens.',
 ['Är det rättvist att fem länder kan stoppa ett beslut i säkerhetsrådet?', 'Borde FN ha mer makt över länderna? Varför eller varför inte?',
  'Vilket arbete i FN tycker du är viktigast?', 'Ska rika länder ge mer bistånd till fattiga länder?'])
fo(267, 'fn-och-internationella-organisationer', 'FN och internationella organisationer', '{国連|こくれん}と{国際機関|こっさいきかん}',
   'Lär dig förklara hur FN är uppbyggt, vad generalförsamlingen och säkerhetsrådet gör och hur FN arbetar för fred och hjälp.',
   '{国連|こくれん}のしくみ、{総会|そうかい}と{安全保障理事会|あんぜんほしょうりじかい}の{役割|やくわり}、そして{平和|へいわ}と{援助|えんじょ}のための{活動|かつどう}を{説明|せつめい}できるようになります。',
   'C1', reading, conv, tags=['politik', 'internationellt', 'FN'],
   factSources=[('FN har 193 medlemsländer; Sverige medlem sedan 1946', 'Förenta nationerna (un.org) / Svenska FN-förbundet', 'årligen'),
                ('Dag Hammarskjöld var FN:s generalsekreterare 1953–1961', 'Förenta nationerna (un.org)', 'aldrig')])
