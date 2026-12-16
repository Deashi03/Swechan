import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fo import *
fix('s.ädelgas.1', defSv='En gas som nästan aldrig blandar sig med andra ämnen. Det finns lite av den i luften.',
 defJa='ほかの{物質|ぶっしつ}とほとんど{反応|はんのう}しない{気体|きたい}。{空気|くうき}の{中|なか}に{少|すこ}しだけふくまれる。',
 examples=[{'sv': 'Lampan är fylld med en ädelgas.', 'ja': 'その{電球|でんきゅう}は{貴|き}ガスで{満|み}たされています。'},
  {'sv': 'Ädelgaserna reagerar nästan aldrig med andra ämnen.', 'ja': '{貴|き}ガスは、ほかの{物質|ぶっしつ}とほとんど{反応|はんのう}しません。'}],
 explanation={
 'sv': 'Ädelgaserna är en grupp grundämnen som är gaser och som nästan inte reagerar med andra ämnen. De står längst till höger i periodiska systemet. Det finns lite ädelgas i luften, och ädelgaserna används till exempel i lampor.',
 'ja': '「ädelgas」は、ほかの{物質|ぶっしつ}とほとんど{反応|はんのう}しない{気体|きたい}の{元素|げんそ}のグループです。{周期表|しゅうきひょう}のいちばん{右|みぎ}にあります。{空気|くうき}の{中|なか}にも{少|すこ}しふくまれていて、{電球|でんきゅう}などに{使|つか}われます。{日本語|にほんご}では「{貴|き}ガス」、{古|ふる}くは「{希|き}ガス」と{言|い}います。'})
fix('s.förutsäga.1', synonyms=[{'senseId': 's.oundviklig.1', 'relation': 'related'}], usageNote={
 'sv': 'Det som alltid händer kan man ofta förutsäga, men allt som man förutsäger händer inte.',
 'ja': 'いつも{起|お}こることは{予測|よそく}できることが{多|おお}いですが、{予測|よそく}したことがすべて{起|お}こるわけではありません。'})
fix('s.halvmetall.1', examples=[
 {'sv': 'Kisel är en halvmetall som glänser men går lätt sönder.', 'ja': 'ケイ{素|そ}は、{光|ひか}るけれども{割|わ}れやすい{半金属|はんきんぞく}です。'},
 {'sv': 'Halvmetaller leder el bättre än icke-metaller men sämre än metaller.', 'ja': '{半金属|はんきんぞく}は、{非金属|ひきんぞく}よりは{電気|でんき}をよく{通|とお}しますが、{金属|きんぞく}ほどではありません。'}],
 explanation={
 'sv': 'Halvmetallerna står vid gränsen mellan metallerna och icke-metallerna i periodiska systemet, en gräns som ser ut som en trappa. De kan glänsa som en metall men gå lätt sönder som en icke-metall. Den viktigaste halvmetallen är kisel. Eftersom halvmetaller leder el lite grann, men inte så bra som metaller, använder man dem i datorer och solceller.',
 'ja': '「halvmetall（{半金属|はんきんぞく}）」は、{周期表|しゅうきひょう}で{金属|きんぞく}と{非金属|ひきんぞく}の{間|あいだ}の、{階段|かいだん}のような{境界線|きょうかいせん}にあります。{金属|きんぞく}のように{光|ひか}ることもありますが、{非金属|ひきんぞく}のように{割|わ}れやすいです。いちばん{重要|じゅうよう}な{半金属|はんきんぞく}はケイ{素|そ}です。{電気|でんき}を{少|すこ}しだけ{通|とお}すので、コンピューターや{太陽電池|たいようでんち}に{使|つか}われます。'})
fix('s.formbar.1', explanation={
 'sv': 'Metaller är formbara. När man slår på en metall glider lagren av atomer förbi varandra, men de fria elektronerna håller ändå ihop dem. Därför kan man göra tunn folie, tråd och plåt av metall. Ett salt är inte formbart: det går sönder när man slår på det.',
 'ja': '{金属|きんぞく}は{加工|かこう}しやすい{材料|ざいりょう}です。{金属|きんぞく}をたたくと、{原子|げんし}の{層|そう}がずれますが、{自由電子|じゆうでんし}がそれでも{結|むす}びつけています。だから{金属|きんぞく}から{薄|うす}いホイル、{線|せん}、{板|いた}を{作|つく}ることができます。{塩|えん}は「formbar」ではなく、たたくと{割|わ}れます。'})
fix('s.spröd.2', explanation={
 'sv': 'Ett sprött material är ofta hårt, men det klarar inte slag. I stället för att böjas går det sönder i bitar, som glas, tallrikar och saltkristaller. Motsatsen är formbar, som metaller, som kan böjas och slås på utan att gå sönder.',
 'ja': '「spröd」な{材料|ざいりょう}は、{硬|かた}いことが{多|おお}いのですが、{衝撃|しょうげき}に{弱|よわ}く、{曲|ま}がらずに{粉々|こなごな}に{割|わ}れます。ガラス、お{皿|さら}、{塩|しお}の{結晶|けっしょう}などがそうです。{反対|はんたい}は「formbar」で、{金属|きんぞく}のように{曲|ま}げたりたたいたりしても{割|わ}れません。'})
fix('s.spröd.1', examples=[{'sv': 'Knäckebrödet är tunt och sprött.', 'ja': 'そのクネッケ（{薄|うす}い{堅焼|かたや}きパン）は{薄|うす}くてパリッとしています。'}])
fix('s.katalysator.1', examples=[
 {'sv': 'Bilens katalysator gör gaserna från motorn mindre farliga.', 'ja': '{車|くるま}の{触媒|しょくばい}（{触媒|しょくばい}コンバーター）は、エンジンから{出|で}るガスの{害|がい}を{少|すく}なくします。'},
 {'sv': 'Enzymer är katalysatorer i kroppen.', 'ja': '{酵素|こうそ}は{体|からだ}の{中|なか}の{触媒|しょくばい}です。'}],
 explanation={
 'sv': 'En katalysator hjälper en reaktion att komma igång lättare, så att den går snabbare. Efter reaktionen finns katalysatorn kvar och kan användas igen. Enzymerna i kroppen är katalysatorer. I vardagen betyder katalysator också den del i bilen där giftiga gaser från motorn blir mindre farliga med hjälp av särskilda metaller.',
 'ja': '{触媒|しょくばい}は、{反応|はんのう}が{始|はじ}まりやすくなるよう{助|たす}けて、{反応|はんのう}を{速|はや}くします。{反応|はんのう}の{後|あと}も{触媒|しょくばい}は{残|のこ}り、もう{一度|いちど}{使|つか}えます。{体|からだ}の{中|なか}の{酵素|こうそ}も{触媒|しょくばい}です。{日常|にちじょう}では、{特別|とくべつ}な{金属|きんぞく}を{使|つか}って、エンジンから{出|で}る{有毒|ゆうどく}なガスの{害|がい}を{減|へ}らす{車|くるま}の{部品|ぶひん}のことも「katalysator」と{言|い}います。'})
fix('s.katalysator.2', defSv='En del i bilen som gör de farligaste gaserna från motorn mindre giftiga.',
 defJa='エンジンから{出|で}るいちばん{有害|ゆうがい}なガスを、{害|がい}の{少|すく}ないものに{変|か}える{車|くるま}の{部品|ぶひん}。',
 examples=[{'sv': 'Någon hade tagit katalysatorn från bilen under natten.', 'ja': '{夜|よる}の{間|あいだ}に、{誰|だれ}かが{車|くるま}から{触媒|しょくばい}コンバーターを{持|も}ち{去|さ}っていました。'},
  {'sv': 'Katalysatorn innehåller små mängder av dyra metaller.', 'ja': '{触媒|しょくばい}コンバーターには、{高価|こうか}な{金属|きんぞく}が{少|すこ}し{含|ふく}まれています。'}])
reading = ('Grundämnenas tre familjer', [
 'Periodiska systemet ordnar alla grundämnen. När man ser på tabellen kan man dela in dem i metaller, icke-metaller och halvmetaller. Ordningen är så bra att forskare på 1800-talet kunde förutsäga grundämnen som ännu inte hade upptäckts.',
 'De flesta grundämnen är metaller. I mitten av tabellen finns övergångsmetallerna, till exempel järn, koppar, silver och guld. Metaller leder el och värme bra, och de har en typisk glans. De är också formbara: man kan böja dem och slå på dem utan att de går sönder. Vissa metaller används som katalysator, till exempel i bilar, där de gör giftiga gaser mindre farliga.',
 'Icke-metallerna står till höger i tabellen. Många av dem är gaser, som syre och kväve. De som är fasta, som kol och svavel, glänser oftast inte och är spröda.',
 'Mellan metallerna och icke-metallerna står halvmetallerna. Den viktigaste är kisel, som används i datorer och solceller.',
 'Längst till höger finns ädelgaserna. De reagerar nästan aldrig med andra ämnen. Den vanligaste ädelgasen i luften är argon, men den utgör bara knappt en procent av luften.'],
 [ch('q1', 'detail', 'Var i periodiska systemet står övergångsmetallerna?', ['I mitten', 'Längst till höger', 'Längst till vänster', 'Mellan halvmetallerna'],
     'I mitten av tabellen finns övergångsmetallerna, till exempel järn, koppar, silver och guld.', '{遷移金属|せんいきんぞく}は{周期表|しゅうきひょう}の{真|ま}ん{中|なか}にあります。'),
  ch('q2', 'usage', 'Vad betyder det att en metall är formbar?', ['Man kan böja den utan att den går sönder', 'Den går lätt sönder', 'Den leder inte el', 'Den reagerar aldrig'],
     'De är också formbara: man kan böja dem och slå på dem utan att de går sönder.', '「formbar」は、{曲|ま}げたりたたいたりしても{割|わ}れないという{意味|いみ}です。'),
  tf('q3', 'detail', 'Fasta icke-metaller, som kol och svavel, är oftast spröda.', True,
     'De som är fasta, som kol och svavel, glänser oftast inte och är spröda.', '{炭素|たんそ}や{硫黄|いおう}のような{固体|こたい}の{非金属|ひきんぞく}は、たいていもろいです。'),
  tf('q4', 'detail', 'Det finns mycket argon i luften.', False,
     'Den vanligaste ädelgasen i luften är argon, men den utgör bara knappt en procent av luften.', 'アルゴンは{空気|くうき}の1パーセント{弱|じゃく}しかありません。'),
  ch('q5', 'inference', 'Vad visar det att forskare kunde förutsäga nya grundämnen?', ['Att ordningen i tabellen är bra', 'Att alla grundämnen är metaller', 'Att ädelgaser reagerar lätt', 'Att kisel är en metall'],
     'Ordningen är så bra att forskare på 1800-talet kunde förutsäga grundämnen som ännu inte hade upptäckts.', '{周期表|しゅうきひょう}の{並|なら}べ{方|かた}がよくできているので、まだ{見|み}つかっていない{元素|げんそ}を{予測|よそく}できたのです。')])
conv = ('Ni pratar om metaller och andra grundämnen i vardagen.',
 ['Vilka metaller har du runt dig just nu?', 'Varför tror du att guld och silver har varit så viktiga för människor?',
  'Vilka saker gör man av glas, och varför inte av metall?', 'Vad vet du om hur man tar hand om gamla metaller i Japan?'])
fo(122, 'metaller-och-icke-metaller', 'Metaller och icke-metaller', '{金属|きんぞく}と{非金属|ひきんぞく}',
   'Lär dig förklara hur grundämnena delas in i metaller, icke-metaller och halvmetaller och vilka egenskaper som skiljer dem åt.',
   '{元素|げんそ}が{金属|きんぞく}、{非金属|ひきんぞく}、{半金属|はんきんぞく}にどう{分|わ}けられるか、そしてそれぞれを{区別|くべつ}する{性質|せいしつ}を{説明|せつめい}できるようになります。',
   'C1', reading, conv, tags=['natur', 'kemi', 'grundämnen'])
