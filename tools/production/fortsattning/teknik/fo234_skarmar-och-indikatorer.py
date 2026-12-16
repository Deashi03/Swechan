import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fo import *
fix('s.elavfall.1', examples=[{'sv': 'Elavfall får man inte slänga bland vanliga sopor.', 'ja': '{電気|でんき}ごみは、ふつうのごみといっしょに{捨|す}ててはいけません。'}])
reading = ('Apparater som visar hur de mår', [
 'De flesta apparater berättar för oss hur de mår, med lampor, siffror och små bilder. Om man förstår dem, kan man ofta lösa ett problem själv.',
 'Den vanligaste är kontrollampan. Den visar att apparaten är på, till exempel en grön lampa på kaffebryggaren. När lampan är tänd har apparaten ström. När den är släckt är apparaten av, eller så har något gått fel.',
 'En varningslampa betyder något annat. Den lyser när något är fel eller farligt, särskilt i en bil. En gul varningslampa betyder oftast att man snart ska kontrollera något, medan en röd betyder att man bör stanna.',
 'Många apparater har också en display, en liten skärm som visar siffror, text eller symboler. På mobilen visar en batteriindikator hur mycket ström som finns kvar, och olika ikoner visar till exempel om man har nät. För att man ska kunna se displayen i mörkret har den ofta bakgrundsbelysning. Den drar en del ström, så man kan stänga av den för att spara batteri.',
 'Om en display plötsligt blir svart, kan det bero på att ett kontaktdon inne i apparaten har lossnat. Ibland går det att laga, men ofta är apparaten för gammal. Då blir den elavfall, och det får man inte slänga bland vanliga sopor.'],
 [ch('q1', 'detail', 'Vad betyder det oftast när en kontrollampa är tänd?', ['Apparaten har ström', 'Apparaten är trasig', 'Batteriet är slut', 'Man ska stanna bilen'],
     'När lampan är tänd har apparaten ström.', '{表示灯|ひょうじとう}がついていれば、{機器|きき}に{電気|でんき}が{来|き}ています。'),
  tf('q2', 'detail', 'En röd varningslampa i bilen betyder att man bör stanna.', True,
     'En gul varningslampa betyder oftast att man snart ska kontrollera något, medan en röd betyder att man bör stanna.', '{赤|あか}い{警告|けいこく}{灯|とう}は、{車|くるま}を{止|と}めたほうがよいという{意味|いみ}です。'),
  ch('q3', 'usage', 'Vad visar hur mycket ström som finns kvar i mobilen?', ['Batteriindikatorn', 'Kontrollampan', 'Bakgrundsbelysningen', 'Kontaktdonet'],
     'På mobilen visar en batteriindikator hur mycket ström som finns kvar, och olika ikoner visar till exempel om man har nät.', '{電池残量表示|でんちざんりょうひょうじ}が、{残|のこ}りの{電気|でんき}の{量|りょう}を{示|しめ}します。'),
  tf('q4', 'inference', 'Batteriet räcker längre om man stänger av bakgrundsbelysningen.', True,
     'Den drar en del ström, så man kan stänga av den för att spara batteri.', 'バックライトは{電気|でんき}を{使|つか}うので、{消|け}すと{電池|でんち}が{長|なが}く{持|も}ちます。'),
  ch('q5', 'inference', 'Varför kan en display bli svart, enligt texten?', ['Ett kontaktdon kan ha lossnat', 'Kontrollampan är tänd', 'Batteriindikatorn är för stor', 'Apparaten har för många ikoner'],
     'Om en display plötsligt blir svart, kan det bero på att ett kontaktdon inne i apparaten har lossnat.', '{中|なか}のコネクターが{外|はず}れると、{画面|がめん}が{真|ま}っ{暗|くら}になることがあります。')])
conv = ('Ni pratar om lampor och skärmar på apparater ni använder.',
 ['Vilka kontrollampor och varningslampor har du hemma eller i bilen?', 'Vad gör du när en okänd lampa börjar lysa på en apparat?',
  'Hur ofta tittar du på batteriindikatorn i mobilen?', 'Vad gör du med gamla apparater som inte fungerar längre?'])
fo(234, 'skarmar-och-indikatorer', 'Skärmar och indikatorer', '{画面|がめん}とインジケーター',
   'Lär dig förstå och förklara vad lampor, displayer och symboler på apparater betyder, och vad man kan göra när något visar fel.',
   '{機器|きき}のランプ、ディスプレイ、{記号|きごう}が{何|なに}を{意味|いみ}するかを{理解|りかい}して{説明|せつめい}し、{何|なに}かがおかしいときにどうすればよいかがわかるようになります。',
   'B1', reading, conv, tags=['teknik', 'elektronik'])
