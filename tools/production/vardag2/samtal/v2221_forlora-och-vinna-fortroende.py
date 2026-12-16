import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v2 import *

fix('s.ohållbar.1', explanation={'sv': 'Ohållbar betyder att något inte kan fortsätta på samma sätt, eftersom det till slut leder till problem, till exempel att man blir sjuk, att pengarna tar slut eller att naturen förstörs. Man säger ofta att en situation eller ett sätt att leva är ohållbart. Motsatsen är hållbar.',
                                 'ja': '「ohållbar」は、{最後|さいご}には{病気|びょうき}になる、お{金|かね}がなくなる、{自然|しぜん}が{壊|こわ}れるなどの{問題|もんだい}につながるため、{同|おな}じように{続|つづ}けられないという{意味|いみ}です。{状況|じょうきょう}や{生活|せいかつ}のしかたが{限界|げんかい}だと{言|い}うときによく{使|つか}います。{反対|はんたい}は「hållbar（{持続可能|じぞくかのう}な）」です。'},
    usageNote={'sv': 'Ohållbar är ett adjektiv om något som inte kan fortsätta. Om det under lång tid är för mycket av något och för lite av något annat, blir det till slut ohållbart.',
               'ja': 'ohållbar は、{続|つづ}けられないことを{表|あらわ}す{形容詞|けいようし}です。{何|なに}かが{多|おお}すぎて{何|なに}かが{少|すく}なすぎる{状態|じょうたい}（obalans）が{長|なが}く{続|つづ}くと、やがて ohållbar になります。'},
    synonyms=[{'senseId': 's.obalans.1', 'relation': 'related'}])

reading = ('En andra chans', [
 'I våras lovade Johan att göra sin del av ett stort projekt. Men han gjorde det inte, och han ljög för gruppen om det. När sanningen kom fram litade ingen på honom längre.',
 'Kollegorna började hacka på honom för minsta lilla sak. Karin var också nedlåtande och förklarade allt långsamt för honom, som för ett barn. Till slut gick Johan till chefen. – Jag säger som det är: situationen är ohållbar.',
 'Chefen samlade gruppen. – Vad är grundproblemet? frågade hon. Alla förstod att det var förtroendet. Johan bad om förlåtelse, och chefen sa att han måste visa i handling att han hade förändrats.',
 'Efter det gjorde Johan alltid det han hade lovat, och han berättade direkt när något gick fel. Efter ett halvår gjorde Karin en kovändning. – Jag hade fel om dig, sa hon.',
 'På ett möte i december fick alla ge ris och ros till varandra. Det blev en nystart för gruppen. Aiko tänkte att det går att återupprätta förtroende, men att det tar tid. Nu kan alla gå vidare.',
 ], [
  ch('q1', 'inference', 'Varför litade ingen på Johan längre?', ['Han hade ljugit om projektet.', 'Han kom alltid för sent.', 'Han var ny på jobbet.', 'Han pratade för mycket.'],
     'Men han gjorde det inte, och han ljög för gruppen om det.', 'ヨハンはプロジェクトの{担当|たんとう}{部分|ぶぶん}をやらず、そのことでグループにうそをつきました。'),
  ch('q2', 'usage', 'Vad betyder det att kollegorna hackade på Johan?', ['De kritiserade honom hela tiden för små saker.', 'De hjälpte honom med projektet.', 'De bjöd honom på lunch.', 'De pratade inte med honom alls.'],
     'Kollegorna började hacka på honom för minsta lilla sak.', '{同僚|どうりょう}たちは、ささいなことでいちいちヨハンに{文句|もんく}をつけ{始|はじ}めました。'),
  ch('q3', 'detail', 'Vad var grundproblemet i gruppen?', ['Förtroendet', 'Lönen', 'Projektets pris', 'Chefens schema'],
     'Alla förstod att det var förtroendet.', '{根本的|こんぽんてき}な{問題|もんだい}は{信頼|しんらい}だと、みんなわかりました。'),
  tf('q4', 'detail', 'Karin ändrade till slut sin åsikt om Johan.', True,
     'Efter ett halvår gjorde Karin en kovändning.', '{半年後|はんとしご}、カリンはヨハンについての{考|かんが}えをすっかり{変|か}えました。'),
  tf('q5', 'inference', 'Det gick snabbt att återupprätta förtroendet.', False,
     'Aiko tänkte att det går att återupprätta förtroende, men att det tar tid.', '{信頼|しんらい}は{回復|かいふく}できますが、{時間|じかん}がかかります。'),
 ])
conv = ('Ni pratar om förtroende och om hur man ger kritik.',
 ['Hur kan man återupprätta förtroende efter ett misstag?', 'Hur ger man kritik utan att vara nedlåtande?',
  'Brukar du säga som det är, eller gör du det mjukare?', 'När har du behövt en nystart?'])
v2(221, 'forlora-och-vinna-fortroende', 'Förlora och vinna förtroende', '{信頼|しんらい}を{失|うしな}い、{取|と}り{戻|もど}す',
   'Lär dig prata om hur förtroende går förlorat och kommer tillbaka och hur man säger svåra saker rakt men vänligt.',
   '{信頼|しんらい}が{失|うしな}われ、また{戻|もど}ってくる{過程|かてい}について{話|はな}し、{言|い}いにくいことをはっきり、でも{優|やさ}しく{言|い}えるようになります。',
   'B2', reading, conv, tags=['konflikt', 'kommunikation'])
