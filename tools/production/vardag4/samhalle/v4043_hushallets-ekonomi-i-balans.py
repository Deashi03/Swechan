import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v4 import *
reading = ('En budget för hösten', [
 'Johan och Lisa sitter vid köksbordet en söndag kväll. De ska göra en budget för hösten, för de har gått minus tre månader i rad.',
 '– Levnadskostnaderna har ökat så mycket, säger Lisa. Maten är dyrare, och elen också. Johan nickar. – Och i somras hade vi två stora engångsutgifter: tandläkaren och den nya tvättmaskinen.',
 'De skriver upp alla inkomster och utgifter. Den enda goda nyheten är räntesänkningen i våras. Nu är det lite billigare att ha bolånet, och de kan betala av lite mer på billånet.',
 '– Många lever över sina tillgångar, men det gör inte vi, säger Johan. Ändå måste hålla budgeten bättre. Om vi går plus några månader kan vi börja spara igen. Det ger ekonomisk trygghet.',
 'Lisa tänker på sin bror. Han förlorade jobbet förra året och fick söka försörjningsstöd från kommunen under några månader. – Det var svårt för honom, säger hon. Jag vill ha lite pengar på kontot om något händer.'],
 [ch('q1', 'detail', 'Varför gör Johan och Lisa en budget?', ['De har gått minus tre månader i rad.', 'De ska köpa en tvättmaskin.', 'Lisas bror behöver pengar.', 'Banken vill se den.'],
     'De ska göra en budget för hösten, för de har gått minus tre månader i rad.', '3か{月|げつ}{続|つづ}けて{赤字|あかじ}だったので、{二人|ふたり}は{秋|あき}の{予算|よさん}を{立|た}てます。'),
  tf('q2', 'usage', 'Tvättmaskinen är en kostnad som kommer tillbaka varje månad.', False,
     '– Och i somras hade vi två stora engångsutgifter: tandläkaren och den nya tvättmaskinen.', '{洗濯機|せんたくき}は{毎月|まいつき}かかるお{金|かね}ではなく、{一回|いっかい}だけの{出費|しゅっぴ}です。'),
  ch('q3', 'detail', 'Vad blev bättre efter räntesänkningen?', ['Bolånet blev lite billigare.', 'Maten blev billigare.', 'Elen blev billigare.', 'Johan fick högre lön.'],
     'Nu är det lite billigare att ha bolånet, och de kan betala av lite mer på billånet.', '{利下|りさ}げのおかげで{住宅|じゅうたく}ローンの{負担|ふたん}が{少|すこ}し{軽|かる}くなりました。'),
  tf('q4', 'inference', 'Johan tycker att de använder mycket mer pengar än de har råd med.', False,
     '– Många lever över sina tillgångar, men det gör inte vi, säger Johan.', 'ヨハンは「{自分|じぶん}たちは{収入|しゅうにゅう}に{見合|みあ}わない{生活|せいかつ}はしていない」と{言|い}っています。ただ、{予算|よさん}をもっとよく{守|まも}る{必要|ひつよう}があると{考|かんが}えています。'),
  ch('q5', 'inference', 'Varför vill Lisa ha pengar på kontot?', ['Hon vill klara sig om något händer.', 'Hon vill köpa en ny bil.', 'Hon vill låna ut pengar till Johan.', 'Hon vill få försörjningsstöd.'],
     'Jag vill ha lite pengar på kontot om något händer.', '{弟|おとうと}の{経験|けいけん}から、{何|なに}かあったときのために{少|すこ}し{貯金|ちょきん}がほしいと{思|おも}っています。')])
conv = ('Du pratar med en vän om att få pengarna att räcka.',
 ['Gör du en budget? Hur gör du i så fall?', 'Vilka engångsutgifter har du haft det senaste året?',
  'Vad betyder ekonomisk trygghet för dig?', 'Vad gör man i Japan om man inte har pengar till hyra och mat?'])
v4(43, 'hushallets-ekonomi-i-balans', 'Hushållets ekonomi i balans', '{家計|かけい}のバランス',
   'Lär dig prata om hur hushållets pengar räcker från månad till månad och vad man kan göra när de inte gör det.',
   '{家計|かけい}のお{金|かね}が{毎月|まいつき}{足|た}りるかどうか、{足|た}りないときにどうすればいいかについて{話|はな}せるようになります。',
   'B2', reading, conv, tags=['vardag', 'ekonomi', 'budget'])
