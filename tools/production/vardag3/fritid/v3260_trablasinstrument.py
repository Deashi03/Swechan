import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v3 import *
fix('s.oboe.1', defSv='Ett smalt träblåsinstrument med ett dubbelt rörblad. Det har en klar och ljus ton.',
    defJa='{二枚|にまい}のリードがついた{細|ほそ}い{木管楽器|もっかんがっき}。{澄|す}んだ{明|あか}るい{音|おと}がする。')
reading = ('Klarinetten i lådan', [
 'Hiroshi spelade klarinett i skolans orkester i Japan. Nu bor han i Uppsala och har hittat sin gamla klarinett i en låda. Han vill börja spela igen, men först måste han köpa nya rörblad.',
 'I musikaffären finns alla slags blåsinstrument. Expediten visar flöjter, oboer och en fagott. – Flöjten räknas till träblåsinstrumenten, fast den oftast är av metall, förklarar hon. Förr var flöjter oftast gjorda av trä.',
 'Hemma sätter Hiroshi ihop klarinetten. Han sätter fast det nya rörbladet på munstycket och blåser försiktigt. Det låter mest som ett pip. Han har glömt flera grepp, och en klaff fastnar.',
 'På lördagen går han på en konsert med en liten orkester. Den som spelar oboe spelar en ton, och alla stämmer efter den. Efter pausen kommer en gäst med en säckpipa, och sist spelar en man en sång från Peru på en liten flöjt av trä.',
 'Hiroshis dotter övar blockflöjt till skolavslutningen. – Pappa, kan vi spela tillsammans? frågar hon. Nu övar de varje söndag.'],
 [ch('q1', 'detail', 'Vad måste Hiroshi köpa innan han kan spela?', ['Nya rörblad', 'En ny klarinett', 'En flöjt', 'En väska'],
     'Han vill börja spela igen, men först måste han köpa nya rörblad.', 'まず{新|あたら}しいリードを{買|か}わなければなりません。'),
  ch('q2', 'usage', 'Varför kallas flöjten ett träblåsinstrument, fast den oftast är av metall?', ['Förr var flöjter oftast gjorda av trä', 'Den har ett rörblad', 'Den är mycket gammal', 'Den spelas i jazz'],
     'Förr var flöjter oftast gjorda av trä.', '{昔|むかし}はフルートがたいてい{木|き}でできていたので、{今|いま}も{木管楽器|もっかんがっき}と{呼|よ}ばれます。'),
  ch('q3', 'detail', 'Hur låter det när Hiroshi blåser första gången?', ['Mest som ett pip', 'Mycket vackert', 'Som en fagott', 'Det hörs inget alls'],
     'Det låter mest som ett pip.', 'ピーという{音|おと}しか{出|で}ません。'),
  tf('q4', 'detail', 'Alla i orkestern stämmer efter oboen.', True,
     'Den som spelar oboe spelar en ton, och alla stämmer efter den.', 'オーボエ{奏者|そうしゃ}の{音|おと}に{合|あ}わせて、みんなが{調律|ちょうりつ}します。'),
  tf('q5', 'inference', 'Hiroshi och dottern övar tillsammans bara en gång i månaden.', False,
     'Nu övar de varje söndag.', '{二人|ふたり}は{毎週日曜日|まいしゅうにちようび}に{練習|れんしゅう}しています。')])
conv = ('Ni pratar om träblåsinstrument och om musik i skolan.',
 ['Spelade du blockflöjt i skolan?', 'Fanns det en orkester på din skola?',
  'Vilket träblåsinstrument tycker du låter vackrast?', 'Skulle du vilja lära dig spela flöjt eller klarinett?'])
v3(260, 'trablasinstrument', 'Träblåsinstrument', '{木管楽器|もっかんがっき}',
   'Lär dig prata om flöjter och andra träblåsinstrument: vad de heter, hur ljudet bildas och vad man behöver för att börja spela igen.',
   'フルートなどの{木管楽器|もっかんがっき}について、{楽器|がっき}の{名前|なまえ}、{音|おと}が{出|で}るしくみ、また{吹|ふ}き{始|はじ}めるときに{必要|ひつよう}なものを{話|はな}せるようになります。',
   'B1', reading, conv, tags=['musik', 'instrument', 'kultur'])
