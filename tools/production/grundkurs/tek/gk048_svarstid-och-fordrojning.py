import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from gk import *
fix('s.svarstid.1', explanation={
    'sv': 'Om du trycker på en knapp i ett spel och det tar en liten stund innan något händer på skärmen, då är svarstiden lång. Även med stor bandbredd kan svarstiden vara lång, för bandbredd handlar om hur mycket data som får plats, inte om hur snabbt den kommer fram.',
    'ja': 'ゲームでボタンを{押|お}してから{画面|がめん}で{何|なに}かが{起|お}こるまで{少|すこ}し{間|ま}があるなら、{応答時間|おうとうじかん}が{長|なが}いのです。{帯域幅|たいいきはば}が{大|おお}きくても{応答時間|おうとうじかん}が{長|なが}いことがあります。「bandbredd」はどれだけたくさんのデータが{通|とお}れるかであって、どれだけ{速|はや}く{届|とど}くかではないからです。'})
fix('s.millisekund.1', explanation={
    'sv': 'Det tar några hundra millisekunder att blinka med ögonen, så en millisekund är mycket kort tid. Svarstider på internet mäts i millisekunder: under 20 millisekunder är mycket bra, men över 100 millisekunder märks det i spel och samtal.',
    'ja': 'まばたきには{数百|すうひゃく}ミリ{秒|びょう}かかるので、1ミリ{秒|びょう}はとても{短|みじか}い{時間|じかん}です。インターネットの{応答時間|おうとうじかん}はミリ{秒|びょう}で{測|はか}ります。20ミリ{秒|びょう}{未満|みまん}ならとても{良|よ}いですが、100ミリ{秒|びょう}を{超|こ}えるとゲームや{通話|つうわ}で{気|き}になります。'})
fix('s.fördröjning.1',
    usageNote={'sv': 'Med fördröjning är det lätt att prata i munnen på varandra, eftersom man inte hör att den andra redan har börjat prata. För tåg och bussar säger man oftare att de är sena.',
               'ja': '{遅延|ちえん}があると、{相手|あいて}がもう{話|はな}し{始|はじ}めたことが{聞|き}こえないので、{話|はなし}がかぶりやすくなります。{電車|でんしゃ}やバスについては、「sena（{遅|おく}れている）」と{言|い}うほうがふつうです。'},
    explanation={'sv': 'Fördröjning betyder att något tar längre tid än det borde. I samtal på nätet märks det när den andra svarar lite för sent, eller när munnen och ljudet inte går samtidigt. Då är det lätt att två personer börjar prata samtidigt. Ordet används också om tåg, men om ett tåg säger man oftare att det är sent.',
                 'ja': '「fördröjning」は、{何|なに}かが{本来|ほんらい}より{時間|じかん}がかかることです。ネットでの{通話|つうわ}では、{相手|あいて}の{返事|へんじ}が{少|すこ}し{遅|おそ}かったり、{口|くち}の{動|うご}きと{音|おと}がずれたりするときに{気|き}づきます。そうなると、{二人|ふたり}が{同時|どうじ}に{話|はな}し{始|はじ}めてしまいがちです。{電車|でんしゃ}にも{使|つか}えますが、{電車|でんしゃ}の{場合|ばあい}は「det är sent（{遅|おく}れている）」と{言|い}うほうがふつうです。'})
fix('s.realtid.1',
    usageNote={'sv': 'En tavla vid hållplatsen kan också visa avgångar i realtid, men i appen kan man dessutom se var bussen är på kartan.',
               'ja': '{停留所|ていりゅうじょ}の{案内板|あんないばん}もリアルタイムで{発車|はっしゃ}{時刻|じこく}を{表示|ひょうじ}しますが、アプリではさらにバスが{地図|ちず}のどこにいるかも{見|み}られます。'},
    explanation={'sv': 'Realtid betyder att informationen visar hur det är just nu. En tidtabell säger när bussen ska gå, men i realtid ser man när den verkligen kommer, till exempel om den är fem minuter sen. Många appar för resor visar avgångar i realtid.',
                 'ja': '「realtid」は、{情報|じょうほう}が{今|いま}の{状態|じょうたい}を{示|しめ}しているという{意味|いみ}です。{時刻表|じこくひょう}はバスが{出|で}る{予定|よてい}を{示|しめ}しますが、リアルタイムなら、5{分|ふん}{遅|おく}れているなど、{実際|じっさい}にいつ{来|く}るかがわかります。{旅行|りょこう}や{移動|いどう}のためのアプリの{多|おお}くが、リアルタイムで{発車|はっしゃ}{時刻|じこく}を{表示|ひょうじ}します。'})
fix('s.videosamtal.1', defSv='Ett samtal där man både hör och ser varandra, till exempel på mobilen eller datorn.',
    defJa='スマホやパソコンなどで、お{互|たが}いの{声|こえ}を{聞|き}き、{顔|かお}を{見|み}ながら{話|はな}す{通話|つうわ}。')
fix('s.buffra.1',
    examples=[{'sv': 'Filmen buffrar hela tiden.', 'ja': '{映画|えいが}がずっと{読|よ}み{込|こ}み{中|ちゅう}で{止|と}まります。'},
              {'sv': 'Filmen slutade buffra när de andra i familjen slutade streama.', 'ja': '{家族|かぞく}のほかの{人|ひと}たちがストリーミングをやめたら、{映画|えいが}が{止|と}まらなくなりました。'}],
    explanation={'sv': 'Mitt i den spännande scenen stannar bilden och en liten ring börjar snurra: filmen buffrar. Den hämtar mer data innan den kan fortsätta, och det händer när uppkopplingen är för långsam för filmen. Om bilden i stället stannar och går igen hela tiden, men fortsätter, säger man att den hackar.',
                 'ja': 'いちばん{盛|も}り{上|あ}がる{場面|ばめん}で{画面|がめん}が{止|と}まり、{小|ちい}さな{輪|わ}がくるくる{回|まわ}り{始|はじ}める。それが「filmen buffrar」です。{続|つづ}きを{再生|さいせい}する{前|まえ}にデータを{読|よ}み{込|こ}んでいるのです。{接続|せつぞく}がその{映画|えいが}には{遅|おそ}すぎるときに{起|お}こります。{止|と}まったり{動|うご}いたりをくり{返|かえ}しながら{続|つづ}くときは、「hackar」と{言|い}います。'})
fix('s.buffra.2', defSv='Spara något extra, så att man har det om det behövs senare.')

reading = ('När det hackar på nätet', [
 'Bandbredd säger hur mycket data som får plats i uppkopplingen. Men för många saker är något annat lika viktigt: svarstiden. Svarstiden är den tid det tar för data att gå från din dator till en annan dator och tillbaka. Den mäts i millisekunder. En millisekund är en tusendels sekund.',
 'När man streamar en film spelar svarstiden inte så stor roll, eftersom filmen hämtar data lite i förväg. Men om uppkopplingen är för långsam räcker det inte. Då buffrar filmen: bilden stannar, och filmen hämtar mer data innan den kan fortsätta.',
 'I ett videosamtal är det annorlunda. Där måste ljud och bild komma fram i realtid, alltså nästan i samma stund som någon pratar. Om datapaket försvinner på vägen hackar bilden, och man hör bara vartannat ord. Om svarstiden är lång blir det en fördröjning. Då är det lätt att två personer börjar prata samtidigt.',
 'Många datorspel behöver också kort svarstid. Om du trycker på en knapp och det tar en stund innan något händer, kan du förlora. Därför vill många spelare ha en svarstid på bara några tiotal millisekunder.',
 'Ibland ligger problemet inte hemma. En tjänst på nätet kan vara överbelastad när för många använder den samtidigt, till exempel när en stor match visas på nätet. Då blir det segt för alla, hur bra uppkoppling man än har hemma.'],
 [ch('q1', 'detail', 'Vad är en millisekund?', ['En tusendels sekund', 'En tiondels sekund', 'Tusen sekunder', 'En minut'],
     'En millisekund är en tusendels sekund.', '1ミリ{秒|びょう}は1{秒|びょう}の{千分|せんぶん}の1です。'),
  tf('q2', 'detail', 'När man streamar en film är svarstiden det viktigaste.', False,
     'När man streamar en film spelar svarstiden inte så stor roll, eftersom filmen hämtar data lite i förväg.', '{映画|えいが}は{少|すこ}し{先|さき}にデータを{読|よ}み{込|こ}むので、ストリーミングでは{応答時間|おうとうじかん}はそれほど{重要|じゅうよう}ではありません。'),
  ch('q3', 'usage', 'Vilket ord passar? ”Bilden stannar, och filmen hämtar mer data. Filmen …”', ['buffrar', 'streamar', 'mäter', 'svarar'],
     'Då buffrar filmen: bilden stannar, och filmen hämtar mer data innan den kan fortsätta.', '{画面|がめん}が{止|と}まってデータを{読|よ}み{込|こ}むことを「buffra」と{言|い}います。'),
  tf('q4', 'inference', 'Med en lång svarstid kan två personer i ett videosamtal lätt börja prata samtidigt.', True,
     'Om svarstiden är lång blir det en fördröjning. Då är det lätt att två personer börjar prata samtidigt.', '{応答時間|おうとうじかん}が{長|なが}いと{遅延|ちえん}が{起|お}き、{二人|ふたり}が{同時|どうじ}に{話|はな}し{始|はじ}めやすくなります。'),
  ch('q5', 'inference', 'Varför kan internet bli segt under en stor match, enligt texten?', ['Tjänsten kan bli överbelastad', 'Svarstiden blir alltid kortare', 'Datorspel stänger av nätet', 'Filmen hämtar för lite data'],
     'En tjänst på nätet kan vara överbelastad när för många använder den samtidigt, till exempel när en stor match visas på nätet.', '{大|おお}きな{試合|しあい}のときなど、{大勢|おおぜい}が{同時|どうじ}に{使|つか}うと、サービスに{負担|ふたん}がかかりすぎることがあります。')])
conv = ('Ni pratar om problem med film, samtal och spel på nätet, och vad ni gör när det hackar.',
 ['När har du senast haft ett videosamtal som hackade? Vad gjorde ni?', 'Vad är värst för dig: att filmen buffrar eller att ljudet kommer med fördröjning?',
  'Spelar du datorspel på nätet? Märker du skillnad på svarstiden?', 'Vilka saker följer du i realtid, till exempel bussar eller matcher?'])
gk(48, 'svarstid-och-fordrojning', 'Svarstid och fördröjning', '{応答時間|おうとうじかん}と{遅延|ちえん}',
   'Lär dig förklara varför film, samtal och spel på nätet ibland stannar eller hackar, och vad skillnaden är mellan hur mycket data som får plats och hur snabbt den kommer fram.',
   'ネットの{映画|えいが}や{通話|つうわ}、ゲームがときどき{止|と}まったり{途切|とぎ}れたりする{理由|りゆう}と、データがどれだけ{通|とお}れるかとどれだけ{速|はや}く{届|とど}くかの{違|ちが}いを{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['internet', 'nätverk', 'datorer'])
