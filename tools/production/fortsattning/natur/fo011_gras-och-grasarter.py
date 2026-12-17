import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fo import *
fix('s.vippa.1', explanation={
 'sv': 'En vippa är ett sätt för blommorna att sitta på ett gräs. Den har många små grenar som sitter lösa, så den ser lätt och mjuk ut och rör sig i minsta vind. Ett ax är tvärtom: där sitter blommorna tätt längs strået. Därför kan man se på toppen om ett gräs har ax eller vippa.',
 'ja': '「vippa」は、{草|くさ}の{花|はな}のつき{方|かた}の{一|ひと}つです。たくさんの{細|ほそ}い{枝|えだ}がゆるく{広|ひろ}がっているので、{軽|かる}くやわらかそうに{見|み}え、わずかな{風|かぜ}でも{揺|ゆ}れます。「ax（{穂|ほ}）」はその{反対|はんたい}で、{花|はな}が{茎|くき}に{沿|そ}ってぎっしりついています。そのため、{草|くさ}の{先|さき}を{見|み}れば、{穂|ほ}なのか{円錐花序|えんすいかじょ}なのかがわかります。'})
fix('s.rajgräs.1',
 defSv='En gräsart som klarar att man går och springer mycket på den. Den är vanlig i gräsmattor och där man spelar fotboll.',
 explanation={
 'sv': 'Rajgräs, oftast engelskt rajgräs, är en gräsart med mörkt gröna, blanka blad. Den växer snabbt och klarar mycket, och därför finns den i gräsfrö för gräsmattor och för planer där man spelar fotboll. Den används också som mat till kor.',
 'ja': '「rajgräs」は、ふつうはペレニアルライグラス（engelskt rajgräs）のことで、{濃|こ}い{緑色|みどりいろ}のつやのある{葉|は}をもつイネ{科|か}の{草|くさ}です。{育|そだ}つのが{速|はや}く、{丈夫|じょうぶ}なので、{芝生|しばふ}やサッカー{場|じょう}{用|よう}の{種|たね}に{入|はい}っています。{牛|うし}のえさにも{使|つか}われます。'})
fix('s.rödsvingel.1',
 defSv='En gräsart med mycket smala blad, som är vanlig i gräsmattor och vid vägar. Den klarar torka bra.',
 examples=[{'sv': 'Rödsvingel växer bra i jord med mycket sand.', 'ja': 'オオウシノケグサは{砂|すな}の{多|おお}い{土|つち}でよく{育|そだ}ちます。'},
  {'sv': 'I den torra backen växte mest rödsvingel.', 'ja': '{乾|かわ}いた{斜面|しゃめん}には、おもにオオウシノケグサが{生|は}えていました。'}])
reading = ('Gräs runt omkring oss', [
 'Gräs finns nästan överallt: i parker, på åkrar, längs vägar och på planer där man spelar fotboll. I Sverige växer mer än hundra olika gräsarter. Många av dem ser lika ut, men om man tittar noga kan man se skillnader.',
 'Ett gräs består av blad och ett eller flera grässtrån. Högst upp på strået sitter blommorna. Hos en del gräs sitter de tätt längs strået i ett ax. Hos andra sitter de på små tunna grenar i en vippa, som rör sig i vinden. Timotej, som bönder odlar för att få hö, har ett långt och smalt ax.',
 'Många gräs sprider sig på två sätt. De bildar frön, men de har också utlöpare som växer ut åt sidan under jorden. Där en utlöpare får rötter kan ett nytt gräs börja växa. Därför blir en sliten gräsmatta ofta grön igen.',
 'När man gör en ny gräsmatta köper man gräsfrö. I påsen finns ofta flera arter. Rajgräs växer snabbt och klarar att barn springer på det. Rödsvingel har mycket smala blad och klarar sig bra när det är torrt.',
 'Men man vill inte alltid ha gräs. I en trädgård med grönsaker kan ett gräs vara ett ogräs, eftersom det tar vatten och plats från växterna som man vill ha.'],
 [ch('q1', 'detail', 'Vad är typiskt för timotej?', ['Ett långt och smalt ax', 'En stor vippa', 'Mycket smala blad', 'Utlöpare ovanpå marken'],
     'Timotej, som bönder odlar för att få hö, har ett långt och smalt ax.', 'チモシーは{細長|ほそなが}い{穂|ほ}をもっています。'),
  tf('q2', 'inference', 'Gräs kan sprida sig även utan frön.', True,
     'De bildar frön, men de har också utlöpare som växer ut åt sidan under jorden.', '{種|たね}のほかに、{地下|ちか}の{匍匐茎|ほふくけい}でも{広|ひろ}がることができます。'),
  ch('q3', 'usage', 'Vilket ord används när blommorna sitter på små tunna grenar?', ['Vippa', 'Ax', 'Utlöpare', 'Grässtrå'],
     'Hos andra sitter de på små tunna grenar i en vippa, som rör sig i vinden.', '{花|はな}が{細|ほそ}い{小|ちい}さな{枝|えだ}についているものを「vippa（{円錐花序|えんすいかじょ}）」と{言|い}います。'),
  ch('q4', 'detail', 'Varför finns rajgräs i gräsfrö för gräsmattor?', ['Det klarar att barn springer på det', 'Det har mycket smala blad', 'Det ger mycket hö', 'Det är ett ogräs'],
     'Rajgräs växer snabbt och klarar att barn springer på det.', 'ライグラスは{育|そだ}つのが{速|はや}く、{子|こ}どもが{走|はし}り{回|まわ}っても{傷|いた}みにくいからです。'),
  tf('q5', 'usage', 'Ett ogräs är en växt som man gärna vill ha i trädgården.', False,
     'I en trädgård med grönsaker kan ett gräs vara ett ogräs, eftersom det tar vatten och plats från växterna som man vill ha.', '{雑草|ざっそう}は、{人|ひと}が{望|のぞ}まない{場所|ばしょ}に{生|は}える{植物|しょくぶつ}です。')])
conv = ('Ni pratar om gräs och gräsmattor i Sverige och i Japan.',
 ['Är gräsmattor vanliga vid hus i Japan?', 'Har du någon gång tagit bort ogräs? Hur gick det?',
  'Vilka gräs eller växter med ax känner du igen?', 'Varför tror du att svenskar tycker om att ha en gräsmatta?'])
fo(11, 'gras-och-grasarter', 'Gräs och gräsarter', 'イネ{科|か}の{草|くさ}とその{種類|しゅるい}',
   'Lär dig beskriva hur ett gräs är byggt, hur det sprider sig och vad som skiljer några vanliga gräsarter åt.',
   'イネ{科|か}の{草|くさ}のつくりと{広|ひろ}がり{方|かた}を{説明|せつめい}し、よく{見|み}られる{草|くさ}の{種類|しゅるい}の{違|ちが}いがわかるようになります。',
   'B2', reading, conv, tags=['natur', 'biologi', 'växter'])
