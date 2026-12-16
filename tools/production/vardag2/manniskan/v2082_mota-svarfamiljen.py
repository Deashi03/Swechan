import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v2 import *

reading = ('Första mötet med svärfamiljen', [
 'Mia frågar en kväll hur mamma och pappa träffades. Aiko skrattar och berättar om den första gången hon skulle träffa föräldrarna till Erik. Det var för femton år sedan, i ett hus utanför Västerås.',
 '– Jag var mycket nervös, säger Aiko. Jag visste inte om jag skulle ta av mig skorna eller ge dem en present. Men Eriks föräldrar välkomnade mig med en stor kram. Svärmor hade bakat en kaka, och svärfar visade mig sin trädgård.',
 'Senare berättade Eriks mamma att hon först hade varit lite orolig. – Erik är ingen svärmorsdröm, sa hon och skrattade. Han är för stökig. Men du är perfekt för honom.',
 'Två år senare gifte sig Aiko och Erik. Nu fick Aiko bli en del av Eriks familj. För Eriks föräldrar är Aiko deras svärdotter, och Erik är svärson till Aikos föräldrar i Osaka.',
 '– Är det svårt att ha en svärfamilj i ett annat land? frågar Mia. – Lite, säger Aiko. Men mina svärföräldrar har alltid varit snälla mot mig. Och mina föräldrar tycker mycket om Erik, fast de bara kan prata engelska med honom.',
 ], [
  ch('q1', 'detail', 'Var bodde Eriks föräldrar?', ['Utanför Västerås', 'I Osaka', 'I Stockholm', 'I Malmö'],
     'Det var för femton år sedan, i ett hus utanför Västerås.', 'エリックの{両親|りょうしん}はヴェステロースの{近|ちか}くの{家|いえ}に{住|す}んでいました。'),
  ch('q2', 'detail', 'Hur tog Eriks föräldrar emot Aiko?', ['Med en stor kram', 'Med ett långt tal', 'Med en present', 'Med en middag på restaurang'],
     'Men Eriks föräldrar välkomnade mig med en stor kram.', 'エリックの{両親|りょうしん}は{大|おお}きなハグでアイコを{迎|むか}えました。'),
  ch('q3', 'usage', 'Vad menar Eriks mamma med att Erik ”är ingen svärmorsdröm”?', ['Han är inte en perfekt person att gifta sig med.', 'Han tycker inte om sin mamma.', 'Han drömmer mycket på natten.', 'Han vill inte gifta sig.'],
     '– Erik är ingen svärmorsdröm, sa hon och skrattade.', 'エリックのお{母|かあ}さんは{冗談|じょうだん}で、エリックは{親|おや}が{喜|よろこ}ぶ{理想|りそう}の{結婚相手|けっこんあいて}ではないと{言|い}っています。'),
  tf('q4', 'detail', 'Erik är svärson till Aikos föräldrar.', True,
     'För Eriks föräldrar är Aiko deras svärdotter, och Erik är svärson till Aikos föräldrar i Osaka.', 'エリックは、{大阪|おおさか}にいるアイコの{両親|りょうしん}の{義理|ぎり}の{息子|むすこ}です。'),
  tf('q5', 'inference', 'Aikos föräldrar och Erik pratar japanska med varandra.', False,
     'Och mina föräldrar tycker mycket om Erik, fast de bara kan prata engelska med honom.', 'アイコの{両親|りょうしん}とエリックは{英語|えいご}でしか{話|はな}せません。'),
 ])
conv = ('Ni pratar om att träffa en partners familj.',
 ['Hur kändes det första gången du träffade en partners föräldrar, eller hur tror du att det skulle kännas?', 'Vad tar man med sig när man hälsar på en svärfamilj i Japan och i Sverige?', 'Vad gör en person till en svärmorsdröm, tycker du?', 'Hur kan man göra det lättare för en ny person att bli en del av familjen?'])
v2(82, 'mota-svarfamiljen', 'Möta svärfamiljen', '{義理|ぎり}の{家族|かぞく}に{会|あ}う',
   'Lär dig berätta om din partners familj, vad familjemedlemmarna kallas och hur det är att träffa dem första gången.',
   'パートナーの{家族|かぞく}について{話|はな}し、それぞれの{呼|よ}び{方|かた}や、{初|はじ}めて{会|あ}うときの{様子|ようす}を{説明|せつめい}できるようになります。',
   'B1', reading, conv, tags=['vardag', 'familj', 'äktenskap'])
