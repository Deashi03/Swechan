import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
fix('s.fjällhed.1', explanation={'sv': 'Fjällhed är den vanligaste sortens mark på kalfjället i Sverige. Den är torr och full av låga växter som kråkbär, små björkar och blåbär, och mellan dem växer lavar. Snön blåser ofta bort härifrån på vintern, så växterna måste tåla stark kyla. På hösten blir fjällheden röd, gul och brun.',
  'ja': '「fjällhed」は、スウェーデンの{木|き}のない{高原|こうげん}でもっとも{一般的|いっぱんてき}な{土地|とち}です。{乾|かわ}いていて、ガンコウラン、{小|ちい}さなカバノキ、ブルーベリーなどの{背|せ}の{低|ひく}い{植物|しょくぶつ}でいっぱいで、その{間|あいだ}に{地衣類|ちいるい}が{生|は}えています。{冬|ふゆ}は{雪|ゆき}が{風|かぜ}で{飛|と}ばされることが{多|おお}いので、{植物|しょくぶつ}は{厳|きび}しい{寒|さむ}さに{耐|た}えなければなりません。{秋|あき}には{赤|あか}や{黄色|きいろ}、{茶色|ちゃいろ}に{染|そ}まります。'})
fix('s.tundra.1', explanation={'sv': 'Tundra är ett kallt landskap långt i norr där det är för kallt för att träd ska kunna växa. Där finns bara låga växter som lav och gräs. Under ytan är marken ofta frusen året runt. Det finns stora tundror i norra Ryssland, Kanada och Alaska, och liknande områden finns i de svenska fjällen.',
  'ja': '「tundra（ツンドラ）」は、{北|きた}の{遠|とお}いところにある、{寒|さむ}すぎて{木|き}が{育|そだ}たない{土地|とち}です。{地衣類|ちいるい}や{草|くさ}のような{背|せ}の{低|ひく}い{植物|しょくぶつ}しかありません。{地面|じめん}の{下|した}は、たいてい{一年中|いちねんじゅう}{凍|こお}っています。ロシア{北部|ほくぶ}、カナダ、アラスカに{広|ひろ}いツンドラがあり、スウェーデンの{山岳地帯|さんがくちたい}にも{似|に}た{場所|ばしょ}があります。'})
reading = ('Livet ovanför trädgränsen', [
 'Högt upp i de svenska fjällen slutar skogen. Ovanför trädgränsen ligger kalfjället, ett öppet landskap utan träd. Långt i norr, i Ryssland, Kanada och Alaska, finns ett liknande landskap som kallas tundra. Där är sommaren kort och vintern lång och mörk.',
 'På tundran är marken ofta frusen året runt. Sådan mark kallas permafrost. Bara det översta lagret tinar på sommaren, och därför kan vattnet inte rinna ner i jorden. Det blir många små sjöar och blöta myrar. När klimatet blir varmare tinar permafrosten, och då kan marken släppa ut gaser som värmer jorden ännu mer.',
 'Växterna på kalfjället är lågväxta. Nära marken är det varmare, och vinden tar inte lika hårt. Den vanligaste marken är fjällhed, med kråkbär, blåbär och lavar. Där växer också dvärgbjörk, en björk som bara blir ungefär lika hög som ett knä. På hösten färgar den fjällheden röd. I en snölega ligger snön kvar till mitten av sommaren, och där har växterna bara några veckor på sig att blomma.',
 'Även djuren har anpassat sig. Renarna betar lavar och flyttar mellan fjällen och skogen efter årstiden. Fjällripan byter färg: på vintern är den vit som snön, och på sommaren gråbrun som stenarna. På så sätt är den svår att se för rovdjur.',
 'På våren kommer flyttfåglarna tillbaka. Ljungpiparen häckar på fjällheden och har ett sorgset läte. Lägre ner, över åkrar och fält, sjunger lärkan högt uppe i luften.'],
 [ch('q1', 'detail', 'Vad kallas mark som är frusen året runt?', ['Permafrost', 'Fjällhed', 'Snölega', 'Tundra'],
     'Sådan mark kallas permafrost.', '{一年中|いちねんじゅう}{凍|こお}っている{地面|じめん}は「permafrost（{永久凍土|えいきゅうとうど}）」と{呼|よ}ばれます。'),
  tf('q2', 'detail', 'Dvärgbjörken kan bli flera meter hög.', False,
     'Där växer också dvärgbjörk, en björk som bara blir ungefär lika hög som ett knä.', 'ヒメカンバは、ひざくらいの{高|たか}さにしかなりません。'),
  ch('q3', 'inference', 'Varför är växterna på kalfjället lågväxta?', ['Det är varmare och mindre blåsigt nära marken', 'Renarna äter upp de höga växterna', 'Det finns för mycket vatten', 'Snön ligger aldrig kvar'],
     'Nära marken är det varmare, och vinden tar inte lika hårt.', '{地面|じめん}の{近|ちか}くは{暖|あたた}かく、{風|かぜ}もそれほど{強|つよ}くないからです。'),
  tf('q4', 'inference', 'Fjällripans färg skyddar den mot rovdjur.', True,
     'På så sätt är den svår att se för rovdjur.', '{色|いろ}が{変|か}わるので、ライチョウは{天敵|てんてき}に{見|み}つかりにくくなります。'),
  ch('q5', 'usage', 'Vad kallas en plats där snön ligger kvar långt in på sommaren?', ['En snölega', 'En fjällhed', 'En myr', 'En tundra'],
     'I en snölega ligger snön kvar till mitten av sommaren, och där har växterna bara några veckor på sig att blomma.', '「snölega（{雪田|せつでん}）」では{雪|ゆき}が{夏|なつ}の{半|なか}ばまで{残|のこ}り、{植物|しょくぶつ}が{咲|さ}ける{期間|きかん}は{数週間|すうしゅうかん}しかありません。')])
conv = ('Ni pratar om fjäll och kalla landskap.',
 ['Har du varit ovanför trädgränsen, i Sverige eller i Japan?', 'Vilka djur och fåglar skulle du vilja se på kalfjället?',
  'Vad tror du händer med tundran när klimatet blir varmare?', 'Skulle du vilja vandra i fjällen på sommaren eller åka skidor där på vintern?'])
fd(397, 'liv-pa-kalfjallet-och-tundran', 'Liv på kalfjället och tundran', '{高原|こうげん}とツンドラの{生|い}き{物|もの}',
   'Lär dig beskriva landskapet ovanför trädgränsen och förklara hur växter och djur klarar kyla, vind och frusen mark.',
   '{森林限界|しんりんげんかい}より{上|うえ}の{風景|ふうけい}を{説明|せつめい}し、{植物|しょくぶつ}や{動物|どうぶつ}が{寒|さむ}さ、{風|かぜ}、{凍|こお}った{地面|じめん}にどう{耐|た}えているかを{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['biologi', 'fjäll'])
