import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v3 import *
reading = ('Johan bjuder på middag', [
 'Johan har bjudit sina föräldrar och sin vän Elin på middag. Han vill göra köttbullar, potatis och två såser: gräddsås och brunsås.',
 'Elin har celiaki och kan inte äta något med gluten. Därför gör Johan köttbullarna med glutenfritt ströbröd, och han tänker noga på såserna.',
 'Johans pappa är överkänslig mot mjölk. Han får ont i magen av grädde, så han tar brunsås i stället för gräddsås. Brunsåsen gör Johan med vatten och buljong.',
 'Till maten blir det också en stor grönsallad. Johan läser på flaskan med dressing: ”Kan innehålla spår av vete.” – Den tar vi inte, säger han och gör en egen dressing av olja och citron.',
 'Efter maten är det dags för fika. Johan har köpt en liten tårta med grön marsipan till sina föräldrar, och till Elin har han glutenfria kakor.',
 '– Vill någon ha kaffe? frågar han. – Gärna en latte, säger mamma. – Tack för att du bjuder på allt det här, säger Elin.'],
 [ch('q1', 'detail', 'Vilka såser gör Johan?', ['Gräddsås och brunsås', 'Bara gräddsås', 'Dressing och brunsås', 'Ingen sås'],
     'Han vill göra köttbullar, potatis och två såser: gräddsås och brunsås.', 'ヨハンはクリームソースとブラウンソースの{二|ふた}つを{作|つく}ります。'),
  ch('q2', 'usage', 'Vad betyder det att Elin har celiaki?', ['Hon blir sjuk av gluten.', 'Hon tycker inte om kött.', 'Hon är allergisk mot nötter.', 'Hon dricker inte kaffe.'],
     'Elin har celiaki och kan inte äta något med gluten.', '「celiaki」はグルテンで{体|からだ}を{壊|こわ}す{病気|びょうき}なので、エリンはグルテンの{入|はい}ったものを{食|た}べられません。'),
  tf('q3', 'detail', 'Johans pappa tar gräddsås.', False,
     'Han får ont i magen av grädde, så han tar brunsås i stället för gräddsås.', 'お{父|とう}さんは{生|なま}クリームでおなかが{痛|いた}くなるので、ブラウンソースにします。'),
  tf('q4', 'inference', 'Dressingen på flaskan kan vara farlig för Elin.', True,
     '”Kan innehålla spår av vete.”', 'ドレッシングに{小麦|こむぎ}が{微量|びりょう}{入|はい}っているかもしれないので、セリアック{病|びょう}のエリンには{危|あぶ}ないかもしれません。'),
  ch('q5', 'detail', 'Vad vill Johans mamma dricka?', ['En latte', 'Te', 'Vatten', 'Juice'],
     '– Gärna en latte, säger mamma.', 'お{母|かあ}さんはカフェラテを{飲|の}みたいと{言|い}います。')])
conv = ('Ni pratar om att ha gäster på middag och fika: vad man bjuder på, såser och tillbehör, och hur man tänker på dem som inte tål allt.',
 ['Vad brukar du bjuda på när du har gäster?', 'Har du ätit köttbullar med gräddsås eller brunsås?', 'Vad gör du om en gäst är överkänslig mot något?', 'Vad dricker du helst till fikat?'])
v3(86, 'middag-och-fika-for-gaster', 'Middag och fika för gäster', 'お{客|きゃく}さんとの{夕食|ゆうしょく}とフィーカ',
   'Lär dig prata om att bjuda gäster på mat och fika, välja såser och tillbehör och tänka på den som inte tål gluten eller mjölk.',
   'お{客|きゃく}さんに{料理|りょうり}やフィーカをごちそうすること、ソースやつけ{合|あ}わせを{選|えら}ぶこと、グルテンや{牛乳|ぎゅうにゅう}が{合|あ}わない{人|ひと}に{気|き}を{配|くば}ることについて{話|はな}せるようになります。',
   'B1', reading, conv, tags=['mat'])
