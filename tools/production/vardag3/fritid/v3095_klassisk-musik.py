import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v3 import *
fix('s.symfoni.1', explanation={'sv': 'En symfoni tar ofta 30–60 minuter att spela. Mellan delarna gör musikerna en kort paus, och publiken klappar oftast händerna först när hela symfonin är slut.',
 'ja': '{交響曲|こうきょうきょく}の{演奏|えんそう}には、ふつう30〜60{分|ぷん}かかります。{部分|ぶぶん}と{部分|ぶぶん}の{間|あいだ}には{短|みじか}い{休|やす}みがありますが、{観客|かんきゃく}はたいてい、{交響曲|こうきょうきょく}が{全部|ぜんぶ}{終|お}わってから{拍手|はくしゅ}します。'})
fix('s.framföra.2', explanation={'sv': 'Att framföra musik eller teater betyder att man spelar, sjunger eller spelar en roll inför publik. Ordet är lite formellt och vanligt i program och recensioner: Kören framför verk av Bach. I vardagen säger man oftare spela eller sjunga.',
 'ja': '{音楽|おんがく}や{劇|げき}を「framföra」するとは、{観客|かんきゃく}の{前|まえ}で{演奏|えんそう}したり、{歌|うた}ったり、{役|やく}を{演|えん}じたりすることです。{少|すこ}しかたい{言葉|ことば}で、プログラムや{批評|ひひょう}でよく{使|つか}います：「Kören framför verk av Bach（{合唱団|がっしょうだん}がバッハの{作品|さくひん}を{演奏|えんそう}する）」。ふだんは「spela」や「sjunga」とよく{言|い}います。'})

reading = ('En kväll i konserthuset', [
 'Yuki har bott i Göteborg i två år. I höstas började hon sjunga i en kör, och nu vill hon lyssna mer på klassisk musik. En fredag går hon och hennes kollega Karin till Göteborgs konserthus.',
 'I programmet står det att musikerna ska framföra en symfoni av en kompositör från Finland. Kvällens solist är en ung sopran från Japan. Musikerna kommer in på scenen. Alla har svarta kläder.',
 'Först sjunger sopranen några sånger av en svensk kompositör. Sedan börjar symfonin. Den har fyra delar, och slutet är så stort och starkt att Yuki får gåshud. – Det här är ett verk som aldrig blir gammalt, viskar Karin. Det är tidlöst.',
 'I pausen berättar Yuki att den nionde symfonin av en känd kompositör från Tyskland spelas överallt i Japan i december. Där kallas den bara ”den nionde”, och tusentals vanliga människor sjunger med i kören. Karin blir förvånad. – I Sverige är det mer kyrkomusik i december, säger hon.',
 'På väg hem efter konserten bestämmer de sig för att gå på opera i vår. Karin vill också lyssna på kammarmusik i en liten kyrka. – Klassisk musik är inte bara för gamla människor, säger Yuki och skrattar.',
 ], [
 ch('q1', 'detail', 'Vem är kvällens solist?', ['En ung sopran från Japan', 'En kompositör från Finland', 'Karins kollega', 'En musiker från Sverige'],
    'Kvällens solist är en ung sopran från Japan.', '{今夜|こんや}のソリストは、{日本|にほん}{出身|しゅっしん}の{若|わか}いソプラノ{歌手|かしゅ}です。'),
 ch('q2', 'detail', 'Hur många delar har symfonin?', ['Fyra', 'Två', 'Tre', 'Fem'],
    'Den har fyra delar, och slutet är så stort och starkt att Yuki får gåshud.', 'その{交響曲|こうきょうきょく}には{四|よっ}つの{部分|ぶぶん}があります。'),
 ch('q3', 'usage', 'Vad menar Karin när hon säger att verket är tidlöst?', ['Att det aldrig blir gammalt', 'Att det är mycket långt', 'Att det är nytt', 'Att det är tråkigt'],
    '– Det här är ett verk som aldrig blir gammalt, viskar Karin. Det är tidlöst.', '「tidlös」は、{時代|じだい}が{変|か}わっても{古|ふる}くならないという{意味|いみ}です。'),
 tf('q4', 'detail', 'I Japan sjunger många vanliga människor med i en känd symfoni i december.', True,
    'Där kallas den bara ”den nionde”, och tusentals vanliga människor sjunger med i kören.', '{日本|にほん}では、{何千人|なんぜんにん}もの{一般|いっぱん}の{人|ひと}が{合唱|がっしょう}に{加|くわ}わります。'),
 tf('q5', 'inference', 'Yuki tycker att klassisk musik bara är för gamla människor.', False,
    '– Klassisk musik är inte bara för gamla människor, säger Yuki och skrattar.', 'ユキは、クラシック{音楽|おんがく}はお{年寄|としよ}りだけのものではないと{言|い}っています。'),
 ])
conv = ('Ni pratar om klassisk musik och om att gå på konsert.',
 ['Lyssnar du på klassisk musik? När?', 'Har du varit i ett konserthus eller på opera?', 'Vilken kompositör eller vilket verk tycker du om?', 'Sjunger man ”den nionde” där du kommer ifrån? Vad brukar man sjunga i december?'])
v3(95, 'klassisk-musik', 'Klassisk musik', 'クラシック{音楽|おんがく}',
   'Du lär dig att prata om klassisk musik och om att gå på konsert: vem som skriver musiken, hur ett stort verk är uppbyggt, vilka grupper och röster som framför det och hur man beskriver en kväll i konserthuset.',
   'クラシック{音楽|おんがく}とコンサートに{行|い}くことについて{話|はな}せるようになります。{誰|だれ}が{曲|きょく}を{書|か}くのか、{大|おお}きな{作品|さくひん}がどのように{組|く}み{立|た}てられているか、どんな{楽団|がくだん}や{声|こえ}がそれを{演奏|えんそう}するか、そしてコンサートホールでの{夜|よる}をどう{表現|ひょうげん}するかを{学|まな}びます。',
   'B1', reading, conv, tags=['musik', 'kultur', 'klassisk musik'])
