import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v4 import *
reading = ('När har de öppet?', [
 'Det är mellandagarna, och Jonas vill byta en jacka som han fick i julklapp. Han tittar på butikens öppettider på nätet. På vardagar har de öppet 10–19, och på torsdagar har de kvällsöppet till 21.',
 'Butiken har också söndagsöppet, men den håller öppet bara mellan tolv och fyra på söndagar. Jonas bestämmer sig för att gå dit på måndag förmiddag. Han ska också till banken, som har lunchstängt mellan tolv och ett.',
 'På måndag morgon tar Jonas med sig ett brev till sin mormor. Han lägger det i den gula postlådan utanför köpcentrumet och går in.',
 'Men på butikens dörr står det: ”Stängt i dag på grund av inventering. Välkommen åter i morgon!” Jonas suckar. Personalen sitter alltså och räknar varor hela dagen.',
 'På tisdag kväll går han dit igen, men han är sen. När han kommer fram säger en försäljare vänligt: – Tyvärr, det är stängningsdags. Kom gärna tillbaka på torsdag, då har vi öppet längre.'],
 [ch('q1', 'detail', 'När har butiken kvällsöppet?', ['På torsdagar', 'På söndagar', 'På måndagar', 'Varje dag'],
     'På vardagar har de öppet 10–19, och på torsdagar har de kvällsöppet till 21.', '{木曜日|もくようび}は{夜|よる}9{時|じ}まで{営業|えいぎょう}しています。'),
  tf('q2', 'detail', 'Banken har stängt en stund mitt på dagen.', True,
     'Han ska också till banken, som har lunchstängt mellan tolv och ett.', '{銀行|ぎんこう}は12{時|じ}から1{時|じ}まで{昼休|ひるやす}みで{閉|し}まっています。'),
  ch('q3', 'usage', 'Var lägger man ett brev som man vill skicka?', ['I en postlåda på gatan', 'I butikens kassa', 'På bankens disk', 'Under dörren'],
     'Han lägger det i den gula postlådan utanför köpcentrumet och går in.', '{送|おく}る{手紙|てがみ}は{道|みち}にあるポスト（postlåda）に{入|い}れます。'),
  ch('q4', 'detail', 'Varför är butiken stängd på måndag?', ['Personalen räknar alla varor.', 'Det är lunch.', 'Det är en helgdag.', 'Personalen är sjuk.'],
     '”Stängt i dag på grund av inventering. Välkommen åter i morgon!”', '{棚卸|たなおろ}しのため、スタッフが{一日中|いちにちじゅう}{商品|しょうひん}を{数|かぞ}えています。'),
  tf('q5', 'inference', 'Jonas får byta jackan på tisdag.', False,
     '– Tyvärr, det är stängningsdags.', 'もう{閉店|へいてん}{時間|じかん}だったので、{火曜日|かようび}にはジャケットを{交換|こうかん}できませんでした。')])
conv = ('Ni pratar om öppettider i affärer och på kontor.',
 ['När brukar du handla: på vardagar eller på helgen?', 'Har affärerna där du bor kvällsöppet och söndagsöppet?',
  'Vad gör du i mellandagarna?', 'Hur skiljer sig öppettiderna i Sverige och i Japan?'])
v4(8, 'oppettider-och-kundservice', 'Öppettider och kundservice', '{営業|えいぎょう}{時間|じかん}とカスタマーサービス',
   'Lär dig läsa och fråga om öppettider och förstå skyltar om när en butik eller ett kontor är stängt.',
   '{営業|えいぎょう}{時間|じかん}を{読|よ}んだり{尋|たず}ねたりし、{店|みせ}や{事務所|じむしょ}が{閉|し}まっている{時|とき}の{表示|ひょうじ}が{分|わ}かるようになります。',
   'B1', reading, conv, tags=['vardag', 'butik', 'tid'])
