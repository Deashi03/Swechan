import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from vd import *
reading = ('Ett skämt i gruppchatten', [
 'Elsa, Anders och Sofia har en gruppchatt. En fredag kom Anders en timme sent till deras middag. Dagen efter skrev Elsa i chatten: ”Tack för att du kom i tid, Anders!” Det var ironi. Hon ville bara skämta lite.',
 'Men Anders missuppfattade det. Han trodde att Elsa var arg på honom. Han tog illa upp och svarade inte.',
 'Under en hel vecka ignorerade han alla meddelanden från Elsa. När hon ringde svarade han inte heller. – Han ghostar mig, sa Elsa till Sofia. Jag tror att han inte vill vara min vän längre.',
 '– Du ska inte dra förhastade slutsatser, sa Sofia. Han kanske bara har mycket att göra. Försök att inte ta det personligt.',
 'Till slut ringde Sofia till Anders. Han berättade att han var sårad. Han hade kommit sent för att hans mamma var sjuk. När Elsa fick höra det skickade hon ett sms: ”Förlåt! Jag menade inte så. Jag ville aldrig såra dig.” Anders svarade med ett hjärta, och nästa fredag åt de middag igen.'],
 [ch('q1', 'detail', 'Varför skrev Elsa ”Tack för att du kom i tid”?', ['Hon ville skämta', 'Hon var arg på Anders', 'Anders kom tidigt', 'Hon ville att Anders skulle laga mat'],
     'Hon ville bara skämta lite.', 'エルサはただ{少|すこ}し{冗談|じょうだん}を{言|い}いたかっただけです。'),
  tf('q2', 'usage', 'Anders förstod direkt att Elsa skämtade.', False,
     'Men Anders missuppfattade det.', 'アンデシュはエルサの{言葉|ことば}を{誤解|ごかい}しました。'),
  ch('q3', 'detail', 'Vad gjorde Anders under en vecka?', ['Han svarade inte på Elsas meddelanden', 'Han skrev många sms till Elsa', 'Han åkte till sin mamma', 'Han startade en ny gruppchatt'],
     'Under en hel vecka ignorerade han alla meddelanden från Elsa.', 'アンデシュは1{週間|しゅうかん}、エルサからのメッセージをすべて{無視|むし}しました。'),
  tf('q4', 'inference', 'Sofia tror att Anders kanske har en annan orsak att inte svara.', True,
     'Han kanske bara har mycket att göra.', 'ソフィアは、アンデシュはただ{忙|いそが}しいだけかもしれないと{考|かんが}えています。'),
  ch('q5', 'inference', 'Varför kom Anders sent till middagen?', ['Hans mamma var sjuk', 'Han hade mycket att göra på jobbet', 'Han var arg på Elsa', 'Han missade bussen'],
     'Han hade kommit sent för att hans mamma var sjuk.', 'お{母|かあ}さんが{病気|びょうき}だったので、{遅|おく}れたのです。')])
conv = ('Ni pratar om missförstånd mellan vänner.',
 ['Har du missuppfattat ett sms någon gång? Vad hände?', 'Använder man ironi på samma sätt i Japan som i Sverige?',
  'Vad tycker du om att ghosta någon?', 'Hur säger man förlåt till en vän som har blivit sårad?'])
vd(196, 'ett-skamt-som-blev-fel', 'Ett skämt som blev fel', '{冗談|じょうだん}が{誤解|ごかい}されたとき',
   'Lär dig prata om ett missförstånd mellan vänner, förklara vad du menade och säga förlåt.',
   '{友達|ともだち}どうしの{誤解|ごかい}について{話|はな}し、{自分|じぶん}の{本当|ほんとう}の{気持|きも}ちを{説明|せつめい}して{謝|あやま}れるようになります。',
   'B1', reading, conv, tags=['vänskap', 'känslor', 'kommunikation'])
