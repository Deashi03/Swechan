import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
fix('s.spöknät.1',
    examples=[{'sv': 'Några personer tog upp ett spöknät från botten.', 'ja': '{何人|なんにん}かの{人|ひと}が、{海底|かいてい}からゴーストネットを{引|ひ}き{上|あ}げました。'},
              {'sv': 'Vi hittade en fågel som hade fastnat i ett spöknät.', 'ja': '{私|わたし}たちは、ゴーストネットにからまった{鳥|とり}を{見|み}つけました。'}],
    explanation={'sv': 'Ett spöknät är ett nät för fisk som ingen längre tar hand om. Det kan ha kommit bort i en storm eller tappats av en båt. Nätet är av plast och kan ligga i havet i många år, och fiskar, fåglar och andra djur fastnar i det.',
                 'ja': '「spöknät」は、もう{誰|だれ}も{管理|かんり}していない{漁網|ぎょもう}です。{嵐|あらし}で{外|はず}れたり、{船|ふね}から{落|お}ちたりしたものです。プラスチックでできているので{何年|なんねん}も{海|うみ}の{中|なか}に{残|のこ}り、{魚|さかな}や{鳥|とり}などの{動物|どうぶつ}がからまります。'})
reading = ('Avfall som inte syns', [
 'Det mesta av plasten i havet syns inte. Den har blivit mikroplast, alltså så små bitar att man knappt kan se dem. I Sverige kommer en stor del av mikroplasten från däckslitage. När bilen kör, nöts små bitar av däcken bort mot vägen, och regnet för dem vidare till diken, sjöar och hav.',
 'En annan källa är konstgräs. På många fotbollsplaner ligger små gummibitar mellan plastgräset, och de följer med spelarnas skor och kläder eller sköljs bort av regnet. I havet finns också större plast. Ett spöknät är ett nät för fisk som har kommit bort och som fortsätter att fånga fiskar och fåglar i många år.',
 'Kemiskt avfall är ett annat problem som inte syns. Det kan vara rester av färg, lösningsmedel, olja eller rengöringsmedel. Om förpackningen har en varningssymbol, till exempel en eld eller en död fisk, är innehållet farligt för människor eller för naturen.',
 'Man får aldrig hälla ut sådant avfall i avloppet eller i naturen. Reningsverken kan inte ta bort alla kemikalier, och de kan skada livet i vattnet. En färgrest i burken ska i stället lämnas på kommunens återvinningscentral. Små mängder farligt avfall kan man ofta lämna på en miljöstation, till exempel vid en bensinstation.',
 'Hemma börjar det med källsortering. Matavfall, förpackningar av papper, plast, glas och metall sorteras var för sig. Det som blir kvar kallas restavfall, och det bränns och blir värme och el. Farligt avfall får inte ligga bland restavfallet.'],
 [ch('q1', 'detail', 'Var kommer en stor del av mikroplasten i Sverige ifrån?', ['Från däckslitage', 'Från spöknät', 'Från färgrester', 'Från restavfall'],
     'I Sverige kommer en stor del av mikroplasten från däckslitage.', 'スウェーデンでは、マイクロプラスチックの{多|おお}くがタイヤの{摩耗|まもう}から{来|き}ています。'),
  tf('q2', 'detail', 'Ett spöknät slutar fånga fisk när det har kommit bort.', False,
     'Ett spöknät är ett nät för fisk som har kommit bort och som fortsätter att fånga fiskar och fåglar i många år.', 'ゴーストネットは、なくなったあとも{何年|なんねん}も{魚|さかな}や{鳥|とり}を{捕|と}らえ{続|つづ}けます。'),
  ch('q3', 'usage', 'Vad visar en varningssymbol på en förpackning?', ['Att innehållet är farligt', 'Att man kan källsortera den', 'Att den är gjord av plast', 'Att den är billig'],
     'Om förpackningen har en varningssymbol, till exempel en eld eller en död fisk, är innehållet farligt för människor eller för naturen.', '{容器|ようき}に{警告|けいこく}マークがあれば、{中身|なかみ}は{人|ひと}や{自然|しぜん}にとって{危険|きけん}です。'),
  ch('q4', 'inference', 'Varför får man inte hälla ut färg i avloppet?', ['Reningsverken kan inte ta bort alla kemikalier', 'Avloppet blir för fullt', 'Färgen blir restavfall', 'Det kostar pengar'],
     'Reningsverken kan inte ta bort alla kemikalier, och de kan skada livet i vattnet.', '{下水処理場|げすいしょりじょう}ではすべての{化学物質|かがくぶっしつ}を{取|と}り{除|のぞ}けず、{水|みず}の{中|なか}の{生|い}き{物|もの}を{傷|きず}つけることがあるからです。'),
  tf('q5', 'detail', 'Restavfallet bränns och blir värme och el.', True,
     'Det som blir kvar kallas restavfall, och det bränns och blir värme och el.', '{残|のこ}ったごみは{燃|も}やされ、{熱|ねつ}や{電気|でんき}になります。')])
conv = ('Ni pratar om sopor och farligt avfall hemma.',
 ['Hur sorterar man sopor där du bor? Är det svårt?', 'Vad gör du med färg eller batterier som du inte behöver längre?',
  'Tycker du att man ska sluta bygga fotbollsplaner med konstgräs?', 'Hur skiljer sig källsorteringen i Japan från den i Sverige?'])
fd(493, 'kemiskt-avfall-och-mikroplast', 'Kemiskt avfall och mikroplast', '{化学廃棄物|かがくはいきぶつ}とマイクロプラスチック',
   'Lär dig förklara var mikroplast och kemiskt avfall kommer ifrån, och hur man tar hand om farligt avfall och sorterar sina sopor.',
   'マイクロプラスチックや{化学廃棄物|かがくはいきぶつ}がどこから{来|く}るか、そして{有害|ゆうがい}なごみの{扱|あつか}い{方|かた}とごみの{分別|ぶんべつ}のしかたを{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['miljö', 'avfall'])
