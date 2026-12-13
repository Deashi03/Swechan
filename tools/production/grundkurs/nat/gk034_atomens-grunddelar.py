import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from gk import *
fix('s.attrahera.2', defSv='Få människor att vilja komma eller vara med.',
    defJa='{人|ひと}に、{来|き}たい、{参加|さんか}したいと{思|おも}わせる。')
# Obs: på vägen kommer tiomodul 34 före tiomodul 15 (atom, partikel, proton, elektron, laddning …).
# Därför beskrivs atomen här med modulens egna ord: byggsten, kärna, nukleon, elektronhölje, positiv/negativ laddning.
fix('s.byggsten.1',
    defSv='En av de små delar som något större är byggt av, som stenarna i ett hus av sten.',
    defJa='{石|いし}の{家|いえ}の{石|いし}のように、もっと{大|おお}きなものを{作|つく}っている{小|ちい}さな{部分|ぶぶん}の{一|ひと}つ。',
    examples=[{'sv': 'Allt omkring oss är byggt av mycket små byggstenar.', 'ja': '{身|み}のまわりのものはすべて、とても{小|ちい}さな{構成要素|こうせいようそ}でできています。'},
              {'sv': 'Proteiner är viktiga byggstenar i kroppen.', 'ja': 'タンパク{質|しつ}は{体|からだ}の{大切|たいせつ}な{構成要素|こうせいようそ}です。'}],
    explanation={'sv': 'En byggsten är egentligen en sten eller en bit trä som man bygger något av. Men ordet används ofta för de små delar som något större består av. Man säger till exempel att proteiner är kroppens byggstenar, och att allt omkring oss är byggt av mycket små byggstenar.',
                 'ja': '「byggsten」はもともと、{何|なに}かを{建|た}てるための{石|いし}やブロックのことです。しかし、もっと{大|おお}きなものを{作|つく}っている{小|ちい}さな{部分|ぶぶん}という{意味|いみ}でもよく{使|つか}います。たとえば「タンパク{質|しつ}は{体|からだ}の byggstenar」と{言|い}い、{身|み}のまわりのものはすべてとても{小|ちい}さな byggstenar でできている、とも{言|い}います。'})
fix('s.byggsten.2', defSv='En sten eller en bit som man bygger något av, till exempel ett hus eller ett torn.',
    defJa='{家|いえ}や{塔|とう}などを{建|た}てるための{石|いし}やブロック。')
fix('s.elektronhölje.1',
    defSv='Den yttre delen av ett ämnes minsta byggstenar. Den ligger runt en mycket liten kärna i mitten.',
    defJa='{物質|ぶっしつ}のいちばん{小|ちい}さな{構成要素|こうせいようそ}（{原子|げんし}）の{外側|そとがわ}の{部分|ぶぶん}。{真|ま}ん{中|なか}のとても{小|ちい}さな{核|かく}のまわりにある。',
    examples=[{'sv': 'Den lilla kärnan ligger i mitten, och elektronhöljet ligger runt den.', 'ja': '{小|ちい}さな{原子核|げんしかく}は{真|ま}ん{中|なか}にあり、そのまわりに{電子|でんし}の{部分|ぶぶん}があります。'},
              {'sv': 'Elektronhöljet är stort, men det väger nästan ingenting.', 'ja': '{電子|でんし}の{部分|ぶぶん}は{大|おお}きいですが、ほとんど{重|おも}さがありません。'}],
    explanation={'sv': 'I svenska skolböcker i kemi delar man ofta ett ämnes minsta byggstenar i två delar: kärnan i mitten och elektronhöljet runt den. Elektronhöljet är mycket större än kärnan men väger nästan ingenting. När ett ämne blir ett nytt ämne, är det elektronhöljet som ändras, inte kärnan.',
                 'ja': 'スウェーデンの{化学|かがく}の{教科書|きょうかしょ}では、{物質|ぶっしつ}のいちばん{小|ちい}さな{構成要素|こうせいようそ}（{原子|げんし}）をよく{二|ふた}つに{分|わ}けます。{真|ま}ん{中|なか}の{核|かく}と、そのまわりの「elektronhölje」（{電子|でんし}の{部分|ぶぶん}）です。elektronhölje は{核|かく}よりずっと{大|おお}きいのに、ほとんど{重|おも}さがありません。{物質|ぶっしつ}が{新|あたら}しい{物質|ぶっしつ}に{変|か}わるとき、{変|か}わるのは{核|かく}ではなくこの{部分|ぶぶん}です。'})
fix('s.nukleon.1',
    defSv='En av de små delar som finns i kärnan, innanför elektronhöljet.',
    defJa='{電子|でんし}の{部分|ぶぶん}の{内側|うちがわ}、{原子核|げんしかく}の{中|なか}にある{小|ちい}さな{粒子|りゅうし}の{一|ひと}つ。',
    examples=[{'sv': 'Kärnan består av nukleoner, som sitter mycket nära varandra.', 'ja': '{原子核|げんしかく}は、すぐ{近|ちか}くに{集|あつ}まった{核子|かくし}でできています。'},
              {'sv': 'Ju fler nukleoner kärnan har, desto tyngre är den.', 'ja': '{原子核|げんしかく}の{核子|かくし}が{多|おお}いほど、{原子核|げんしかく}は{重|おも}くなります。'}],
    explanation={'sv': 'Nukleon är ett namn för alla de små delar som kärnan består av. Det finns två sorter, men båda kallas nukleoner. Elektronhöljet består inte av nukleoner, eftersom det ligger utanför kärnan. Ordet är ovanligt i vardagen och används mest i kemi och fysik.',
                 'ja': '「nukleon（{核子|かくし}）」は、{原子核|げんしかく}をつくっている{小|ちい}さな{粒子|りゅうし}をまとめて{呼|よ}ぶ{名前|なまえ}です。{二種類|にしゅるい}（{陽子|ようし}と{中性子|ちゅうせいし}）ありますが、どちらも nukleon と{呼|よ}びます。{電子|でんし}の{部分|ぶぶん}は{原子核|げんしかく}の{外|そと}にあるので、nukleon ではありません。ふだんはあまり{使|つか}わず、おもに{化学|かがく}や{物理|ぶつり}で{使|つか}います。'})
fix('s.kretsa.1', usageNote={'sv': 'I en enkel bild kretsar elektronhöljet runt kärnan. I verkligheten är det svårare än så.',
                             'ja': '{簡単|かんたん}な{説明|せつめい}では、{電子|でんし}の{部分|ぶぶん}は{原子核|げんしかく}の{周|まわ}りを{回|まわ}っていると{言|い}います。{本当|ほんとう}はもっと{複雑|ふくざつ}です。'})
fix('s.tomrum.1',
    examples=[{'sv': 'Det får inte finnas något tomrum i lådan.', 'ja': '{箱|はこ}の{中|なか}にすき{間|ま}があってはいけません。'},
              {'sv': 'Fyll tomrummen med papper, så att inget går sönder.', 'ja': '{何|なに}も{壊|こわ}れないように、すき{間|ま}を{紙|かみ}で{埋|う}めてください。'}],
    explanation={'sv': 'Tomrum är en plats där det inte finns något, till exempel luft i en låda runt det man skickar. Man fyller tomrum med papper så att sakerna inte rör sig och går sönder.',
                 'ja': '「tomrum」は、{送|おく}るものの{周|まわ}りの{箱|はこ}の{中|なか}の{空気|くうき}など、{何|なに}もない{場所|ばしょ}です。{物|もの}が{動|うご}いて{壊|こわ}れないよう、{紙|かみ}ですき{間|ま}を{埋|う}めます。'})
fix('s.positiv-laddning.1',
    defSv='Det som några av nukleonerna i kärnan har. Man skriver det med plus (+).',
    defJa='{原子核|げんしかく}の{核子|かくし}のいくつか（{陽子|ようし}）がもっているもの。プラス（＋）で{書|か}く。',
    examples=[{'sv': 'Kärnan har positiv laddning.', 'ja': '{原子核|げんしかく}は{正|せい}の{電荷|でんか}をもっています。'},
              {'sv': 'Kärnan har positiv laddning, eftersom några av nukleonerna har det.', 'ja': '{核子|かくし}のいくつかが{正|せい}の{電荷|でんか}をもっているので、{原子核|げんしかく}は{正|せい}の{電荷|でんか}をもっています。'}],
    explanation={'sv': 'Positiv laddning skriver man med plus (+). Det finns också en motsatt sort, som man skriver med minus (−). Kärnan har positiv laddning, eftersom några av nukleonerna har det. Om ett ämnes minsta byggsten förlorar en del av sitt elektronhölje, får hela byggstenen positiv laddning.',
                 'ja': '{正|せい}の{電荷|でんか}はプラス（＋）で{書|か}きます。{反対|はんたい}の{種類|しゅるい}もあり、それはマイナス（−）で{書|か}きます。{核子|かくし}のいくつかが{正|せい}の{電荷|でんか}をもっているので、{原子核|げんしかく}は{正|せい}の{電荷|でんか}をもっています。{物質|ぶっしつ}のいちばん{小|ちい}さな{構成要素|こうせいようそ}が{電子|でんし}の{部分|ぶぶん}の{一部|いちぶ}を{失|うしな}うと、{全体|ぜんたい}が{正|せい}の{電荷|でんか}をもちます。'})
fix('s.negativ-laddning.1',
    defSv='Det som elektronhöljet har. Man skriver det med minus (−).',
    defJa='{電子|でんし}の{部分|ぶぶん}がもっているもの。マイナス（－）で{書|か}く。',
    examples=[{'sv': 'Elektronhöljet har negativ laddning.', 'ja': '{電子|でんし}の{部分|ぶぶん}は{負|ふ}の{電荷|でんか}をもっています。'},
              {'sv': 'Positiv laddning och negativ laddning dras till varandra.', 'ja': '{正|せい}の{電荷|でんか}と{負|ふ}の{電荷|でんか}は{引|ひ}き{合|あ}います。'}],
    explanation={'sv': 'Negativ laddning är motsatsen till positiv laddning. Elektronhöljet har negativ laddning. En positiv och en negativ laddning drar sig till varandra, medan två saker med negativ laddning trycker bort varandra. Därför stannar elektronhöljet kvar runt den positiva kärnan.',
                 'ja': '「negativ laddning（{負|ふ}の{電荷|でんか}）」は{正|せい}の{電荷|でんか}の{反対|はんたい}です。{電子|でんし}の{部分|ぶぶん}は{負|ふ}の{電荷|でんか}をもっています。{正|せい}と{負|ふ}の{電荷|でんか}は{引|ひ}き{合|あ}い、{負|ふ}の{電荷|でんか}をもつもの{同士|どうし}は{反発|はんぱつ}し{合|あ}います。そのため、{電子|でんし}の{部分|ぶぶん}はプラスの{原子核|げんしかく}のまわりにとどまります。'})
fix('s.attrahera.1',
    defSv='Om magneter, och om positiv och negativ laddning: dra något till sig.',
    defJa='（{磁石|じしゃく}や、プラスとマイナスの{電荷|でんか}が）{何|なに}かを{自分|じぶん}のほうへ{引|ひ}き{寄|よ}せる。',
    usageNote={'sv': 'Motsatsen är repellera, att trycka bort. Positiv laddning attraherar negativ laddning.',
               'ja': '{反対|はんたい}は「repellera（{反発|はんぱつ}する）」です。{正|せい}の{電荷|でんか}は{負|ふ}の{電荷|でんか}を{引|ひ}きつけます。'},
    explanation={'sv': 'Attrahera är ett fackord i fysik. Positiv och negativ laddning attraherar varandra. I vardagen säger man oftare att de drar till sig varandra. Ordet kan också betyda att något får människor att vilja komma: Staden attraherar många turister.',
                 'ja': '「attrahera」は{物理|ぶつり}の{専門用語|せんもんようご}です。プラスとマイナスの{電荷|でんか}は、{互|たが}いに{引|ひ}きつけ{合|あ}います。ふだんは「dra till sig」とよく{言|い}います。{人|ひと}を{引|ひ}きつけるという{意味|いみ}でも{使|つか}います：「Staden attraherar många turister（その{町|まち}は{多|おお}くの{観光客|かんこうきゃく}を{引|ひ}きつける）」。'})
fix('s.repellera.1',
    defSv='Om magneter, och om positiv eller negativ laddning: trycka bort något från sig.',
    defJa='（{磁石|じしゃく}や、プラスやマイナスの{電荷|でんか}が）{何|なに}かを{自分|じぶん}から{押|お}しのける。',
    examples=[{'sv': 'Två saker med negativ laddning repellerar varandra.', 'ja': '{負|ふ}の{電荷|でんか}をもつ{二|ふた}つのものは、{互|たが}いに{反発|はんぱつ}し{合|あ}います。'},
              {'sv': 'De två magneterna repellerade varandra så starkt att de hoppade isär.', 'ja': '{二|ふた}つの{磁石|じしゃく}は{強|つよ}く{反発|はんぱつ}し{合|あ}って、ぱっと{離|はな}れました。'}],
    explanation={'sv': 'Två saker med positiv laddning repellerar varandra, och det gör också två saker med negativ laddning. I vardagen säger man att de stöter bort varandra. Samma sak händer med två magneter som vänder samma ände mot varandra.',
                 'ja': '{正|せい}の{電荷|でんか}をもつもの{同士|どうし}は{反発|はんぱつ}し{合|あ}い、{負|ふ}の{電荷|でんか}をもつもの{同士|どうし}も{同|おな}じです。ふだんは「stöta bort varandra」とも{言|い}います。{二|ふた}つの{磁石|じしゃく}の{同|おな}じ{端|はし}を{向|む}かい{合|あ}わせたときも、{同|おな}じことが{起|お}こります。'},
    frame={'subject': 'Magneten', 'complement': 'en annan magnet'})
reading = ('Vad finns inne i de minsta byggstenarna?', [
 'Allt omkring oss är byggt av mycket små byggstenar. Helium är en lätt gas, men också helium består av sådana byggstenar. De är så små att ingen kan se dem med ögonen. Ändå vet man i dag ganska mycket om hur de ser ut inuti.',
 'I mitten finns en mycket liten kärna. Kärnan består av nukleoner, som sitter mycket nära varandra. Nästan allt som byggstenen väger finns i kärnan. Runt kärnan finns elektronhöljet. I en enkel bild kretsar elektronhöljet runt kärnan, ungefär som jorden kretsar runt solen. I verkligheten är det svårare än så.',
 'Elektronhöljet är mycket större än kärnan. Om kärnan var lika stor som en ärta, skulle elektronhöljet vara flera hundra meter brett. Mellan kärnan och elektronhöljet är det nästan bara tomrum.',
 'Kärnan har positiv laddning, och elektronhöljet har negativ laddning. Positiv och negativ laddning attraherar varandra. Därför stannar elektronhöljet runt kärnan. Men två saker med negativ laddning repellerar varandra.',
 'Det kan man se med en ballong. Om man gnider ballongen mot håret några gånger, får den negativ laddning. Då attraherar den små bitar papper. Två sådana ballonger repellerar varandra.'],
 [ch('q1', 'detail', 'Var finns nästan allt som byggstenen väger?', ['I kärnan', 'I elektronhöljet', 'I tomrummet', 'Mellan kärnan och elektronhöljet'],
     'Nästan allt som byggstenen väger finns i kärnan.', '{原子|げんし}の{重|おも}さのほとんどは{原子核|げんしかく}にあります。'),
  tf('q2', 'detail', 'Mellan kärnan och elektronhöljet finns det många nukleoner.', False,
     'Mellan kärnan och elektronhöljet är det nästan bara tomrum.', '{原子核|げんしかく}と{電子|でんし}の{部分|ぶぶん}の{間|あいだ}は、ほとんど{何|なに}もない{空間|くうかん}です。{核子|かくし}は{原子核|げんしかく}の{中|なか}にあります。'),
  ch('q3', 'inference', 'Varför stannar elektronhöljet runt kärnan?', ['Positiv och negativ laddning attraherar varandra', 'Kärnan är större än elektronhöljet', 'Elektronhöljet består av nukleoner', 'Kärnan har negativ laddning'],
     'Positiv och negativ laddning attraherar varandra.', '{正|せい}の{電荷|でんか}（{原子核|げんしかく}）と{負|ふ}の{電荷|でんか}（{電子|でんし}の{部分|ぶぶん}）は{引|ひ}き{合|あ}うからです。'),
  ch('q4', 'usage', 'Vilket ord passar? ”Jorden … runt solen.”', ['kretsar', 'repellerar', 'attraherar', 'väger'],
     'I en enkel bild kretsar elektronhöljet runt kärnan, ungefär som jorden kretsar runt solen.', '「kretsa」は{何|なに}かの{周|まわ}りをくり{返|かえ}し{回|まわ}ることです。{地球|ちきゅう}は{太陽|たいよう}の{周|まわ}りを{回|まわ}っています。'),
  ch('q5', 'inference', 'Två ballonger har båda negativ laddning. Vad händer när man håller dem nära varandra?', ['De trycker bort varandra', 'De dras till varandra', 'De blir till helium', 'De kretsar runt varandra'],
     'Två sådana ballonger repellerar varandra.', '{負|ふ}の{電荷|でんか}をもつ{二|ふた}つの{風船|ふうせん}は、{互|たが}いに{反発|はんぱつ}し{合|あ}います。')])
conv = ('Ni pratar om hur små saker kan vara och vad man kan lära sig om dem utan att se dem.',
 ['Hur kan man veta något om saker som är för små för att se?', 'Har du provat att få en ballong att dra till sig papper eller hår?',
  'Var har du sett magneter som drar till sig eller trycker bort varandra?', 'Varför tror du att helium används i ballonger?'])
gk(34, 'atomens-grunddelar', 'Atomens grunddelar', '{原子|げんし}の{基本的|きほんてき}な{構成|こうせい}',
   'Lär dig beskriva hur ett ämnes minsta byggstenar är uppbyggda med en kärna och ett elektronhölje, och hur positiv och negativ laddning påverkar varandra.',
   '{物質|ぶっしつ}のいちばん{小|ちい}さな{構成要素|こうせいようそ}（{原子|げんし}）が{原子核|げんしかく}と{電子|でんし}の{部分|ぶぶん}からどのようにできているか、そして{正|せい}と{負|ふ}の{電荷|でんか}がどのように{影響|えいきょう}し{合|あ}うかを{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['kemi', 'fysik', 'naturvetenskap'])
