import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from vd import *
fix('s.smasha.1', usageNote={'sv': 'Man smashar ofta i ett hopp, nära nätet. Ordet används i volleyboll och tennis.',
    'ja': 'ネットの{近|ちか}くでジャンプしながらスマッシュすることが{多|おお}いです。バレーボールでもテニスでも{使|つか}う{言葉|ことば}です。'})
fix('s.dyka.1', examples=[{'sv': 'Pojken dök ner till botten och tog upp en sten.', 'ja': '{男|おとこ}の{子|こ}は{底|そこ}まで{潜|もぐ}って、{石|いし}を{拾|ひろ}ってきました。'}])
fix('s.skott.1', defSv='När någon skjuter en gång, så att en kula flyger iväg.',
    defJa='{誰|だれ}かが{一度|いちど}{撃|う}って、{弾|たま}が{飛|と}び{出|だ}すこと。')
reading = ('Från hallen till stranden', [
 'På vintern spelar Sofia volleyboll i en klubb. De tränar i en idrottshall två kvällar i veckan. Hon har alltid knäskydd, eftersom man ofta hamnar på golvet.',
 'På sommaren spelar hon i stället beachvolley. Då spelar man två mot två på sand, och man behöver inga knäskydd. Den här lördagen har hon med sig sin vän Daniel till stranden. Han spelar annars fotboll.',
 'Sofia börjar med att serva. Daniel springer fram till nätet. När bollen kommer tillbaka hoppar Sofia högt och smashar den ner i sanden på andra sidan. – Snyggt! ropar Daniel.',
 'Sedan är det Daniels tur att stå vid nätet. Han försöker blockera en boll som det andra laget smashar, men den går förbi hans händer. Han dyker efter den, men når den inte. Han får sand i hela ansiktet och skrattar.',
 'I slutet av matchen kommer en boll högt mot Daniel. Han nickar den över nätet, precis som i fotboll. – Får man göra så? frågar han. – Ja, i volleyboll får man använda hela kroppen, svarar Sofia. Då försöker Daniel sparka bollen, men skottet går långt över nätet och ut i vattnet.'],
 [ch('q1', 'detail', 'Varför har Sofia knäskydd när hon spelar i hallen?', ['Man hamnar ofta på golvet', 'Hon har ont i knät', 'Det är kallt i hallen', 'Tränaren vill det'],
     'Hon har alltid knäskydd, eftersom man ofta hamnar på golvet.', '{床|ゆか}に{倒|たお}れることがよくあるので、いつもひざ{当|あ}てをつけています。'),
  ch('q2', 'usage', 'Vad gör Sofia när hon smashar?', ['Hon slår bollen hårt ner över nätet', 'Hon slår den första bollen', 'Hon står vid nätet med armarna uppe', 'Hon kastar sig efter bollen'],
     'När bollen kommer tillbaka hoppar Sofia högt och smashar den ner i sanden på andra sidan.', 'ソフィアは{高|たか}くジャンプして、ボールを{相手|あいて}{側|がわ}の{砂|すな}に{強|つよ}く{打|う}ちつけます。'),
  tf('q3', 'detail', 'I beachvolley spelar man sex mot sex.', False,
     'Då spelar man två mot två på sand, och man behöver inga knäskydd.', 'ビーチバレーは{砂|すな}の{上|うえ}で{二人|ふたり}{対|たい}{二人|ふたり}で{行|おこな}います。'),
  tf('q4', 'inference', 'Daniel lyckas stoppa bollen vid nätet.', False,
     'Han försöker blockera en boll som det andra laget smashar, men den går förbi hans händer.', 'ダニエルはブロックしようとしましたが、ボールは{手|て}の{横|よこ}を{抜|ぬ}けていきました。'),
  ch('q5', 'inference', 'Varför frågar Daniel om man får nicka bollen?', ['Han är van vid reglerna i fotboll', 'Han har ont i armarna', 'Sofia har sagt nej', 'Bollen är för tung'],
     'Han nickar den över nätet, precis som i fotboll.', 'ダニエルはふだんサッカーをしているので、サッカーのようにヘディングしてしまい、バレーボールでもしてよいのか{分|わ}からなかったのです。')])
conv = ('Ni pratar om bollsporter som ni spelar eller tittar på.',
 ['Har du spelat volleyboll eller beachvolley? Var?', 'Vilken bollsport tycker du är roligast att spela?',
  'Vad är svårast: att serva, att smasha eller att blockera?', 'Vilka sporter spelar man mycket på stranden i Japan?'])
vd(51, 'slag-och-hopp-i-bollsport', 'Slag och hopp i bollsport', '{球技|きゅうぎ}で{打|う}つ・{跳|と}ぶ',
   'Lär dig att berätta vad spelarna gör i volleyboll och andra bollsporter, både inne i en hall och ute på stranden.',
   'バレーボールなどの{球技|きゅうぎ}で、{選手|せんしゅ}がどんな{動|うご}きをするかを、{体育館|たいいくかん}でもビーチでも{話|はな}せるようになります。',
   'B1', reading, conv, tags=['sport', 'fritid'])
