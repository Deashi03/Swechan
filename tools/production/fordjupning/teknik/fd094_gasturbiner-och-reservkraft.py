import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
fix('s.gasturbin.1', explanation={
 'sv': 'En gasturbin fungerar ungefär som motorn på ett stort flygplan. Luft trycks ihop i en kompressor, blandas med bränsle och brinner. De heta gaserna får turbinen att snurra, och turbinen driver en generator. I Sverige används gasturbiner mest när andra kraftverk inte räcker till, eftersom de kan starta snabbt men är dyra att köra och ger utsläpp.',
 'ja': 'ガスタービンは、{大|おお}きな{飛行機|ひこうき}のエンジンとだいたい{同|おな}じしくみです。{空気|くうき}を{圧縮機|あっしゅくき}で{圧縮|あっしゅく}し、{燃料|ねんりょう}と{混|ま}ぜて{燃|も}やします。その{熱|あつ}いガスでタービンが{回|まわ}り、タービンが{発電機|はつでんき}を{動|うご}かします。すばやく{起動|きどう}できますが、{運転|うんてん}にお{金|かね}がかかり{排出|はいしゅつ}もあるので、スウェーデンでは{主|おも}にほかの{発電所|はつでんしょ}だけでは{足|た}りないときに{使|つか}われます。'})
fix('s.spillvärme.1', examples=[
 {'sv': 'Spillvärmen från fabriken värmer bostäder i staden.', 'ja': '{工場|こうじょう}の{廃熱|はいねつ}が{町|まち}の{住宅|じゅうたく}を{温|あたた}めています。'},
 {'sv': 'Datorhallen säljer sin spillvärme, som sedan värmer upp lägenheter.', 'ja': 'そのデータセンターは{廃熱|はいねつ}を{売|う}っていて、その{熱|ねつ}がアパートを{温|あたた}めています。'}],
 explanation={'sv': 'Alla värmemaskiner ger spillvärme. Förr släppte man ofta ut den i luften eller i havet. I Sverige tar man i dag vara på mycket spillvärme från industrier och datorhallar och skickar den i rör till bostäder, där den används för att värma husen.',
  'ja': 'すべての{熱機関|ねつきかん}は{廃熱|はいねつ}を{出|だ}します。{昔|むかし}はそれを{空気|くうき}や{海|うみ}にそのまま{出|だ}すことがよくありました。{今|いま}のスウェーデンでは、{工場|こうじょう}やデータセンターの{廃熱|はいねつ}の{多|おお}くを{利用|りよう}し、{管|かん}を{通|とお}して{住宅|じゅうたく}に{送|おく}って、{家|いえ}を{温|あたた}めるのに{使|つか}っています。'})
reading = ('När elen inte räcker', [
 'El måste göras i samma ögonblick som den används. Därför måste det hela tiden finnas lika mycket el som människor och företag behöver. Elen mäts i kilowattimmar, och på elräkningen ser man hur många kilowattimmar man har använt.',
 'Vissa tider använder många människor mycket el samtidigt. En kall vintermorgon värmer alla sina hus, lagar frukost och laddar bilar på en gång. En sådan kort tid kallas effekttopp. Då räcker det inte alltid med vindkraft och sol, som är väderberoende. Det behövs planerbar kraft, alltså kraftverk som man kan starta när man vill.',
 'En gasturbin är ett exempel på planerbar kraft. Den fungerar ungefär som motorn på ett flygplan: luft trycks ihop, blandas med bränsle och brinner, och de heta gaserna får turbinen att snurra. En gasturbin kan starta på några minuter. I Sverige används gasturbiner därför mest som reservkraft, när andra kraftverk inte räcker till eller slutar fungera. De är dyra att köra, och avgaserna ger utsläpp.',
 'I alla kraftverk där något brinner blir det en energiförlust. En stor del av energin i bränslet blir värme som inte blir el. Den värmen kallas spillvärme. I många länder kyler man ner vattnet i stora kyltorn, och det vita som kommer ut är ånga. I Sverige tar man ofta vara på spillvärmen och använder den för att värma bostäder i närheten.',
 'Ett kraftverk som bara används ibland måste ändå vara redo. Därför behövs regelbundet underhåll: man kontrollerar och lagar turbinen, och man provar att starta den. Annars kan det hända att reservkraften inte fungerar just när den behövs.'],
 [ch('q1', 'detail', 'Vad kallas en kort tid när många använder mycket el samtidigt?', ['En effekttopp', 'En energiförlust', 'Reservkraft', 'Spillvärme'],
     'En sådan kort tid kallas effekttopp.', '{多|おお}くの{人|ひと}が{同時|どうじ}にたくさん{電気|でんき}を{使|つか}う{短|みじか}い{時間|じかん}を「effekttopp（{需要|じゅよう}のピーク）」と{言|い}います。'),
  tf('q2', 'detail', 'En gasturbin kan starta på några minuter.', True,
     'En gasturbin kan starta på några minuter.', 'ガスタービンは{数分|すうふん}で{起動|きどう}できます。'),
  ch('q3', 'usage', 'Vilket ord passar? Kraftverk som man kan starta när man vill kallas … kraftverk.', ['planerbara', 'väderberoende', 'förnybara', 'ojämna'],
     'Det behövs planerbar kraft, alltså kraftverk som man kan starta när man vill.', '「planerbar」は、{天気|てんき}に{関係|かんけい}なく{好|す}きなときに{動|うご}かせるという{意味|いみ}です。'),
  tf('q4', 'inference', 'I en gasturbin blir all energi i bränslet till el.', False,
     'En stor del av energin i bränslet blir värme som inte blir el.', '{燃料|ねんりょう}のエネルギーの{多|おお}くは{電気|でんき}にならず、{熱|ねつ}として{失|うしな}われます。'),
  ch('q5', 'inference', 'Varför behöver en gasturbin underhåll fast den sällan används?', ['Annars kanske den inte fungerar när den behövs', 'Annars blir elen dyrare', 'Annars blir det fler effekttoppar', 'Annars kommer det mer ånga ur kyltornen'],
     'Annars kan det hända att reservkraften inte fungerar just när den behövs.', '{手入|てい}れをしないと、{予備電源|よびでんげん}が{必要|ひつよう}なときに{動|うご}かないことがあります。')])
conv = ('Ni pratar om el, elpriser och vad som händer när elen inte räcker.',
 ['Vet du ungefär hur många kilowattimmar du använder i månaden?', 'Har du varit med om ett strömavbrott? Vad gjorde du?',
  'Försöker du använda mindre el när elpriset är högt? Hur?', 'Vad tycker du är viktigast: billig el, säker el eller ren el?'])
fd(94, 'gasturbiner-och-reservkraft', 'Gasturbiner och reservkraft', 'ガスタービンと{予備電源|よびでんげん}',
   'Lär dig förklara varför elen måste räcka hela tiden, vad som händer när många använder el samtidigt och hur gasturbiner används som reserv.',
   'なぜ{電気|でんき}が{常|つね}に{足|た}りていなければならないか、{多|おお}くの{人|ひと}が{同時|どうじ}に{電気|でんき}を{使|つか}うと{何|なに}が{起|お}こるか、そしてガスタービンが{予備|よび}としてどう{使|つか}われるかを{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['energi', 'elproduktion'])
