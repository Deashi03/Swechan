import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fo import *
fix('s.heterozygot.1', examples=[
 {'sv': 'Båda föräldrarna är heterozygota för hårfärg.', 'ja': '{両親|りょうしん}とも、{髪|かみ}の{色|いろ}についてヘテロ{接合|せつごう}です。'},
 {'sv': 'En heterozygot ärtväxt har ändå gula ärtor.', 'ja': 'ヘテロ{接合|せつごう}のエンドウでも、{豆|まめ}は{黄色|きいろ}です。'}],
 explanation={
 'sv': 'Heterozygot betyder att de två allelerna i paret är olika, till exempel en för gula och en för gröna ärtor. Då syns bara den dominanta allelen, men den recessiva finns kvar och kan gå vidare till nästa generation.',
 'ja': '「heterozygot」は、ペアの2つの{対立遺伝子|たいりついでんし}が{違|ちが}うことです。たとえば{黄色|きいろ}い{豆|まめ}の{対立遺伝子|たいりついでんし}と{緑|みどり}の{豆|まめ}の{対立遺伝子|たいりついでんし}を1つずつ{持|も}っている{場合|ばあい}です。そのときは{顕性|けんせい}の{対立遺伝子|たいりついでんし}だけが{現|あらわ}れますが、{潜性|せんせい}の{対立遺伝子|たいりついでんし}も{残|のこ}っていて、{次|つぎ}の{世代|せだい}に{伝|つた}わることがあります。'})
fix('s.genotyp.1', examples=[
 {'sv': 'Man kan inte alltid se en växts genotyp på blommorna.', 'ja': '{植物|しょくぶつ}の{遺伝子型|いでんしがた}は、{花|はな}を{見|み}てもいつもわかるとはかぎりません。'},
 {'sv': 'Två ärtväxter med gula ärtor kan ha olika genotyp.', 'ja': '{黄色|きいろ}い{豆|まめ}のエンドウが2{本|ほん}あっても、{遺伝子型|いでんしがた}が{違|ちが}うことがあります。'}],
 explanation={
 'sv': 'Genotypen är kombinationen av alleler, till exempel en allel för gula och en för gröna ärtor. Två växter med samma färg på ärtorna kan ha olika genotyp.',
 'ja': '「genotyp」は{対立遺伝子|たいりついでんし}の{組|く}み{合|あ}わせのことです。たとえば{黄色|きいろ}い{豆|まめ}の{対立遺伝子|たいりついでんし}と{緑|みどり}の{豆|まめ}の{対立遺伝子|たいりついでんし}を1つずつ、という{組|く}み{合|あ}わせです。{豆|まめ}の{色|いろ}が{同|おな}じでも、{遺伝子型|いでんしがた}が{違|ちが}うことがあります。'})
fix('s.fenotyp.1', examples=[
 {'sv': 'Ärtväxtens fenotyp är gula ärtor.', 'ja': 'そのエンドウの{表現型|ひょうげんがた}は{黄色|きいろ}い{豆|まめ}です。'},
 {'sv': 'Miljön kan också påverka fenotypen.', 'ja': '{環境|かんきょう}も{表現型|ひょうげんがた}に{影響|えいきょう}することがあります。'}])
reading = ('Från ärtor till rött hår', [
 'På 1800-talet gjorde Gregor Mendel ett känt försök med ärtväxter. Han lät växter med gula ärtor och växter med gröna ärtor få avkomma tillsammans. I första generationen fick alla nya växter gula ärtor. Men när de nya växterna i sin tur fick avkomma, blev ungefär en fjärdedel av ärtorna gröna igen.',
 'I dag kan vi förklara varför. Allelen för gula ärtor är dominant, och allelen för gröna är recessiv. En växt med en allel för gult och en för grönt är heterozygot. Dess genotyp innehåller båda allelerna, men fenotypen, alltså det man ser, är gula ärtor.',
 'Man kan räkna ut vad som händer med ett korsningsschema. Det är en tabell med fyra fält. Om båda föräldrarna är heterozygota, har ett av de fyra fälten två alleler för grönt. Sannolikheten för gröna ärtor är alltså 25 procent.',
 'Samma sak gäller hos människor. Rött hår beror på en recessiv allel. En person med brunt hår kan vara anlagsbärare för rött hår utan att veta om det. Om två anlagsbärare får barn, kan barnet bli rödhårigt. Därför säger man att rött hår kan hoppa över en generation.',
 'Även blodgrupp är ärftlig, och det är många sjukdomar också. Därför frågar läkaren ibland om sjukdomar i familjen.'],
 [ch('q1', 'detail', 'Vilken färg hade ärtorna i första generationen?', ['Gula', 'Gröna', 'Hälften gula, hälften gröna', 'Vita'],
     'I första generationen fick alla nya växter gula ärtor.', '{最初|さいしょ}の{世代|せだい}では、すべての{新|あたら}しい{植物|しょくぶつ}が{黄色|きいろ}い{豆|まめ}をつけました。'),
  ch('q2', 'usage', 'Vad är skillnaden mellan genotyp och fenotyp?', ['Genotyp är allelerna, fenotyp är det man ser', 'Genotyp är det man ser, fenotyp är allelerna', 'Det är samma sak', 'Fenotyp finns bara hos ärtor'],
     'Dess genotyp innehåller båda allelerna, men fenotypen, alltså det man ser, är gula ärtor.', '{遺伝子型|いでんしがた}は{対立遺伝子|たいりついでんし}の{組|く}み{合|あ}わせ、{表現型|ひょうげんがた}は{実際|じっさい}に{見|み}える{性質|せいしつ}です。'),
  tf('q3', 'detail', 'Ett korsningsschema är en tabell med fyra fält.', True,
     'Det är en tabell med fyra fält.', '{交配表|こうはいひょう}は4つのマスがある{表|ひょう}です。'),
  tf('q4', 'inference', 'En anlagsbärare för rött hår har alltid rött hår själv.', False,
     'En person med brunt hår kan vara anlagsbärare för rött hår utan att veta om det.', '{保因者|ほいんしゃ}は{潜性|せんせい}の{対立遺伝子|たいりついでんし}を{持|も}っていても、{本人|ほんにん}は{赤毛|あかげ}ではありません。'),
  ch('q5', 'inference', 'Varför frågar läkaren om sjukdomar i familjen?', ['Många sjukdomar är ärftliga', 'Alla sjukdomar är recessiva', 'Läkaren vill veta blodgruppen', 'Sjukdomar hoppar alltid över en generation'],
     'Även blodgrupp är ärftlig, och det är många sjukdomar också.', '{多|おお}くの{病気|びょうき}が{遺伝性|いでんせい}だからです。')])
conv = ('Ni pratar om arv och egenskaper i familjen.',
 ['Finns det någon egenskap i din familj som har hoppat över en generation?', 'Vet du vilken blodgrupp du har? Varför är det vanligt att veta det i Japan?',
  'Vilka egenskaper tror du beror mest på generna, och vilka på miljön?', 'Skulle du vilja veta om du är anlagsbärare för en sjukdom? Varför?'])
fo(73, 'genotyp-fenotyp-och-arv', 'Genotyp, fenotyp och arv', '{遺伝子型|いでんしがた}、{表現型|ひょうげんがた}と{遺伝|いでん}',
   'Lär dig förklara skillnaden mellan genotyp och fenotyp, räkna ut sannolikheter med ett korsningsschema och förstå varför en egenskap kan hoppa över en generation.',
   '{遺伝子型|いでんしがた}と{表現型|ひょうげんがた}の{違|ちが}いを{説明|せつめい}し、{交配表|こうはいひょう}で{確率|かくりつ}を{計算|けいさん}し、ある{性質|せいしつ}がなぜ{一世代|いちせだい}とばして{現|あらわ}れることがあるのかを{理解|りかい}できるようになります。',
   'C1', reading, conv, tags=['natur', 'biologi', 'genetik'])
