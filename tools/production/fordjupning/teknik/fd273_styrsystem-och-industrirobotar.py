import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
fix('s.tidsstyrd.1', examples=[
 {'sv': 'Belysningen i trapphuset är tidsstyrd och släcks klockan 23.', 'ja': '{階段|かいだん}の{照明|しょうめい}はタイマー{式|しき}で、23{時|じ}に{消|き}えます。'},
 {'sv': 'Vattnet till växterna i växthuset är tidsstyrt.', 'ja': '{温室|おんしつ}の{植物|しょくぶつ}への{水|みず}やりはタイマーで{制御|せいぎょ}されています。'}])
reading = ('Fabriken som sköter sig själv', [
 'I en modern fabrik görs mycket av arbetet av maskiner som styrs av datorer. Hjärnan i systemet sitter ofta i ett styrskåp, ett grått skåp av metall där styrsystemet, säkringar och kablar finns samlade.',
 'Styrsystemet har ingångar och utgångar. Till ingångarna kopplar man mätgivare, som berättar till exempel hur varmt det är eller om en låda har kommit fram på bandet. Till utgångarna kopplar man motorer, ventiler och lampor. Programmet bestämmer vad som ska hända med utgångarna när något ändras på ingångarna. En del saker är bara tidsstyrda, till exempel belysning som tänds och släcks vid bestämda tider.',
 'Många av maskinerna är industrirobotar. En industrirobot är oftast en stark arm som sitter fast i golvet. Längst ut sitter ett gripdon, robotens hand, som kan ta tag i saker och flytta dem. Stora robotar är så snabba och starka att de står bakom ett skyddsstängsel. Om någon öppnar grinden stannar roboten direkt.',
 'En nyare sort är den kollaborativa roboten. Den är mindre och långsammare, och den känner när den stöter emot något. Därför kan den arbeta tätt bredvid människor, till exempel hålla en kartong medan en människa tejpar den.',
 'När en maskin slutar fungera blir det driftstopp, och då står kanske hela fabriken stilla. Varje timme kostar mycket pengar. Därför är en automationstekniker viktig. Hon installerar och programmerar robotar och styrsystem och letar fel när något går sönder. Det är brist på automationstekniker i många delar av Sverige.'],
 [ch('q1', 'detail', 'Vad kopplar man till styrsystemets utgångar?', ['Motorer, ventiler och lampor', 'Mätgivare', 'Kartonger', 'Skyddsstängsel'],
     'Till utgångarna kopplar man motorer, ventiler och lampor.', '{出力|しゅつりょく}{端子|たんし}には、モーター、{弁|べん}、ランプをつなぎます。'),
  tf('q2', 'detail', 'En stor industrirobot stannar om någon öppnar grinden i skyddsstängslet.', True,
     'Om någon öppnar grinden stannar roboten direkt.', 'だれかが{扉|とびら}を{開|あ}けると、ロボットはすぐに{止|と}まります。'),
  ch('q3', 'usage', 'Vilken del av roboten tar tag i saker?', ['Gripdonet', 'Styrskåpet', 'Ingången', 'Skyddsstängslet'],
     'Längst ut sitter ett gripdon, robotens hand, som kan ta tag i saker och flytta dem.', 'いちばん{先|さき}にはロボットの{手|て}であるグリッパーがあり、{物|もの}をつかんで{動|うご}かすことができます。'),
  ch('q4', 'inference', 'Varför behöver en kollaborativ robot inget skyddsstängsel?', ['Den känner när den stöter emot något', 'Den är starkare än andra robotar', 'Den arbetar bara på natten', 'Den sitter i styrskåpet'],
     'Den är mindre och långsammare, och den känner när den stöter emot något.', '{協働|きょうどう}ロボットは{小|ちい}さくて{動|うご}きが{遅|おそ}く、{何|なに}かにぶつかるとそれを{感|かん}じ{取|と}ります。'),
  tf('q5', 'inference', 'Ett driftstopp kan bli dyrt för en fabrik.', True,
     'Varje timme kostar mycket pengar.', '1{時間|じかん}ごとに{多|おお}くのお{金|かね}がかかります。')])
conv = ('Ni pratar om robotar och automatiska maskiner i arbetslivet.',
 ['Har du sett en industrirobot? Vad gjorde den?', 'Vilka jobb tror du att robotar kommer att ta över?',
  'Skulle du vilja arbeta tätt bredvid en robot? Varför?', 'Vilka saker hemma hos dig är tidsstyrda?'])
fd(273, 'styrsystem-och-industrirobotar', 'Styrsystem och industrirobotar', '{制御|せいぎょ}システムと{産業用|さんぎょうよう}ロボット',
   'Lär dig förklara hur ett styrsystem och robotar arbetar i en fabrik och vad som händer när något går sönder.',
   '{工場|こうじょう}で{制御|せいぎょ}システムやロボットがどう{働|はたら}いているか、そして{何|なに}かが{壊|こわ}れたときに{何|なに}が{起|お}こるかを{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['teknik', 'industri'])
