import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *

reading = ('Får man säga vad som helst?', [
 'Klass 9B i Uppsala har samhällskunskap. Läraren Sara skriver ordet yttrandefrihet på tavlan. – Yttrandefrihet betyder att alla får uttrycka sig fritt, säger hon. Man får säga sin mening, skriva vad man tycker och kritisera dem som bestämmer, utan att bli straffad.',
 'Sara berättar att yttrandefriheten skyddas av grundlagen. Sverige har fyra grundlagar, och två av dem handlar om medier: tryckfrihetsförordningen, som gäller tidningar och böcker, och yttrandefrihetsgrundlagen, som gäller bland annat radio, tv och film. I grundlagen står det också att alla har åsiktsfrihet och informationsfrihet. Man får tycka vad man vill och söka information där man vill.',
 '– I många länder finns det censur, säger Sara. Där censurerar staten tidningar och böcker, och det kan vara förbjudet att kritisera regeringen. I Sverige är censur i stället förbjuden. Yttrandefriheten är också en av våra mänskliga rättigheter.',
 'Sara berättar också om pressfriheten. Medierna kallas ibland den tredje statsmakten, eftersom de granskar riksdagen, regeringen och domstolarna. Den maktgranskningen är viktig för demokratin. Den som arbetar på en myndighet har dessutom meddelarfrihet: hen får berätta om problem för en journalist utan att bli straffad.',
 'Oskar räcker upp handen. – Betyder det att man får säga vad som helst? Sara skakar på huvudet. – Nej. Riksdagen kan inskränka yttrandefriheten, men bara i vissa fall. Det är till exempel förbjudet att sprida lögner som skadar en annan människa. Men en inskränkning får aldrig handla om att man inte gillar en åsikt.',
 'Sedan diskuterar klassen en kontroversiell konstnär som har gjort bilder som många tycker är stötande. – Jag gillar inte bilderna, säger Maja. Men jag tycker att han ska få visa dem. Det är ju det som är yttrandefrihet.',
 ], [
  ch('q1', 'detail', 'Vad betyder yttrandefrihet enligt Sara?', ['Att alla får uttrycka sig fritt', 'Att alla måste ha samma åsikt', 'Att bara journalister får skriva i tidningar', 'Att skolan bestämmer vad eleverna får säga'],
     '– Yttrandefrihet betyder att alla får uttrycka sig fritt, säger hon.', '{誰|だれ}もが{自由|じゆう}に{自分|じぶん}の{考|かんが}えを{表現|ひょうげん}できることです。'),
  ch('q2', 'detail', 'Vad gäller yttrandefrihetsgrundlagen?', ['Bland annat radio, tv och film', 'Bara böcker och tidningar', 'Skolans regler', 'Val till riksdagen'],
     'Sverige har fyra grundlagar, och två av dem handlar om medier: tryckfrihetsförordningen, som gäller tidningar och böcker, och yttrandefrihetsgrundlagen, som gäller bland annat radio, tv och film.', 'ラジオ、テレビ、{映画|えいが}などに{適用|てきよう}されます。'),
  tf('q3', 'detail', 'I Sverige får staten censurera tidningar.', False,
     'I Sverige är censur i stället förbjuden.', 'スウェーデンでは{検閲|けんえつ}が{禁止|きんし}されています。'),
  ch('q4', 'inference', 'Varför får man inte säga vad som helst?', ['Riksdagen kan inskränka yttrandefriheten i vissa fall', 'Läraren bestämmer det', 'Det finns censur i Sverige', 'Man får bara säga det som regeringen tycker'],
     'Riksdagen kan inskränka yttrandefriheten, men bara i vissa fall.', '{国会|こっかい}は{決|き}まった{場合|ばあい}に{表現|ひょうげん}の{自由|じゆう}を{制限|せいげん}できるからです。'),
  tf('q5', 'inference', 'Maja tycker om konstnärens bilder.', False,
     '– Jag gillar inte bilderna, säger Maja. Men jag tycker att han ska få visa dem.', 'マヤは{絵|え}が{好|す}きではありませんが、{見|み}せる{権利|けんり}はあると{考|かんが}えています。'),
 ])
conv = ('Ni pratar om yttrandefrihet och om var gränserna går.',
 ['Vad betyder yttrandefrihet för dig?', 'Finns det censur i ditt hemland? Hur märks det?', 'Ska man få visa bilder som andra tycker är stötande?', 'När är det rätt att inskränka yttrandefriheten?'])
fd(51, 'yttrandefrihetens-grunder', 'Yttrandefrihetens grunder', '{表現|ひょうげん}の{自由|じゆう}の{基礎|きそ}',
   'Lär dig förklara vad yttrandefrihet och pressfrihet betyder, hur de skyddas i Sverige och när friheten får inskränkas.',
   '{表現|ひょうげん}の{自由|じゆう}と{報道|ほうどう}の{自由|じゆう}とは{何|なに}か、スウェーデンでそれがどう{守|まも}られているか、そしてどんなときに{制限|せいげん}されうるかを{説明|せつめい}できるようになります。',
   'C1', reading, conv, tags=['medier', 'juridik', 'yttrandefrihet'])
