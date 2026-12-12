import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from gk import *
reading = ('Vad saker är gjorda av', [
 'Allt omkring oss består av olika ämnen. Vatten, salt, socker och järn är ämnen. Varje ämne har sina egna egenskaper. Salt är vitt och smakar salt, och järn är hårt och tungt.',
 'Det som man gör saker av kallar man material. Trä, glas, papper och plast är material. Man väljer material efter vad saken ska användas till. Ett fönster gör man av glas, eftersom man kan se genom det. En stol gör man ofta av trä, eftersom trä är starkt men inte för tungt.',
 'Ett ämne kan vara fast, flytande eller en gas. Ett fast ämne har en egen form, som is och sten. Ett flytande ämne rinner och tar formen av glaset eller flaskan som det är i. Ett sådant ämne kallas också en vätska. En gas har ingen egen form alls. Den fyller hela rummet, som luften gör.',
 'Det är temperaturen som bestämmer formen. Vatten är ett bra exempel. Under noll grader är vatten fast, och då kallar vi det is. När det blir varmare än noll grader, blir isen flytande igen. Vid hundra grader kokar vattnet och blir en gas.',
 'Men vattnet blir inte ett nytt ämne. Is, vatten och gasen från kokande vatten är samma ämne i tre olika former. Det är bara formen som ändras, inte ämnet. Därför kan gasen bli vatten igen när temperaturen går ner.'],
 [ch('q1', 'detail', 'Vad händer med vatten vid hundra grader?', ['Det kokar och blir en gas', 'Det blir is', 'Det blir ett nytt ämne', 'Det blir fast'],
     'Vid hundra grader kokar vattnet och blir en gas.', '{水|みず}は100{度|ど}で{沸騰|ふっとう}して{気体|きたい}になります。'),
  tf('q2', 'detail', 'En gas har en egen form.', False,
     'En gas har ingen egen form alls.', '{気体|きたい}には{自分|じぶん}の{形|かたち}がまったくありません。'),
  ch('q3', 'usage', 'Vilket ord passar? ”Glas är ett bra … för fönster.”', ['material', 'temperatur', 'gas', 'grad'],
     'Trä, glas, papper och plast är material.', '{木|き}、ガラス、{紙|かみ}、プラスチックは{材料|ざいりょう}です。'),
  tf('q4', 'inference', 'Is och vatten är samma ämne.', True,
     'Is, vatten och gasen från kokande vatten är samma ämne i tre olika former.', '{氷|こおり}も{水|みず}も、{沸騰|ふっとう}した{水|みず}から{出|で}る{気体|きたい}も、{形|かたち}がちがうだけで{同|おな}じ{物質|ぶっしつ}です。'),
  ch('q5', 'usage', 'Vad kallas ett ämne som rinner och tar formen av en flaska?', ['En vätska', 'En gas', 'Ett material', 'En grad'],
     'Ett sådant ämne kallas också en vätska.', 'そのような{物質|ぶっしつ}は「vätska（{液体|えきたい}）」とも{呼|よ}ばれます。')])
conv = ('Ni pratar om material och ämnen i vardagen: vad saker hemma är gjorda av, vad som händer när man värmer eller kyler saker (till exempel i matlagning), och vilka material man tycker om.',
 ['Vad är saker i ditt kök gjorda av?', 'Vad händer med smör, is och vatten när de blir varma?',
  'Varför gör man vissa saker av trä och andra av metall eller plast?', 'Vilka saker hemma är fasta, flytande eller gaser?'])
gk(4, 'material-och-amnen', 'Material och ämnen', '{材料|ざいりょう}と{物質|ぶっしつ}',
   'Lär dig beskriva vad saker är gjorda av, varför man väljer ett visst material och hur ett ämne kan byta form när temperaturen ändras.',
   'ものが{何|なに}でできているか、なぜある{材料|ざいりょう}を{選|えら}ぶのか、そして{温度|おんど}が{変|か}わると{物質|ぶっしつ}の{形|かたち}がどう{変|か}わるかを{説明|せつめい}できるようになります。',
   'B1', reading, conv, tags=['kemi', 'fysik', 'naturvetenskap'])
