import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fo import *
fix('s.mutation.1', explanation={
 'sv': 'En mutation är en förändring i arvsmassan som uppstår av en slump. De flesta mutationer märks inte. Några gör skada, och några få kan vara bra för djuret eller växten. Mutationer är en av orsakerna till att det finns genetisk variation.',
 'ja': '「mutation」は、{偶然|ぐうぜん}{起|お}こる{遺伝情報|いでんじょうほう}の{変化|へんか}です。ほとんどの{突然変異|とつぜんへんい}は{目立|めだ}ちません。{害|がい}になるものもあれば、ごく{一部|いちぶ}はその{動物|どうぶつ}や{植物|しょくぶつ}にとって{役|やく}に{立|た}つこともあります。{突然変異|とつぜんへんい}は、{遺伝的|いでんてき}な{多様性|たようせい}が{生|う}まれる{理由|りゆう}の{一|ひと}つです。'})
fix('s.skadlig.1', examples=[
 {'sv': 'Starkt ljus är skadligt för ögonen.', 'ja': '{強|つよ}い{光|ひかり}は{目|め}に{有害|ゆうがい}です。'},
 {'sv': 'En del mutationer är skadliga, men de flesta är ofarliga.', 'ja': '{突然変異|とつぜんへんい}の{中|なか}には{有害|ゆうがい}なものもありますが、ほとんどは{無害|むがい}です。'}])
fix('s.uv-strålning.1', defSv='En sorts ljus från solen som man inte kan se, men som kan bränna huden.',
 defJa='{目|め}には{見|み}えないが、{肌|はだ}を{日焼|ひや}けさせる{太陽|たいよう}からの{光|ひかり}。')
fix('s.skyddsfärg.1', explanation={
 'sv': 'En skyddsfärg hjälper ett djur att gömma sig. En brun fågel syns nästan inte på marken bland löv, och en vit hare syns dåligt i snön. Djuret har sin skyddsfärg från början, utan att behöva göra något.',
 'ja': '「skyddsfärg」は、{動物|どうぶつ}が{隠|かく}れるのを{助|たす}ける{色|いろ}です。{茶色|ちゃいろ}の{鳥|とり}は{落|お}ち{葉|ば}の{地面|じめん}ではほとんど{見|み}えず、{白|しろ}いウサギは{雪|ゆき}の{中|なか}で{見|み}えにくくなります。{動物|どうぶつ}は{何|なに}もしなくても、{生|う}まれつきその{色|いろ}を{持|も}っています。'})
reading = ('När generna ändras', [
 'En mutation är en förändring i en gen. Många mutationer uppstår av kopieringsfel. Varje gång en cell delar sig kopierar den sitt DNA, och ibland hamnar fel bas på fel plats. Felen är slumpmässiga och kan hamna var som helst i arvsmassan. Cellen lagar de flesta fel, men några blir kvar.',
 'De flesta mutationer märks inte alls. Några är skadliga, till exempel om de gör att en cell börjar dela sig utan att stoppa. Det kan leda till cancer. Några få mutationer är i stället gynnsamma.',
 'Mutationer kan också uppstå av UV-strålning från solen, som kan skada DNA:t i hudens celler. Därför är det viktigt att inte få solbränna. Man kan skydda sig med kläder, en stund i skuggan och solkräm.',
 'Huden har också ett eget skydd. När den får sol bildar den mer brunt pigment. Pigmentet tar upp en del av UV-strålningen, så att den inte når lika långt in i huden.',
 'I naturen kan en gynnsam mutation bli vanligare med tiden. Om en hare får en mutation som ger en bättre skyddsfärg, blir den svårare att se. Då kan den leva längre och få fler ungar, och de ärver den nya färgen.'],
 [ch('q1', 'detail', 'Hur uppstår många mutationer?', ['Genom kopieringsfel när cellen kopierar sitt DNA', 'Genom att man äter fel mat', 'Genom att huden blir brun', 'Genom att man använder solkräm'],
     'Många mutationer uppstår av kopieringsfel.', '{多|おお}くの{突然変異|とつぜんへんい}は、DNAを{複製|ふくせい}するときの{誤|あやま}りから{生|う}まれます。'),
  tf('q2', 'detail', 'De flesta mutationer är skadliga.', False,
     'De flesta mutationer märks inte alls.', 'ほとんどの{突然変異|とつぜんへんい}はまったく{目立|めだ}ちません。'),
  ch('q3', 'usage', 'Vad gör det bruna pigmentet i huden?', ['Det tar upp en del av UV-strålningen', 'Det lagar kopieringsfel', 'Det ger solbränna', 'Det gör huden vit'],
     'Pigmentet tar upp en del av UV-strålningen, så att den inte når lika långt in i huden.', '{茶色|ちゃいろ}い{色素|しきそ}は{紫外線|しがいせん}の{一部|いちぶ}を{吸収|きゅうしゅう}します。'),
  ch('q4', 'detail', 'Hur kan man skydda sig mot UV-strålning, enligt texten?', ['Med kläder, skugga och solkräm', 'Med mer pigment i maten', 'Genom att sola mer', 'Genom att dricka vatten'],
     'Man kan skydda sig med kläder, en stund i skuggan och solkräm.', '{服|ふく}、{日陰|ひかげ}、{日焼|ひや}け{止|ど}めで{守|まも}ることができます。'),
  tf('q5', 'inference', 'En gynnsam mutation kan bli vanligare i en grupp djur.', True,
     'I naturen kan en gynnsam mutation bli vanligare med tiden.', '{有利|ゆうり}な{突然変異|とつぜんへんい}を{持|も}つ{動物|どうぶつ}は{子|こ}を{多|おお}く{残|のこ}すので、その{性質|せいしつ}が{広|ひろ}がっていきます。')])
conv = ('Ni pratar om solen, huden och förändringar i generna.',
 ['Hur skyddar du dig mot solen på sommaren?', 'Har du någon gång fått svår solbränna? Vad hände?',
  'Varför tror du att man i Japan ofta använder parasoll mot solen?', 'Känner du till något djur med en bra skyddsfärg?'])
fo(79, 'mutationer', 'Mutationer', '{突然変異|とつぜんへんい}',
   'Lär dig förklara hur mutationer uppstår, varför de kan vara skadliga eller gynnsamma och hur huden skyddar sig mot solen.',
   '{突然変異|とつぜんへんい}がどのように{起|お}こるか、なぜ{有害|ゆうがい}にも{有利|ゆうり}にもなりうるのか、そして{肌|はだ}がどのように{太陽|たいよう}から{身|み}を{守|まも}るかを{説明|せつめい}できるようになります。',
   'C1', reading, conv, tags=['natur', 'biologi', 'genetik'])
