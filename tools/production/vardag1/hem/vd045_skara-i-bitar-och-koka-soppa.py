import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from vd import *
reading = ('Söndag i köket', [
 'På söndagar lagar Karin mat för hela veckan. I dag ska hon göra en stor gryta, en soppa och lite bröd.',
 'Först gör hon en deg av mjöl, vatten och lite salt. Degen får vila medan hon skär grönsakerna.',
 'Till grytan skär hon potatis i tärningar och paprika i strimlor. Hon tar också tre klyftor vitlök och hackar dem. Löken skär hon grovt, för den ska koka länge.',
 'Till soppan behöver hon buljong. Hon kokar vatten med grönsaker i en timme. Sedan river hon en morot och lägger den i soppan.',
 'När brödet är klart skär Karin det i tjocka skivor. Hon river lite ost över grytan och smakar. – Gott! Nu har jag mat till hela veckan.'],
 [ch('q1', 'detail', 'Hur skär Karin potatisen?', ['I tärningar', 'I strimlor', 'I skivor', 'Grovt'],
     'Till grytan skär hon potatis i tärningar och paprika i strimlor.', 'シチューのために、じゃがいもをさいの{目|め}に、パプリカを{細切|ほそぎ}りにします。'),
  ch('q2', 'usage', 'Karin skär löken grovt. Hur blir bitarna?', ['Stora', 'Mycket små', 'Långa och smala', 'Tunna'],
     'Löken skär hon grovt, för den ska koka länge.', '{玉|たま}ねぎは{長|なが}く{煮|に}るので、{粗|あら}く、つまり{大|おお}きく{切|き}ります。'),
  tf('q3', 'detail', 'Degen får vila medan Karin skär grönsakerna.', True,
     'Degen får vila medan hon skär grönsakerna.', '{野菜|やさい}を{切|き}っている{間|あいだ}、{生地|きじ}を{休|やす}ませます。'),
  ch('q4', 'detail', 'Hur gör Karin buljongen?', ['Hon kokar vatten med grönsaker.', 'Hon köper den i en affär.', 'Hon river ost i vatten.', 'Hon kokar vatten med bröd.'],
     'Hon kokar vatten med grönsaker i en timme.', '{野菜|やさい}といっしょに{水|みず}を1{時間|じかん}{煮|に}ます。'),
  tf('q5', 'inference', 'Karin lagar mat varje dag.', False,
     'På söndagar lagar Karin mat för hela veckan.', 'カリンは{日曜日|にちようび}に1{週間分|しゅうかんぶん}の{料理|りょうり}を{作|つく}ります。')])
conv = ('Ni pratar om att laga mat: hur man skär olika grönsaker och vilka soppor och grytor ni tycker om.',
 ['Hur skär du lök, morötter och potatis?', 'Vilken soppa eller gryta lagar du oftast?',
  'Lagar du mat för flera dagar på en gång?', 'Vad använder man i stället för buljong i japansk mat?'])
vd(45, 'skara-i-bitar-och-koka-soppa', 'Skära i bitar och koka soppa', '{切|き}り{方|かた}とスープ{作|づく}り',
   'Lär dig säga hur du skär maten och berätta hur du lagar soppa, gryta och bröd.',
   '{食材|しょくざい}をどう{切|き}るかを{言|い}い、スープや{煮込|にこ}み{料理|りょうり}、パンの{作|つく}り{方|かた}を{説明|せつめい}できるようになります。',
   'A2', reading, conv, tags=['mat', 'matlagning'])
