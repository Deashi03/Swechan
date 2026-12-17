import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
reading = ('Att söka tillstånd', [
 'Många saker i samhället är tillståndspliktiga. Det betyder att man inte får göra dem utan tillstånd från en myndighet. Det gäller till exempel att sälja mat på torget, att sälja alkohol eller att ordna en stor fest på en gata. Den som gör något tillståndspliktigt utan tillstånd kan få böter.',
 'För att få ett tillstånd skickar man en ansökan. Ofta fyller man i en blankett, på papper eller på nätet. Ibland behöver man också skicka med ett intyg, till exempel från en arbetsgivare eller en läkare, som visar att det man skriver är sant. För många ansökningar måste man betala en ansökningsavgift. Man får oftast inte tillbaka den, inte ens om svaret blir nej.',
 'Ibland vill man slippa följa en viss regel. Då kan man söka dispens, alltså ett undantag i just det fallet. En butiksägare kan till exempel få dispens för att köra in på en gågata tidigt på morgonen. Regeln gäller ändå för alla andra.',
 'Juristerna skiljer mellan gynnande och betungande beslut. Ett gynnande beslut ger en person något bra, till exempel ett tillstånd. Ett betungande beslut ger en skyldighet eller tar något ifrån en, till exempel en avgift. Ett tillstånd kan också återkallas om man inte följer villkoren. Polisen kan till exempel återkalla ett tillstånd för en fest om arrangören bryter mot reglerna.',
 'Den som inte är nöjd med ett beslut kan överklaga det. För de flesta beslut från myndigheter är överklagandetiden tre veckor från den dag man fick beslutet. Det gäller även i vardagen. Den som vill hyra ut sin lägenhet behöver tillstånd för andrahandsuthyrning från hyresvärden. Om hyresvärden säger nej kan man vända sig till hyresnämnden.'],
 [ch('q1', 'detail', 'Hur lång är överklagandetiden för de flesta myndighetsbeslut?', ['Tre veckor', 'En vecka', 'Tre månader', 'Ett år'],
     'För de flesta beslut från myndigheter är överklagandetiden tre veckor från den dag man fick beslutet.', '{役所|やくしょ}の{決定|けってい}の{多|おお}くは、{受|う}け{取|と}った{日|ひ}から{三週間|さんしゅうかん}が{不服申立期間|ふふくもうしたてきかん}です。'),
  tf('q2', 'detail', 'Man får alltid tillbaka ansökningsavgiften om man får avslag.', False,
     'Man får oftast inte tillbaka den, inte ens om svaret blir nej.', '{却下|きゃっか}されても、{申請手数料|しんせいてすうりょう}はたいてい{返|かえ}ってきません。'),
  ch('q3', 'usage', 'En butiksägare får köra in på gågatan, fast det annars är förbjudet. Vad har han fått?', ['Dispens', 'Ett betungande beslut', 'En blankett', 'En överklagandetid'],
     'En butiksägare kan till exempel få dispens för att köra in på en gågata tidigt på morgonen.', 'ある{規則|きそく}に{従|したが}わなくてよいという{特別|とくべつ}な{許可|きょか}を「dispens」と{言|い}います。'),
  tf('q4', 'inference', 'Ett beslut om att någon måste betala en avgift är ett betungande beslut.', True,
     'Ett betungande beslut ger en skyldighet eller tar något ifrån en, till exempel en avgift.', '{不利益|ふりえき}な{決定|けってい}は、{手数料|てすうりょう}のように{義務|ぎむ}を{課|か}したり、{何|なに}かを{取|と}り{上|あ}げたりします。'),
  ch('q5', 'inference', 'Varför kan det vara bra att skicka med ett intyg?', ['Det visar att det man skriver är sant', 'Det gör ansökan gratis', 'Det förlänger överklagandetiden', 'Det ger alltid bifall'],
     'Ibland behöver man också skicka med ett intyg, till exempel från en arbetsgivare eller en läkare, som visar att det man skriver är sant.', '{証明書|しょうめいしょ}は、{書|か}いた{内容|ないよう}が{本当|ほんとう}であることを{示|しめ}します。')])
conv = ('Ni pratar om ansökningar och tillstånd.',
 ['Vilka tillstånd har du själv behövt söka, i Sverige eller i Japan?', 'Är det rätt att man måste betala en ansökningsavgift? Varför?',
  'När tycker du att någon ska kunna få dispens från en regel?', 'Är det enklare att fylla i blanketter på papper eller på nätet?'])
fd(227, 'ansokan-och-tillstand', 'Ansökan och tillstånd', '{申請|しんせい}と{許可|きょか}',
   'Lär dig förstå hur man söker ett tillstånd hos en myndighet, vad som händer med beslutet och vad du kan göra om du inte är nöjd.',
   '{役所|やくしょ}に{許可|きょか}を{申請|しんせい}する{方法|ほうほう}、{決定|けってい}がどうなるか、そして{納得|なっとく}できないときに{何|なに}ができるかを{理解|りかい}できるようになります。',
   'C1', reading, conv, tags=['samhälle', 'myndigheter'])
