import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
reading = ('Hur domstolen väger bevisen', [
 'I ett brottmål har åklagaren bevisbördan. Det betyder att det är åklagaren som måste visa att den tilltalade är skyldig. Den tilltalade behöver inte visa att hon eller han är oskyldig. Kravet är högt: det ska vara ställt utom rimligt tvivel att personen har gjort brottet. Det räcker inte att det verkar sannolikt.',
 'I Sverige gäller fri bevisprövning. Parterna får lägga fram nästan vilka bevis som helst, till exempel vittnen, filmer, sms och fotografier. Det finns inga fasta regler om vad varje bevis är värt, och man behöver till exempel inte två vittnen. Domstolen bestämmer själv.',
 'Den här delen av arbetet kallas bevisvärdering. Domstolen går igenom bevisen ett och ett och sedan tillsammans. Olika bevis har olika bevisvärde. En tydlig film från platsen kan ha högt bevisvärde. Något som ett vittne bara har hört från någon annan har oftast lågt bevisvärde. Domstolen frågar sig också om ett vittne kunde se bra och om berättelsen passar ihop med andra bevis.',
 'Om bevisen räcker blir det en fällande dom. Om de inte räcker blir det en friande dom. I domskälen förklarar domstolen hur den har tänkt, så att parterna kan förstå varför det blev som det blev.',
 'Den som inte vill nöja sig med domen kan skicka in ett överklagande inom tre veckor. Både den tilltalade och åklagaren kan överklaga. I vissa mål prövar hovrätten bara målet om den ger prövningstillstånd, till exempel när någon bara har dömts till böter. Högsta domstolen ger prövningstillstånd i mycket få mål.'],
 [ch('q1', 'detail', 'Vem har bevisbördan i ett brottmål?', ['Åklagaren', 'Den tilltalade', 'Domstolen', 'Vittnena'],
     'I ett brottmål har åklagaren bevisbördan.', '{刑事事件|けいじじけん}では{検察官|けんさつかん}に{立証責任|りっしょうせきにん}があります。'),
  tf('q2', 'detail', 'Det måste finnas två vittnen för att någon ska kunna dömas.', False,
     'Det finns inga fasta regler om vad varje bevis är värt, och man behöver till exempel inte två vittnen.', '{証拠|しょうこ}の{価値|かち}についての{決|き}まった{規則|きそく}はなく、{例|たと}えば{証人|しょうにん}が{二人|ふたり}{必要|ひつよう}ということもありません。'),
  ch('q3', 'usage', 'Ett vittne har bara hört talas om brottet från en granne. Vad har vittnets berättelse troligen?', ['Lågt bevisvärde', 'Högt bevisvärde', 'Bevisbörda', 'Prövningstillstånd'],
     'Något som ett vittne bara har hört från någon annan har oftast lågt bevisvärde.', '{証人|しょうにん}がほかの{人|ひと}から{聞|き}いただけのことは、ふつう{証明力|しょうめいりょく}が{低|ひく}いです。'),
  tf('q4', 'inference', 'Även om det är sannolikt att den tilltalade är skyldig, kan domen bli friande.', True,
     'Det räcker inte att det verkar sannolikt.', 'ありそうだというだけでは{足|た}りません。'),
  ch('q5', 'inference', 'Varför skriver domstolen domskäl?', ['Så att parterna förstår hur den har tänkt', 'Så att domen blir längre', 'För att åklagaren har bevisbördan', 'För att alla mål ska överklagas'],
     'I domskälen förklarar domstolen hur den har tänkt, så att parterna kan förstå varför det blev som det blev.', '{判決理由|はんけつりゆう}で{考|かんが}え{方|かた}を{説明|せつめい}するので、{当事者|とうじしゃ}は{結果|けっか}の{理由|りゆう}を{理解|りかい}できます。')])
conv = ('Ni pratar om bevis och om hur säker en domstol måste vara.',
 ['Vilka bevis tycker du har högst bevisvärde? Varför?', 'Är det rätt att en person ska frias om det inte är ställt utom rimligt tvivel att hon är skyldig?',
  'Vad kan få ett vittne att minnas fel?', 'Skulle du nöja dig med en dom som du tyckte var fel, eller överklaga?'])
fd(155, 'bevisvardering', 'Bevisvärdering', '{証拠評価|しょうこひょうか}',
   'Lär dig förstå hur en svensk domstol bedömer bevis, vem som måste visa vad och vad man kan göra om man inte är nöjd med domen.',
   'スウェーデンの{裁判所|さいばんしょ}が{証拠|しょうこ}をどう{評価|ひょうか}するか、{誰|だれ}が{何|なに}を{証明|しょうめい}しなければならないか、{判決|はんけつ}に{不満|ふまん}があるときに{何|なに}ができるかを{理解|りかい}できるようになります。',
   'C1', reading, conv, tags=['samhälle', 'rättsväsende'])
