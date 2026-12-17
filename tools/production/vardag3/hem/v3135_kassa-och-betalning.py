import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v3 import *

reading = ('Lördag i affären och räkningar på söndag', [
 'På lördagen handlar Anna och Kenji mat för hela veckan. Vid ingången tar Anna en handskanner. – Med självscanning går det fortare, säger hon. Hon scannar varorna medan hon lägger dem i kassen.',
 'Kenji vill hellre handla på det vanliga sättet. Han har bara tre saker, så han går till snabbkassan. Där lägger han varorna på kassabandet och lägger en varuavdelare efter dem, så att kassören ser var hans varor slutar.',
 'När han ska betala fungerar inte kortterminalen. – Förlåt, det tar en minut, säger kassören. Till slut går det, och Kenji får sitt kvitto.',
 'På söndagen sitter Anna vid datorn och betalar räkningar. Det mesta kommer som e-faktura direkt till banken. Hon kontrollerar beloppet och trycker på Betala.',
 'Men en räkning från tandläkaren har kommit som pappersfaktura med posten. Anna skriver in numret och beloppet själv och betalar in pengarna på tandläkarens konto. – Jag ska be dem skicka e-faktura nästa gång, säger hon. Det är mycket lättare.'],
 [ch('q1', 'detail', 'Vad tar Anna vid ingången?', ['En handskanner', 'En varuavdelare', 'Ett kvitto', 'En pappersfaktura'],
     'Vid ingången tar Anna en handskanner.', 'アンナは{入|い}り{口|ぐち}でハンドスキャナーを{取|と}ります。'),
  ch('q2', 'inference', 'Varför går Kenji till snabbkassan?', ['Han har bara tre saker.', 'Han vill använda självscanning.', 'De andra kassorna är stängda.', 'Han vill betala med kontanter.'],
     'Han har bara tre saker, så han går till snabbkassan.', '{商品|しょうひん}が3つだけなので、{少量|しょうりょう}{専用|せんよう}レジに{行|い}きます。'),
  ch('q3', 'usage', 'Vad är en varuavdelare till för?', ['Att visa var ens varor slutar på kassabandet', 'Att scanna varorna', 'Att betala med kort', 'Att bära varorna hem'],
     'Där lägger han varorna på kassabandet och lägger en varuavdelare efter dem, så att kassören ser var hans varor slutar.', '{仕切|しき}り{棒|ぼう}は、{自分|じぶん}の{商品|しょうひん}がどこで{終|お}わるかを{示|しめ}すためのものです。'),
  tf('q4', 'detail', 'Räkningen från tandläkaren kommer som e-faktura.', False,
     'Men en räkning från tandläkaren har kommit som pappersfaktura med posten.', '{歯医者|はいしゃ}の{請求書|せいきゅうしょ}は{紙|かみ}で{郵便|ゆうびん}で{届|とど}きました。'),
  tf('q5', 'inference', 'Anna tycker att e-faktura är bättre än pappersfaktura.', True,
     'Det är mycket lättare.', 'アンナは{電子|でんし}{請求書|せいきゅうしょ}のほうがずっと{楽|らく}だと{言|い}っています。')])
conv = ('Ni pratar om att handla och betala.',
 ['Använder du självscanning när du handlar? Varför eller varför inte?', 'Hur betalar du oftast i affären?', 'Får du räkningar som e-faktura eller på papper?', 'Hur betalar man räkningar i Japan? Jämför med Sverige.'])
v3(135, 'kassa-och-betalning', 'Kassa och betalning', 'レジと{支払|しはら}い',
   'Lär dig betala i en svensk mataffär, använda självscanning och snabbkassa, och betala räkningar som kommer på nätet eller med posten.',
   'スウェーデンのスーパーで{支払|しはら}いをし、セルフスキャンや{少量|しょうりょう}{専用|せんよう}レジを{使|つか}い、ネットや{郵便|ゆうびん}で{届|とど}く{請求書|せいきゅうしょ}を{支払|しはら}えるようになります。',
   'B1', reading, conv, tags=['vardag', 'handla', 'betalning'])
