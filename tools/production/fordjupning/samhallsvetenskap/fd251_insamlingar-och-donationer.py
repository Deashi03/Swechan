import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
reading = ('Att ge pengar till andra', [
 'Varje år ger svenskar stora summor pengar till olika organisationer. En del ger efter en katastrof, till exempel en jordbävning eller en stor brand. Då startar många organisationer insamlingar för katastrofhjälp, och det kommer ofta in mycket pengar på kort tid.',
 'En välgörenhetsorganisation lever på gåvor från privatpersoner och företag. Den som ger kallas givare. Särskilt viktiga är månadsgivarna, som ger en summa varje månad, oftast automatiskt från sitt bankkonto. Då vet organisationen hur mycket pengar som kommer in och kan planera sitt arbete.',
 'Det finns också andra sätt att ge. På gator och torg står människor med insamlingsbössor, som i dag ofta har en kod så att man kan betala med mobilen. Större summor kallas ofta en donation, till exempel när ett företag ger pengar till forskning. Vissa väljer att testamentera en del av sina pengar till en organisation. I Sverige har barn alltid rätt till en del av arvet, men resten kan man testamentera fritt.',
 'Den som ger tillräckligt mycket under ett år till en organisation som Skatteverket har godkänt kan få skattereduktion, alltså betala lite mindre skatt. Innan man ger pengar är det klokt att kontrollera organisationen, till exempel om den har ett 90-konto. Det betyder att någon granskar hur pengarna används.',
 'Men det handlar inte bara om stora organisationer. Mycket sker i lokalsamhället, där människor bor. Grannar kan till exempel starta grannsamverkan tillsammans med polisen och titta efter varandras hus när någon är bortrest. På många orter samlar föreningar in pengar till en ny lekplats eller till att rädda en gammal kyrka. Det visar att man inte behöver vara rik för att göra skillnad.'],
 [ch('q1', 'detail', 'Varför är månadsgivare viktiga för organisationerna?', ['De kan planera sitt arbete', 'De får skattereduktion', 'De slipper insamlingsbössor', 'De får mer katastrofhjälp'],
     'Då vet organisationen hur mycket pengar som kommer in och kan planera sitt arbete.', '{毎月|まいつき}の{寄付|きふ}があると、{団体|だんたい}は{入|はい}ってくるお{金|かね}がわかり、{活動|かつどう}を{計画|けいかく}できます。'),
  tf('q2', 'detail', 'Man kan testamentera alla sina pengar fritt, även om man har barn.', False,
     'I Sverige har barn alltid rätt till en del av arvet, men resten kan man testamentera fritt.', 'スウェーデンでは、{子|こ}どもはいつも{遺産|いさん}の{一部|いちぶ}を{受|う}け{取|と}る{権利|けんり}があります。'),
  ch('q3', 'usage', 'Grannarna lovar att titta efter varandras hus och ringa polisen om något verkar konstigt. Vad kallas det?', ['Grannsamverkan', 'Katastrofhjälp', 'Skattereduktion', 'Donation'],
     'Grannar kan till exempel starta grannsamverkan tillsammans med polisen och titta efter varandras hus när någon är bortrest.', '{近所|きんじょ}どうしで{家|いえ}に{目|め}を{配|くば}り{合|あ}うことを「grannsamverkan」と{言|い}います。'),
  tf('q4', 'inference', 'Ett 90-konto kan hjälpa en givare att lita på en organisation.', True,
     'Det betyder att någon granskar hur pengarna används.', '90{口座|こうざ}があれば、お{金|かね}の{使|つか}い{方|かた}が{確認|かくにん}されていることがわかります。'),
  ch('q5', 'inference', 'Vad vill den sista meningen i texten säga?', ['Även små gåvor och lokalt arbete betyder något', 'Bara rika kan hjälpa andra', 'Man ska bara ge till stora organisationer', 'Lokalsamhället behöver inga pengar'],
     'Det visar att man inte behöver vara rik för att göra skillnad.', 'お{金持|かねも}ちでなくても、{変化|へんか}をもたらすことができるということです。')])
conv = ('Ni pratar om att ge pengar och om att hjälpa till där man bor.',
 ['Brukar du ge pengar till någon organisation? Varför eller varför inte?', 'Vad gör du om någon med en insamlingsbössa frågar dig om pengar?',
  'Hur ger man pengar till andra i Japan, till exempel efter en katastrof?', 'Vad skulle du vilja göra för lokalsamhället där du bor?'])
fd(251, 'insamlingar-och-donationer', 'Insamlingar och donationer', '{募金|ぼきん}と{寄付|きふ}',
   'Lär dig tala om olika sätt att ge pengar till andra och förstå hur insamlingar och lokalt engagemang fungerar i Sverige.',
   '{他|ほか}の{人|ひと}のためにお{金|かね}を{出|だ}すさまざまな{方法|ほうほう}について{話|はな}し、スウェーデンでの{募金|ぼきん}や{地域|ちいき}の{活動|かつどう}の{仕組|しく}みを{理解|りかい}できるようになります。',
   'B2', reading, conv, tags=['samhälle', 'föreningsliv'])
