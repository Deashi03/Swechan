import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v4 import *
fix('s.syntettvätt.1', explanation={
    'sv': 'Syntettvätt är kläder av konstgjort material, till exempel träningskläder, eller ett program på maskinen för dem. Det programmet är svalare och snurrar mindre, så att kläderna inte blir skrynkliga.',
    'ja': '「syntettvätt」は、スポーツウェアなど{人工|じんこう}の{素材|そざい}でできた{服|ふく}、またはそのための{洗濯|せんたく}コースです。そのコースは{温度|おんど}が{低|ひく}く、{回転|かいてん}も{少|すく}ないので、しわになりにくいです。'})
reading = ('Hemma igen', [
 'Yuki har varit i Japan i tre veckor och flyger hem till Umeå. Innan planet lyfter sätter hon mobilen på flygläge. Resan är lång, och hon sover bara lite.',
 'Hemma är det mitt på dagen, men Yuki är jättetrött. Hon har jetlag och vill bara sova. – Gå inte och lägg dig nu, säger hennes sambo Lars. Då sover du dåligt i natt. Gör något i stället.',
 'Yuki bestämmer sig för att tvätta. Väskan är full av kläder. Hon sorterar dem i mörk tvätt och ljus tvätt. Handdukarna och lakanen blir bomullstvätt på sextio grader. Träningskläderna lägger hon i en egen hög med syntettvätt.',
 'I väskan ligger också en nyköpt röd tröja från Tokyo. Hon är rädd att den ska färga av sig på de andra kläderna. På lappen står det inte om den är färgäkta.',
 'Lars har en idé. Han hämtar en färgfångare och lägger den i maskinen. När tvätten är klar är duken röd, men alla andra kläder har kvar sin färg. – Perfekt, säger Yuki. Nu kan jag sova.'],
 [ch('q1', 'detail', 'Vad gör Yuki med mobilen innan planet lyfter?', ['Hon sätter den på flygläge.', 'Hon stänger av den helt.', 'Hon ringer Lars.', 'Hon lägger den i väskan.'],
     'Innan planet lyfter sätter hon mobilen på flygläge.', '{飛行機|ひこうき}が{離陸|りりく}する{前|まえ}に、{携帯|けいたい}を{機内|きない}モードにします。'),
  ch('q2', 'inference', 'Varför vill Lars att Yuki ska vänta med att sova?', ['Annars sover hon dåligt på natten.', 'De ska äta middag.', 'Hon måste tvätta i dag.', 'Det kommer gäster.'],
     'Då sover du dåligt i natt.', '{昼間|ひるま}に{寝|ね}ると、{夜|よる}によく{眠|ねむ}れなくなるからです。'),
  tf('q3', 'detail', 'Yuki tvättar träningskläderna tillsammans med handdukarna.', False,
     'Träningskläderna lägger hon i en egen hög med syntettvätt.', 'スポーツウェアは{化繊|かせん}の{洗濯物|せんたくもの}として{別|べつ}にします。'),
  ch('q4', 'usage', 'Vad betyder det att en tröja färgar av sig?', ['Den släpper färg på andra kläder.', 'Den blir mindre.', 'Den blir skrynklig.', 'Den får hål.'],
     'Hon är rädd att den ska färga av sig på de andra kläderna.', '「färga av sig」は、{洗濯|せんたく}で{色|いろ}が{出|で}て{他|ほか}の{服|ふく}に{移|うつ}ることです。'),
  tf('q5', 'inference', 'Färgfångaren tog upp den röda färgen i vattnet.', True,
     'När tvätten är klar är duken röd, men alla andra kläder har kvar sin färg.', 'シートが{赤|あか}くなり、{他|ほか}の{服|ふく}は{色|いろ}が{変|か}わらなかったので、{色|いろ}を{吸|す}い{取|と}ったことが{分|わ}かります。')])
conv = ('Ni pratar om långa resor och om tvätt.',
 ['Har du haft jetlag? Vad gjorde du?', 'Vad gör du under en lång flygresa?',
  'Hur sorterar du tvätten hemma?', 'Har du varit med om att en tröja färgade av sig?'])
v4(71, 'jetlag-och-tvatt-efter-resan', 'Jetlag och tvätt efter resan', '{時差|じさ}ぼけと{旅|たび}の{後|あと}の{洗濯|せんたく}',
   'Lär dig berätta om en lång flygresa och om hur du sorterar tvätten så att färgerna inte förstörs.',
   '{長|なが}い{飛行機|ひこうき}の{旅|たび}について{話|はな}し、{色|いろ}が{移|うつ}らないように{洗濯物|せんたくもの}を{分|わ}ける{方法|ほうほう}を{説明|せつめい}できるようになります。',
   'B1', reading, conv, tags=['vardag', 'tvätt', 'resa'])
