import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from gk import *
fix('s.rättskapacitet.1', examples=[
    {'sv': 'Ett nyfött barn har rättskapacitet och kan till exempel äga pengar.', 'ja': '{生|う}まれたばかりの{子|こ}どもにも{権利能力|けんりのうりょく}があり、たとえばお{金|かね}を{持|も}つことができます。'},
    {'sv': 'Rättskapaciteten börjar när man föds och slutar när man dör.', 'ja': '{権利能力|けんりのうりょく}は、{生|う}まれたときに{始|はじ}まり、{死|し}んだときに{終|お}わります。'}])
fix('s.rättshandling.1', examples=[
    {'sv': 'Att skriva under ett avtal är en rättshandling.', 'ja': '{契約書|けいやくしょ}に{署名|しょめい}することは{法律行為|ほうりつこうい}です。'},
    {'sv': 'Ett barn kan inte göra stora rättshandlingar, till exempel köpa en lägenhet, utan sina föräldrar.', 'ja': '{子|こ}どもは、{親|おや}なしでマンションを{買|か}うような{大|おお}きな{法律行為|ほうりつこうい}をすることはできません。'}])
fix('s.part.1', defSv='En av dem som har skrivit ett avtal eller som står mot varandra i en domstol.',
    defJa='{契約|けいやく}を{結|むす}んだ{人|ひと}たちや、{裁判|さいばん}で{争|あらそ}う{人|ひと}たちの{一方|いっぽう}。',
    explanation={
    'sv': 'En part är någon som är med i något juridiskt, till exempel ett avtal eller ett fall i domstol. När någon hyr en lägenhet är den som hyr ut och den som hyr parter i avtalet. En part kan vara en fysisk person eller en juridisk person. Man säger ofta båda parterna eller ena parten.',
    'ja': '「part（{当事者|とうじしゃ}）」は、{契約|けいやく}や{裁判|さいばん}など、{法的|ほうてき}なことにかかわっている{人|ひと}です。アパートを{借|か}りるときは、{貸|か}す{人|ひと}と{借|か}りる{人|ひと}が{契約|けいやく}の{当事者|とうじしゃ}です。{当事者|とうじしゃ}は{自然人|しぜんじん}でも{法人|ほうじん}でもかまいません。「båda parterna（{双方|そうほう}）」「ena parten（{一方|いっぽう}の{当事者|とうじしゃ}）」のようによく{言|い}います。'})
fix('s.omyndig.1', explanation={
    'sv': 'Den som är omyndig får inte själv göra viktiga rättshandlingar, till exempel låna pengar eller skriva under ett avtal om att hyra en lägenhet. I Sverige är alla omyndiga tills de fyller 18 år. Det finns några undantag: den som har fyllt 16 år får till exempel själv bestämma över pengar som hen har fått genom sitt arbete.',
    'ja': '「omyndig」の{人|ひと}は、お{金|かね}を{借|か}りる、アパートを{借|か}りる{契約|けいやく}に{署名|しょめい}するといった{大切|たいせつ}な{法律行為|ほうりつこうい}を{一人|ひとり}ではできません。スウェーデンでは18{歳|さい}になるまで、だれもが{未成年|みせいねん}です。{例外|れいがい}もあり、たとえば16{歳|さい}{以上|いじょう}なら、{自分|じぶん}で{働|はたら}いて{得|え}たお{金|かね}は{自分|じぶん}で{使|つか}い{道|みち}を{決|き}められます。'})
fix('s.vårdnadshavare.1', defSv='Den som har det juridiska ansvaret för ett barn, oftast en förälder.',
    defJa='{子|こ}どもに{対|たい}して{法的|ほうてき}な{責任|せきにん}を{持|も}つ{人|ひと}。たいていは{親|おや}。')
fix('s.förmyndare.1', explanation={
    'sv': 'En förmyndare tar hand om ett barns ekonomi och skriver under avtal för barnet. Om föräldrarna är barnets vårdnadshavare, är de nästan alltid också förmyndare. Vårdnadshavaren bestämmer om barnets vardag, till exempel skola och vård, medan förmyndaren ansvarar för barnets pengar.',
    'ja': '「förmyndare（{後見人|こうけんにん}）」は、{子|こ}どものお{金|かね}を{管理|かんり}し、{子|こ}どもの{代|か}わりに{契約|けいやく}に{署名|しょめい}します。{親|おや}が{子|こ}どもの{親権者|しんけんしゃ}であれば、ほとんどの{場合|ばあい}{後見人|こうけんにん}も{親|おや}です。{親権者|しんけんしゃ}は{学校|がっこう}や{医療|いりょう}など{子|こ}どもの{生活|せいかつ}について{決|き}め、{後見人|こうけんにん}は{子|こ}どものお{金|かね}に{責任|せきにん}をもちます。'})
fix('s.stiftelse.1', examples=[
    {'sv': 'Stiftelsen ger pengar till forskning om sjukdomar.', 'ja': 'その{財団|ざいだん}は{病気|びょうき}の{研究|けんきゅう}にお{金|かね}を{出|だ}しています。'},
    {'sv': 'Hon bildade en stiftelse för att hjälpa barn i fattiga länder.', 'ja': '{彼女|かのじょ}は、{貧|まず}しい{国|くに}の{子|こ}どもを{助|たす}けるために{財団|ざいだん}をつくりました。'}])

reading = ('Att ha rätt och att få bestämma', [
 'Alla människor har rättskapacitet från den dag de föds. Det betyder att de kan ha rättigheter och skyldigheter. Ett nyfött barn kan alltså äga pengar. Men att man äger något betyder inte att man själv får bestämma över det.',
 'När man köper något, hyr en lägenhet eller skriver under ett avtal, gör man en rättshandling. De som är med i ett avtal kallas parter. Den som är under 18 år är omyndig och får oftast inte göra viktiga rättshandlingar på egen hand.',
 'För ett barn finns det därför två roller. Vårdnadshavaren har ansvaret för barnets vardag, till exempel skola och vård. Förmyndaren tar hand om barnets pengar och skriver under avtal för barnet. Oftast är föräldrarna både vårdnadshavare och förmyndare. De är alltså barnets företrädare: det som de gör för barnet gäller som om barnet hade gjort det.',
 'Även vuxna kan behöva hjälp, till exempel på grund av sjukdom eller hög ålder. Då kan en domstol utse en god man. Den person som får hjälp kallas huvudman. En huvudman är inte omyndig, utan får fortfarande bestämma själv.',
 'Också organisationer kan vara rättssubjekt. En stiftelse har pengar som ska användas till ett visst mål, till exempel forskning. Den har inga ägare och inga medlemmar, men den är ändå en juridisk person.'],
 [ch('q1', 'detail', 'När får en människa rättskapacitet?', ['Den dag hon föds', 'När hon fyller 16 år', 'När hon fyller 18 år', 'När hon får ett arbete'],
     'Alla människor har rättskapacitet från den dag de föds.', 'すべての{人|ひと}は、{生|う}まれた{日|ひ}から{権利能力|けんりのうりょく}を{持|も}っています。'),
  ch('q2', 'usage', 'Vad tar en förmyndare hand om?', ['Barnets pengar', 'Barnets skola', 'Barnets vård', 'Barnets vänner'],
     'Förmyndaren tar hand om barnets pengar och skriver under avtal för barnet.', '{後見人|こうけんにん}は{子|こ}どものお{金|かね}を{管理|かんり}し、{子|こ}どもの{代|か}わりに{契約|けいやく}に{署名|しょめい}します。'),
  tf('q3', 'inference', 'En vuxen som har en god man får inte längre bestämma något själv.', False,
     'En huvudman är inte omyndig, utan får fortfarande bestämma själv.', '{補佐人|ほさにん}がついている{本人|ほんにん}は{未成年|みせいねん}と{同|おな}じ{扱|あつか}いではなく、{今|いま}も{自分|じぶん}で{決|き}めることができます。'),
  tf('q4', 'detail', 'En stiftelse har inga ägare.', True,
     'Den har inga ägare och inga medlemmar, men den är ändå en juridisk person.', '{財団|ざいだん}には{所有者|しょゆうしゃ}も{会員|かいいん}もいませんが、{法人|ほうじん}です。'),
  ch('q5', 'inference', 'Varför kan ett nyfött barn äga pengar men inte själv använda dem?', ['Barnet har rättskapacitet men är omyndigt', 'Barnet är en juridisk person', 'Barnet har en god man', 'Barnet är en stiftelse'],
     'Men att man äger något betyder inte att man själv får bestämma över det.', '{何|なに}かを{持|も}っていても、それについて{自分|じぶん}で{決|き}められるとは{限|かぎ}りません。')])
conv = ('Ni pratar om vad barn och vuxna får bestämma själva.',
 ['Vid vilken ålder blir man myndig i Japan? Vad får man göra då?', 'Vad fick du bestämma själv när du var 16 år?',
  'Vad tycker du är bra och svårt med att ha en god man?', 'Vilken stiftelse skulle du vilja bilda, och vad skulle pengarna användas till?'])
gk(185, 'rattskapacitet-och-foretradare', 'Rättskapacitet och företrädare', '{権利能力|けんりのうりょく}と{代理人|だいりにん}',
   'Lär dig förklara vem som får göra rättshandlingar på egen hand, och vem som tar hand om barns och andras pengar och avtal enligt lagen.',
   '{誰|だれ}が{一人|ひとり}で{法律行為|ほうりつこうい}をできるのか、そして{子|こ}どもやほかの{人|ひと}のお{金|かね}や{契約|けいやく}を{法律|ほうりつ}の{上|うえ}で{誰|だれ}が{管理|かんり}するのかを{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['juridik', 'familj', 'lag'],
   factSources=[('Den som är under 18 år är omyndig och får i regel inte själv råda över sin egendom eller ingå avtal.', 'Föräldrabalken (1949:381) 9 kap. 1 § (riksdagen.se)', 'årligen'),
                ('Om det behövs kan tingsrätten besluta att anordna godmanskap för en vuxen; huvudmannen behåller sin rättshandlingsförmåga.', 'Föräldrabalken (1949:381) 11 kap. 4 § (riksdagen.se)', 'årligen')])
