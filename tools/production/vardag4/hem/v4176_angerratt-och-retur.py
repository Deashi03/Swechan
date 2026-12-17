import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v4 import *
reading = ('Skorna är för små', [
 'Mia har köpt ett par skor på nätet. När hon provar dem är de för små. Men det är ingen fara. Vid distansköp har man fjorton dagars ångerrätt i Sverige.',
 '”Om man ångrar sig kan man returnera skorna”, säger Aiko. ”Vi ska skicka tillbaka dem.”',
 'Först måste Mia anmäla retur på butikens hemsida. Hon fyller i ett returformulär och väljer returskäl: ”För liten”.',
 'Returetiketten ligger i paketet. Butiken har fri retur, så Mia behöver inte betala returfrakten. I en annan butik kostar det 59 kronor.',
 'Butiken vill att skorna ska vara oanvända och i nyskick. Mia lägger dem i originalförpackningen och tejpar ihop kartongen.',
 'En vecka senare får hon pengarna tillbaka. ”Nästa gång tittar jag i storleksguiden”, säger hon.'],
 [ch('q1', 'detail', 'Varför vill Mia skicka tillbaka skorna?', ['De är för små', 'De är trasiga', 'Hon gillar inte färgen', 'De kom för sent'],
     'När hon provar dem är de för små.', 'ミアが{履|は}いてみると、{靴|くつ}は{小|ちい}さすぎました。'),
  ch('q2', 'usage', 'Vad betyder ångerrätt?', ['Rätten att lämna tillbaka en vara som man har köpt på nätet', 'Rätten att få en vara gratis', 'Rätten att betala senare', 'Rätten att byta butik'],
     'Vid distansköp har man fjorton dagars ångerrätt i Sverige.', '「ångerrätt」は、ネットなどで{買|か}った{商品|しょうひん}を{返品|へんぴん}できる{権利|けんり}です。スウェーデンでは14{日間|にちかん}あります。'),
  tf('q3', 'detail', 'Mia måste betala returfrakten.', False,
     'Butiken har fri retur, så Mia behöver inte betala returfrakten.', 'この{店|みせ}は{返品|へんぴん}が{無料|むりょう}なので、ミアは{返送料|へんそうりょう}を{払|はら}わなくていいです。'),
  ch('q4', 'detail', 'Hur vill butiken att skorna ska vara?', ['Oanvända och i nyskick', 'Rena och torra', 'I en ny kartong', 'Med en rosett'],
     'Butiken vill att skorna ska vara oanvända och i nyskick.', '{店|みせ}は、{靴|くつ}が{未使用|みしよう}で{新品|しんぴん}{同様|どうよう}であることを{求|もと}めています。'),
  tf('q5', 'inference', 'Mia valde fel storlek.', True,
     '”Nästa gång tittar jag i storleksguiden”, säger hon.', '{次|つぎ}はサイズ{表|ひょう}を{見|み}ると{言|い}っているので、ミアはサイズを{間違|まちが}えたとわかります。')])
conv = ('Ni pratar om ångerrätt och retur: när ni har skickat tillbaka något, hur det går till och om det finns liknande regler i Japan.',
 ['Har du returnerat något som du köpt på nätet?', 'Väljer du butiker med fri retur?', 'Vad gör du med originalförpackningen?', 'Finns det ångerrätt vid nätköp i Japan?'])
v4(176, 'angerratt-och-retur', 'Ångerrätt och retur', 'クーリングオフと{返品|へんぴん}',
   'Lär dig hur ångerrätten fungerar när du handlar på nätet, och hur du skickar tillbaka en vara som du inte vill ha.',
   'ネットで{買|か}い{物|もの}をしたときのクーリングオフのしくみと、いらない{商品|しょうひん}を{返品|へんぴん}する{方法|ほうほう}がわかるようになります。',
   'B1', reading, conv, tags=['handel', 'internet'], factSources=[{'text': 'Vid distansköp, till exempel på nätet, har konsumenten 14 dagars ångerrätt.', 'source': 'Lag (2005:59) om distansavtal och avtal utanför affärslokaler, 2 kap. 10 §; Konsumentverket: ”Ångerrätt”', 'checked': '2026-12-02', 'recheck': 'årligen'}])
