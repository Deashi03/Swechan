import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v4 import *
reading = ('Elin tar studenten', [
 'Det är en varm fredag i juni, och Elin tar studenten. Hela familjen står utanför skolan och väntar på utspringet. Mamma håller upp en stor studentskylt med ett foto av Elin när hon var två år och hade glass i hela ansiktet.',
 'Klockan ett öppnas dörrarna. Studenterna springer ut och sjunger, med vita studentmössor på huvudet. Solen är så stark att Elins pupiller blir små som prickar när hon letar efter sin familj. Till slut ser hon skylten och springer fram.',
 'Sedan åker klassen studentflak genom stan. Musiken är hög, och bilarna tutar när lastbilen kör förbi.',
 'På eftermiddagen är det studentmottagning hemma i trädgården. Släkt och vänner kommer och går, äter tårta och ger Elin kort och blommor.',
 'Elins storasyster Ida är också på festen. Hon är nyutexaminerad sjuksköterska och började arbeta i förra veckan. – Min examensceremoni på universitetet var fin, säger hon, men den var inte alls lika rolig som det här.'],
 [ch('q1', 'detail', 'Vad finns på studentskylten?', ['Ett foto av Elin som litet barn', 'Namnet på Elins skola', 'Ett foto av hela klassen', 'En bild av en lastbil'],
     'Mamma håller upp en stor studentskylt med ett foto av Elin när hon var två år och hade glass i hela ansiktet.', 'プラカードには、2{歳|さい}のときのエリンの{写真|しゃしん}があります。'),
  tf('q2', 'detail', 'Studenterna har vita mössor på sig.', True,
     'Studenterna springer ut och sjunger, med vita studentmössor på huvudet.', '{卒業生|そつぎょうせい}たちは{白|しろ}い{卒業帽|そつぎょうぼう}をかぶっています。'),
  ch('q3', 'inference', 'Varför blir Elins pupiller små?', ['Solen är mycket stark.', 'Hon är trött.', 'Hon gråter.', 'Det är mörkt ute.'],
     'Solen är så stark att Elins pupiller blir små som prickar när hon letar efter sin familj.', '{明|あか}るい{光|ひかり}の{中|なか}では{瞳孔|どうこう}が{小|ちい}さくなります。'),
  ch('q4', 'usage', 'Varför tutar bilarna?', ['För att hälsa på studenterna', 'För att lastbilen står i vägen', 'För att det har hänt en olycka', 'För att de är arga'],
     'Musiken är hög, och bilarna tutar när lastbilen kör förbi.', '{車|くるま}は{卒業生|そつぎょうせい}にあいさつするためにクラクションを{鳴|な}らしています。'),
  tf('q5', 'detail', 'Ida har arbetat som sjuksköterska i många år.', False,
     'Hon är nyutexaminerad sjuksköterska och började arbeta i förra veckan.', 'イーダは{看護師|かんごし}の{資格|しかく}を{取|と}ったばかりで、{先週|せんしゅう}{働|はたら}き{始|はじ}めました。')])
conv = ('Ni pratar om hur man firar när man går ut skolan.',
 ['Hur firar man när man går ut gymnasiet i Japan?', 'Vad tycker du om att åka studentflak genom stan?',
  'Har du varit på en examensceremoni? Hur var det?', 'Vad skulle du skriva på en studentskylt?'])
v4(161, 'student-och-examen', 'Student och examen', '{高校|こうこう}{卒業|そつぎょう}と{大学|だいがく}の{卒業|そつぎょう}',
   'Lär dig berätta om hur man firar studenten i Sverige och om att ta examen från en utbildning.',
   'スウェーデンでの{高校|こうこう}{卒業|そつぎょう}のお{祝|いわ}いや、{学校|がっこう}を{卒業|そつぎょう}することについて{話|はな}せるようになります。',
   'B2', reading, conv, tags=['vardag', 'fest', 'skola'])
