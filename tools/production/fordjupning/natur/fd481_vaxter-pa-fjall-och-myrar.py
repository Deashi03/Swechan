import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
reading = ('Att överleva på fjället och på myren', [
 'Fjällen och myrarna är två av de svåraste miljöerna för växter i Sverige. På fjället är det kallt och blåsigt, och sommaren är kort. På myren är marken blöt och sur, och där finns lite näring. Ändå växer det många arter på båda ställena, eftersom de har anpassat sig.',
 'En fjällväxt måste vara härdig. De flesta är låga och växer tätt mot marken, där vinden inte är så stark. Kråkbär är en av de vanligaste växterna på kalfjället. Den har små, hårda blad som liknar barr, och de svarta bären äts av fåglar. Vid bäckarna växer vide, som är låga buskar med smala blad.',
 'Vissa fjällväxter har vackra blommor. Fjällsippan har stora vita blommor med en gul mitt, men den växer bara där marken är rik på kalk. Isranunkeln växer högre upp än nästan alla andra växter i Sverige, ända uppe vid snön. Dess vita blommor blir rosa när de blir gamla.',
 'På myren är det brist på näring, särskilt på kväve. Sileshåret har löst problemet på ett ovanligt sätt: det är en köttätande växt. Bladen har röda hår med klibbiga droppar. När en liten insekt fastnar, böjer sig håren över den, och växten tar näring från insekten.',
 'Två andra myrväxter känner man igen på lukten. Skvattram har vita blommor som luktar mycket starkt, och hela växten är giftig. Pors växer på blöt mark nära kusten, och dess blad luktar gott när man gnider dem. Förr använde man pors när man gjorde öl.'],
 [ch('q1', 'detail', 'Varför växer de flesta fjällväxter tätt mot marken?', ['Där är vinden inte så stark', 'Där finns mer kalk', 'Där är det blötare', 'Där kan de fånga insekter'],
     'De flesta är låga och växer tätt mot marken, där vinden inte är så stark.', '{高山植物|こうざんしょくぶつ}の{多|おお}くは{背|せ}が{低|ひく}く、{風|かぜ}があまり{強|つよ}くない{地面|じめん}の{近|ちか}くに{生|は}えます。'),
  tf('q2', 'detail', 'Fjällsippan växer på all slags mark i fjällen.', False,
     'Fjällsippan har stora vita blommor med en gul mitt, men den växer bara där marken är rik på kalk.', 'チョウノスケソウは{石灰|せっかい}の{多|おお}い{土地|とち}にしか{生|は}えません。'),
  ch('q3', 'inference', 'Varför fångar sileshåret insekter?', ['Det är brist på näring på myren', 'Insekterna äter dess blad', 'Det vill skydda sina blommor', 'Det är för kallt på myren'],
     'På myren är det brist på näring, särskilt på kväve.', '{湿原|しつげん}には{養分|ようぶん}、とくに{窒素|ちっそ}が{足|た}りないので、{虫|むし}から{養分|ようぶん}を{取|と}ります。'),
  ch('q4', 'usage', 'Vilken växt är giftig?', ['Skvattram', 'Pors', 'Kråkbär', 'Vide'],
     'Skvattram har vita blommor som luktar mycket starkt, och hela växten är giftig.', 'イソツツジの{仲間|なかま}は{強|つよ}いにおいの{白|しろ}い{花|はな}を{咲|さ}かせ、{植物|しょくぶつ}{全体|ぜんたい}に{毒|どく}があります。'),
  tf('q5', 'detail', 'Isranunkeln växer mycket högt upp på fjället.', True,
     'Isranunkeln växer högre upp än nästan alla andra växter i Sverige, ända uppe vid snön.', '{氷河|ひょうが}キンポウゲは、スウェーデンのほとんどどの{植物|しょくぶつ}よりも{高|たか}い{所|ところ}、{雪|ゆき}のすぐそばに{生|は}えます。')])
conv = ('Ni pratar om växter i fjällen och på myrarna.',
 ['Har du vandrat i fjällen eller på en myr? Vilka växter såg du?', 'Vilka fjällväxter finns det i de japanska bergen?',
  'Vad tycker du om köttätande växter?', 'Hur tror du att ett varmare klimat påverkar fjällväxterna?'])
fd(481, 'vaxter-pa-fjall-och-myrar', 'Växter på fjäll och myrar', '{高山|こうざん}と{湿原|しつげん}の{植物|しょくぶつ}',
   'Lär dig beskriva hur växter har anpassat sig till kylan på fjället och till den blöta, näringsfattiga marken på myren.',
   '{植物|しょくぶつ}が{高山|こうざん}の{寒|さむ}さや、{湿原|しつげん}のぬれた{養分|ようぶん}の{少|すく}ない{土地|とち}にどう{適応|てきおう}してきたかを{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['botanik', 'fjäll'])
