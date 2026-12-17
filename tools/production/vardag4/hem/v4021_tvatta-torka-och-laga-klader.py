import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v4 import *
reading = ('En lördag med tvätt', [
 'Ida har fått tid i tvättstugan på lördag förmiddag. Förra gången blev det en misslyckad tvätt: en röd strumpa låg bland de vita kläderna, och allt blev rosa. Den här gången sorterar hon noga.',
 'Hon kommer ihåg att vända ut och in på jeansen, så att färgen håller längre. Sin finaste bh lägger hon i en tvättpåse. På lappen i ylletröjan står det ”Tål ej maskintvätt”, så den tvättar hon för hand i ett handfat.',
 'När tvätten är klar hänger hon skjortorna på galgar. Om man hängtorkar dem blir de mindre skrynkliga. Ylletröjan får inte hänga, för då blir den längre. Hon plantorkar den på en handduk på bordet.',
 'På eftermiddagen stryker hon en skjorta. Den är för torr, så hon tar lite vatten på den med en vattenspray. Då ser hon att en knapp sitter löst.',
 'Ida tar fram nål och tråd. Hon klipper av den gamla tråden och fäster knappen med några stygn. Det blir en enkel handsöm, men den håller. – Nu är allt klart för veckan, tänker hon nöjd.'],
 [ch('q1', 'detail', 'Vad hände förra gången Ida tvättade?', ['De vita kläderna blev rosa.', 'Tröjan blev längre.', 'En knapp gick sönder.', 'Hon kom för sent till tvättstugan.'],
     'Förra gången blev det en misslyckad tvätt: en röd strumpa låg bland de vita kläderna, och allt blev rosa.', '{赤|あか}い{靴下|くつした}が{白|しろ}い{服|ふく}に{混|ま}ざっていて、{全部|ぜんぶ}ピンクになってしまいました。'),
  ch('q2', 'usage', 'Vad betyder ”Tål ej maskintvätt”?', ['Man ska inte tvätta plagget i maskin.', 'Man ska tvätta plagget i maskin.', 'Man ska inte stryka plagget.', 'Man ska tvätta plagget varmt.'],
     'På lappen i ylletröjan står det ”Tål ej maskintvätt”, så den tvättar hon för hand i ett handfat.', '「tål ej」は「〜{不可|ふか}」という{意味|いみ}なので、{洗濯機|せんたくき}で{洗|あら}ってはいけません。'),
  tf('q3', 'detail', 'Ida hänger ylletröjan på en galge.', False,
     'Hon plantorkar den på en handduk på bordet.', 'セーターはつるすと{伸|の}びるので、タオルの{上|うえ}で{平干|ひらぼ}しします。'),
  tf('q4', 'inference', 'Skjortan är lättare att stryka när den är lite fuktig.', True,
     'Den är för torr, så hon tar lite vatten på den med en vattenspray.', 'シャツが{乾|かわ}きすぎているので、{霧吹|きりふ}きで{少|すこ}し{湿|しめ}らせてからアイロンをかけます。'),
  ch('q5', 'detail', 'Hur får Ida knappen att sitta fast?', ['Hon syr den för hand.', 'Hon använder en symaskin.', 'Hon lämnar den till en affär.', 'Hon köper en ny skjorta.'],
     'Det blir en enkel handsöm, men den håller.', '{針|はり}と{糸|いと}で、{手|て}で{縫|ぬ}ってボタンを{留|と}めます。')])
conv = ('Ni pratar om tvätt och om att laga kläder.',
 ['Hur tvättar du kläder som inte tål maskintvätt?', 'Hängtorkar du tvätten eller använder du en torktumlare?',
  'Har du någon gång haft en misslyckad tvätt? Vad hände?', 'Kan du sy i en knapp? Vem lärde dig det?'])
v4(21, 'tvatta-torka-och-laga-klader', 'Tvätta, torka och laga kläder', '{服|ふく}を{洗|あら}い、{干|ほ}し、{直|なお}す',
   'Lär dig förstå tvättråd, välja rätt sätt att torka ett plagg och berätta hur du lagar en lös knapp.',
   '{洗濯表示|せんたくひょうじ}を{理解|りかい}し、{服|ふく}に{合|あ}った{干|ほ}し{方|かた}を{選|えら}び、とれかけたボタンの{直|なお}し{方|かた}を{説明|せつめい}できるようになります。',
   'B1', reading, conv, tags=['vardag', 'tvätt', 'kläder'])
