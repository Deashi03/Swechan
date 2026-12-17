import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v2 import *

fix('s.filtyp.1', explanation={'sv': 'Filtypen bestämmer vilken app som kan öppna filen. Den syns ofta som några bokstäver efter en punkt sist i filnamnet.',
                               'ja': 'ファイルの{種類|しゅるい}によって、どのアプリでファイルを{開|ひら}けるかが{決|き}まります。{種類|しゅるい}は、ファイル{名|めい}の{最後|さいご}にある「.」のあとの{数文字|すうもじ}でわかることが{多|おお}いです。'})

reading = ('Ordning i datorn', [
 'Yuki läser svenska på kvällarna. Hon har sparat alla sina filer direkt på skrivbordet: dokument från skolan, bilder från semestern och brev från banken. Nu hittar hon ingenting.',
 'Hennes granne Sara hjälper henne. – Gör en mapp för skolan och en för semestern, säger Sara. I mappen för skolan kan du ha en undermapp för varje kurs. Sedan kan du sortera filerna efter filtyp, till exempel bilder för sig och dokument för sig.',
 'Yuki markerar några bilder och klipper ut dem. Sedan öppnar hon den nya mappen och klistrar in dem där. Ett viktigt dokument kopierar hon, så att hon har det på två ställen. Hon döper om några filer också, så att namnen blir tydligare.',
 'Plötsligt raderar Yuki fel fil. – Ingen fara, säger Sara. Den ligger i papperskorgen, och du kan hämta tillbaka den därifrån. Men töm inte papperskorgen förrän du är säker.',
 'Om Yuki inte vet var en fil ligger kan hon skriva namnet i sökfältet. Sara visar också sökvägen, som visar alla mappar som filen ligger i. Nu har Yuki ordning i datorn.',
 ], [
  ch('q1', 'detail', 'Var hade Yuki sparat sina filer från början?', ['Direkt på skrivbordet', 'I många undermappar', 'I papperskorgen', 'I sin mobil'],
     'Hon har sparat alla sina filer direkt på skrivbordet: dokument från skolan, bilder från semestern och brev från banken.', 'ユキはファイルを{全部|ぜんぶ}デスクトップに{直接|ちょくせつ}{保存|ほぞん}していました。'),
  ch('q2', 'detail', 'Vad kan Yuki ha i mappen för skolan, enligt Sara?', ['En undermapp för varje kurs', 'Bilder från semestern', 'Brev från banken', 'Bara en enda fil'],
     'I mappen för skolan kan du ha en undermapp för varje kurs.', '{学校|がっこう}のフォルダーの{中|なか}に、コースごとのサブフォルダーを{作|つく}れます。'),
  ch('q3', 'usage', 'Hur flyttar Yuki bilderna till den nya mappen?', ['Hon klipper ut dem och klistrar in dem i mappen.', 'Hon raderar dem och tömmer papperskorgen.', 'Hon döper om dem.', 'Hon skriver namnen i sökfältet.'],
     'Sedan öppnar hon den nya mappen och klistrar in dem där.', '{写真|しゃしん}を{切|き}り{取|と}り、{新|あたら}しいフォルダーを{開|ひら}いてそこに{貼|は}り{付|つ}けます。'),
  tf('q4', 'detail', 'En fil som man har raderat kan ligga kvar i papperskorgen.', True,
     'Den ligger i papperskorgen, och du kan hämta tillbaka den därifrån.', '{削除|さくじょ}したファイルはごみ{箱|ばこ}に{残|のこ}っていて、そこから{戻|もど}せます。'),
  tf('q5', 'inference', 'Sara tycker att Yuki ska tömma papperskorgen med en gång.', False,
     'Men töm inte papperskorgen förrän du är säker.', 'サラは、{確|たし}かになるまでごみ{箱|ばこ}を{空|から}にしないように{言|い}っています。'),
 ])
conv = ('Ni pratar om hur ni har ordning på filerna i datorn och i mobilen.',
 ['Hur sorterar du dina filer och bilder?', 'Har du någon gång raderat en viktig fil? Vad hände?',
  'Brukar du döpa om filer? Vilka namn ger du dem?', 'Använder du sökfältet ofta, eller vet du var allt ligger?'])
v2(37, 'mappar-och-filtyper-i-datorn', 'Mappar och filtyper', 'フォルダーとファイルの{種類|しゅるい}',
   'Lär dig berätta hur du sparar, flyttar och hittar filer i datorn och förstå när någon förklarar det för dig.',
   'パソコンでファイルを{保存|ほぞん}したり、{移動|いどう}したり、{探|さが}したりする{方法|ほうほう}を{話|はな}し、{人|ひと}の{説明|せつめい}がわかるようになります。',
   'B1', reading, conv, tags=['teknik', 'datorer'])
