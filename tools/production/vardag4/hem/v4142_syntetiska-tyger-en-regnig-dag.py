import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v4 import *
fix('s.akryl.1', explanation={'sv': 'Akryl är ett syntetiskt material som liknar ull. Det är billigare och lättare att tvätta än ull, men det värmer inte lika bra och kan bli noppigt.',
    'ja': '「akryl」はウールに{似|に}た{合成素材|ごうせいそざい}です。ウールより{安|やす}くて{洗|あら}いやすいですが、ウールほど{暖|あたた}かくなく、{毛玉|けだま}ができやすいです。'})
fix('s.elastan.1', explanation={'sv': 'Elastan är ett syntetiskt material som man kan dra mycket i och som sedan går tillbaka, ungefär som ett gummiband. Man blandar in lite elastan i jeans och träningskläder, så att de är sköna att röra sig i.',
    'ja': '「elastan」は、よく{伸|の}びて、ゴムのように{元|もと}に{戻|もど}る{合成素材|ごうせいそざい}です。ジーンズやトレーニングウェアに{少|すこ}し{混|ま}ぜると、{動|うご}きやすくなります。'})
reading = ('En regnig lördag', [
 'Det regnar, och Mia och Leo ska till badhuset med Aiko. Leo letar efter sina badbyxor. De är av polyester och elastan, så de torkar snabbt. Mias jeans har också lite elastan, så de är sköna att röra sig i.',
 'Mia tar på sig en tröja av polyester och en mössa av akryl. – Är det ull? frågar Leo. – Nej, akryl liknar ull, men det är ett syntetiskt material, säger Aiko.',
 'Aiko själv har en mjuk klänning av viskos. – Viskos gör man av trä, inte av olja, förklarar hon. Mias nya regnjacka är gjord av gamla petflaskor. – Den är mer miljövänlig, säger Mia stolt.',
 'Innan de går har Erik skokräm på sina kängor, för han ska till jobbet. Sedan går de ut, och alla fäller upp sina paraplyer.',
 'Leo fäller ihop sitt paraply på bussen och ställer det vid sätet. Vid badhuset springer han av bussen först.',
 'Efter simningen regnar det fortfarande. – Var är ditt paraply? frågar Aiko. Leo ser ledsen ut. Han har glömt kvar det på bussen.'],
 [ch('q1', 'detail', 'Varför torkar Leos badbyxor snabbt?', ['De är av polyester och elastan.', 'De är av ull.', 'De är av viskos.', 'De är nya.'],
     'De är av polyester och elastan, så de torkar snabbt.', 'レオの{水着|みずぎ}はポリエステルとポリウレタンでできているので、すぐに{乾|かわ}きます。'),
  tf('q2', 'detail', 'Mias mössa är av ull.', False,
     '– Nej, akryl liknar ull, men det är ett syntetiskt material, säger Aiko.', 'ミアの{帽子|ぼうし}はアクリルです。アクリルはウールに{似|に}ていますが、{合成素材|ごうせいそざい}です。'),
  ch('q3', 'detail', 'Vad är Mias regnjacka gjord av?', ['Gamla petflaskor', 'Trä', 'Ull', 'Viskos'],
     'Mias nya regnjacka är gjord av gamla petflaskor.', 'ミアの{新|あたら}しいレインコートは、{古|ふる}いペットボトルから{作|つく}られています。'),
  ch('q4', 'usage', 'Vad gör Leo med paraplyet på bussen?', ['Han fäller ihop det.', 'Han fäller upp det.', 'Han har skokräm på det.', 'Han ger det till Aiko.'],
     'Leo fäller ihop sitt paraply på bussen och ställer det vid sätet.', '「fälla ihop」は{傘|かさ}を{閉|と}じることです。レオはバスの{中|なか}で{傘|かさ}を{閉|と}じて、{座席|ざせき}のそばに{立|た}てかけます。'),
  tf('q5', 'inference', 'Leo tog inte med sig paraplyet när han gick av bussen.', True,
     'Han har glömt kvar det på bussen.', 'レオはバスに{傘|かさ}を{置|お}き{忘|わす}れてしまいました。')])
conv = ('Ni pratar om vad era kläder är gjorda av och om vad man har på sig och tar med när det regnar.',
 ['Titta på lappen i en tröja: vad är den gjord av?', 'Varför tror du att många sportkläder är syntetiska?',
  'Har du glömt kvar något på bussen eller tåget någon gång?', 'Har du något plagg som är gjort av gamla petflaskor?'])
v4(142, 'syntetiska-tyger-en-regnig-dag', 'Syntetiska tyger en regnig dag', '{雨|あめ}の{日|ひ}の{合成繊維|ごうせいせんい}',
   'Lär dig förstå vad syntetiska material i kläder är och vad de är bra till, och berätta vad du gör med paraplyet och skorna en regnig dag.',
   '{服|ふく}の{合成素材|ごうせいそざい}とは{何|なに}か、{何|なに}に{向|む}いているかを{理解|りかい}し、{雨|あめ}の{日|ひ}に{傘|かさ}や{靴|くつ}をどうするかを{話|はな}せるようになります。',
   'B2', reading, conv, tags=['kläder', 'material'], factSources=[('Viskos görs av cellulosa från trä, polyester görs av olja, och det finns tyg som görs av gamla petflaskor.', 'Nationalencyklopedin (polyester, viskos, fleece)', 'aldrig')])
