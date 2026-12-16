import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v3 import *

reading = ('Jonas första gång i tvättstugan', [
 'Jonas har nyss flyttat till en lägenhet i ett stort hus. Han har ingen egen tvättmaskin, så han har bokat en tid i tvättstugan i källaren klockan sju på morgonen.',
 'Jonas vaknar klockan halv sju. Han rakar sig snabbt och tar på sig mjukisbyxor. Sedan bär han ner två fulla tvättkorgar.',
 'I tvättstugan står grannen Sara och tar ut sina sista kläder. – Första gången? frågar hon. – Ja, hur gör man? säger Jonas. Sara visar honom. – Sortera först i vittvätt och kulörtvätt. Annars kan en röd tröja missfärga dina vita kläder.',
 'Jonas lägger de vita lakanen i en maskin och väljer ett tvättprogram på sextio grader. De mörka kläderna lägger han i en annan maskin på fyrtio grader. Han häller i tvättmedel och lite sköljmedel, så att handdukarna blir mjuka.',
 'Efter en timme är tvätten klar. Maskinerna har centrifugerat den, så att den bara är lite fuktig. Jonas hänger upp den i torkrummet. På hyllan står stapelbara korgar som alla i huset kan låna. – Vad bra, tänker han. Nästa gång tar jag en sådan i stället.'],
 [ch('q1', 'detail', 'När har Jonas bokat tid i tvättstugan?', ['Klockan sju på morgonen', 'Klockan halv sju på morgonen', 'Klockan sju på kvällen', 'På eftermiddagen'],
     'Han har ingen egen tvättmaskin, så han har bokat en tid i tvättstugan i källaren klockan sju på morgonen.', 'ヨナスは{朝|あさ}7{時|じ}に{地下|ちか}の{洗濯室|せんたくしつ}を{予約|よやく}しています。'),
  ch('q2', 'usage', 'Varför ska man sortera tvätten, enligt Sara?', ['En röd tröja kan missfärga vita kläder.', 'Maskinerna är för små.', 'Vita kläder är dyrare.', 'Det tar kortare tid.'],
     'Annars kan en röd tröja missfärga dina vita kläder.', '{分|わ}けないと、{赤|あか}いセーターが{白|しろ}い{服|ふく}に{色移|いろうつ}りすることがあるからです。'),
  tf('q3', 'detail', 'Jonas tvättar lakanen på fyrtio grader.', False,
     'Jonas lägger de vita lakanen i en maskin och väljer ett tvättprogram på sextio grader.', 'シーツは60{度|ど}のコースで{洗|あら}います。'),
  ch('q4', 'inference', 'Varför är tvätten bara lite fuktig när den är klar?', ['Maskinerna har centrifugerat den.', 'Jonas har torkat den med handdukar.', 'Det är varmt i källaren.', 'Den har hängt i torkrummet.'],
     'Maskinerna har centrifugerat den, så att den bara är lite fuktig.', '{洗濯機|せんたくき}が{脱水|だっすい}したので、{少|すこ}し{湿|しめ}っているだけです。'),
  tf('q5', 'inference', 'Jonas tycker om korgarna på hyllan.', True,
     '– Vad bra, tänker han.', 'ヨナスは「いいな」と{思|おも}っているので、{棚|たな}のかごが{気|き}に{入|い}っています。')])
conv = ('Ni pratar om att tvätta kläder.',
 ['Har du egen tvättmaskin, eller tvättar du i en tvättstuga?', 'Hur sorterar du tvätten?', 'Har du någon gång missfärgat kläder i tvätten? Vad hände?', 'Är det vanligt med gemensamma tvättstugor i Japan?'])
v3(132, 'tvattstuga-och-tvattmaskiner', 'Tvättstuga och tvättmaskiner', '{共同洗濯室|きょうどうせんたくしつ}と{洗濯機|せんたくき}',
   'Lär dig använda en svensk tvättstuga, sortera tvätten och välja rätt tvättprogram, och be en granne om hjälp när du inte vet hur man gör.',
   'スウェーデンの{共同洗濯室|きょうどうせんたくしつ}を{使|つか}い、{洗濯物|せんたくもの}を{分|わ}けて{合|あ}うコースを{選|えら}び、やり{方|かた}が{分|わ}からないときに{近所|きんじょ}の{人|ひと}に{助|たす}けを{頼|たの}めるようになります。',
   'B1', reading, conv, tags=['vardag', 'hemmet', 'tvätt'])
