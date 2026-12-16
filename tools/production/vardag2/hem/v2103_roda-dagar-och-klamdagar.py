import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v2 import *

reading = ('En lång helg i maj', [
 'Det är tisdag morgon. Aiko och Erik sitter vid frukostbordet och äter frukost, medan barnen sover lite till.',
 '– Vet du att det är en röd dag på torsdag? säger Erik. Den helgdagen kommer alltid på en torsdag, oftast i maj.',
 '– Ja, och då är fredagen en klämdag, säger Aiko. Den är egentligen en vanlig arbetsdag, men jag har redan tagit ledigt. Vi kan åka till stugan och vara där i fyra dagar.',
 'Erik tittar i kalendern. – Jag pratade med min chef i måndags, säger han. Hon sa att jag också kan vara ledig. Men på måndag måste jag vara på jobbet igen klockan åtta.',
 'Stugan hyr de veckovis på sommaren, men nu i maj kan de låna den av Eriks syster. Där finns ingen affär nära, så de handlar mat redan på onsdagen.',
 '– Det är skönt med en lång helg, säger Aiko. I Japan har vi också många helgdagar, men under storhelgerna här i Sverige är det lugnare. Då är nästan allt stängt, och alla är hemma med sin familj.',
 ], [
  ch('q1', 'detail', 'Vad gör Aiko och Erik på tisdag morgon?', ['De äter frukost.', 'De åker till stugan.', 'De handlar mat.', 'De sover.'],
     'Aiko och Erik sitter vid frukostbordet och äter frukost, medan barnen sover lite till.', 'アイコとエリックは{朝食|ちょうしょく}のテーブルで{朝|あさ}ごはんを{食|た}べています。'),
  tf('q2', 'detail', 'Torsdagen är en vanlig arbetsdag.', False,
     '– Vet du att det är en röd dag på torsdag? säger Erik.', '{木曜日|もくようび}は{祝日|しゅくじつ}で、{働|はたら}く{日|ひ}ではありません。'),
  ch('q3', 'usage', 'Varför är fredagen en klämdag?', ['Den ligger mellan en röd dag och helgen.', 'Det är en röd dag.', 'Det är en storhelg.', 'Alla måste arbeta då.'],
     '– Ja, och då är fredagen en klämdag, säger Aiko.', '{金曜日|きんようび}は、{祝日|しゅくじつ}の{木曜日|もくようび}と{週末|しゅうまつ}にはさまれた{平日|へいじつ}なので「klämdag」です。'),
  ch('q4', 'detail', 'När pratade Erik med sin chef?', ['I måndags', 'På måndag', 'På torsdag', 'I dag'],
     '– Jag pratade med min chef i måndags, säger han.', 'エリックはこの{前|まえ}の{月曜日|げつようび}に{上司|じょうし}と{話|はな}しました。'),
  tf('q5', 'inference', 'Familjen kan köpa mat nära stugan.', False,
     'Där finns ingen affär nära, så de handlar mat redan på onsdagen.', '{小屋|こや}の{近|ちか}くには{店|みせ}がないので、{水曜日|すいようび}に{買|か}い{物|もの}をします。'),
 ])
conv = ('Ni pratar om helgdagar och lediga dagar i Sverige och Japan.',
 ['Vilken helgdag tycker du bäst om? Varför?', 'Brukar du ta ledigt på en klämdag?', 'Vad gör man under storhelgerna i Japan?', 'Vilken dag i veckan tycker du bäst om?'])
v2(103, 'roda-dagar-och-klamdagar', 'Röda dagar och klämdagar', '{祝日|しゅくじつ}と{飛|と}び{石|いし}の{平日|へいじつ}',
   'Lär dig prata om helgdagar och lediga dagar i Sverige, och säga när något hände eller ska hända under veckan.',
   'スウェーデンの{祝日|しゅくじつ}や{休|やす}みの{日|ひ}について{話|はな}し、{一週間|いっしゅうかん}のうちいつ{何|なに}があったか、{何|なに}があるかを{言|い}えるようになります。',
   'B1', reading, conv, tags=['tid', 'helgdagar', 'vardag'])
