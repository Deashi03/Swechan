import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fo import *
fix('s.isolator.1', usageNote={
 'sv': 'Motsatsen är en ledare, som leder el bra. Om material som håller kvar värmen i en vägg använder man ett annat ord.',
 'ja': '{反対|はんたい}は、{電気|でんき}をよく{通|とお}す「ledare（{導体|どうたい}）」です。{壁|かべ}の{中|なか}で{熱|ねつ}を{逃|に}がさない{材料|ざいりょう}には、{別|べつ}の{言葉|ことば}を{使|つか}います。'})
fix('s.isolator.2', defSv='En sak av glas eller plast som håller fast en kabel för el på en stolpe, utan att strömmen kommer ner i stolpen.',
 defJa='{電柱|でんちゅう}などに{電線|でんせん}を{取|と}り{付|つ}けるための、ガラスやプラスチックでできた{部品|ぶひん}。{電気|でんき}が{柱|はしら}に{流|なが}れないようにする。',
 examples=[{'sv': 'En man byter en trasig isolator högst upp i stolpen.', 'ja': '{男|おとこ}の{人|ひと}が{電柱|でんちゅう}のいちばん{上|うえ}で{壊|こわ}れた{碍子|がいし}を{取|と}り{替|か}えます。'},
  {'sv': 'På de stora stolparna för el hänger isolatorerna i långa kedjor.', 'ja': '{大|おお}きな{送電|そうでん}{用|よう}の{鉄塔|てっとう}では、{碍子|がいし}が{長|なが}い{列|れつ}になってぶら{下|さ}がっています。'}])
fix('s.kvicksilver.1', explanation={
 'sv': 'Kvicksilver är den enda metall som är flytande när det är vanlig temperatur i rummet. Den är mycket tung och ser ut som silver. Förr använde man kvicksilver i termometrar och andra mätare, men i dag är det förbjudet i Sverige, eftersom kvicksilver är giftigt.',
 'ja': '「kvicksilver」は、ふつうの{室温|しつおん}で{液体|えきたい}である{唯一|ゆいいつ}の{金属|きんぞく}です。とても{重|おも}く、{銀|ぎん}のように{見|み}えます。{昔|むかし}は{温度計|おんどけい}などの{計器|けいき}に{使|つか}われていましたが、{毒|どく}があるので、{今|いま}スウェーデンでは{禁止|きんし}されています。'})
fix('s.lättmetall.1', explanation={
 'sv': 'En lättmetall är en metall som väger lite för sin storlek, till exempel aluminium och titan. Man använder lättmetaller när något ska vara starkt men inte tungt, som i flygplan, cyklar och bilar. Motsatsen är en tungmetall, som kvicksilver.',
 'ja': '「lättmetall（{軽金属|けいきんぞく}）」は、{大|おお}きさのわりに{軽|かる}い{金属|きんぞく}で、アルミニウムやチタンなどがあります。{飛行機|ひこうき}、{自転車|じてんしゃ}、{車|くるま}のように、{丈夫|じょうぶ}で、しかも{重|おも}くないことが{必要|ひつよう}なものに{使|つか}われます。{反対|はんたい}は{水銀|すいぎん}のような{重金属|じゅうきんぞく}です。'})
fix('s.tungmetall.1', defSv='En tung metall som kan vara giftig, till exempel kvicksilver.',
 defJa='{水銀|すいぎん}など、{毒|どく}になることがある{重|おも}い{金属|きんぞく}。',
 explanation={
 'sv': 'Tungmetaller är metaller som är tunga, till exempel kvicksilver. Många av dem är giftiga redan i små mängder. De försvinner aldrig från naturen, utan stannar kvar i jorden och i vattnet och kan samlas i växter, djur och människor.',
 'ja': '「tungmetaller」は、{水銀|すいぎん}のような{重|おも}い{金属|きんぞく}です。その{多|おお}くは、{少|すこ}しの{量|りょう}でも{有毒|ゆうどく}です。{自然|しぜん}の{中|なか}から{消|き}えることはなく、{土|つち}や{水|みず}に{残|のこ}り、{植物|しょくぶつ}や{動物|どうぶつ}、{人|ひと}の{体|からだ}にたまることがあります。'})
fix('s.korrodera.1', explanation={
 'sv': 'Att korrodera betyder att en metall långsamt förstörs. Järn som korroderar blir brunt och kan till slut falla sönder helt. Guld korroderar inte. Ordet används mest av forskare. I vardagen säger man oftast att något rostar.',
 'ja': '「korrodera」は、{金属|きんぞく}がゆっくり{傷|いた}んでいくことです。{腐食|ふしょく}した{鉄|てつ}は{茶色|ちゃいろ}くなり、{最後|さいご}にはぼろぼろになってしまうこともあります。{金|きん}は{腐食|ふしょく}しません。{主|おも}に{研究者|けんきゅうしゃ}が{使|つか}う{言葉|ことば}で、ふだんは「rostar（さびる）」と{言|い}うことが{多|おお}いです。'})
fix('s.kontaktyta.1', examples=[
 {'sv': 'Små pinnar har större kontaktyta än en stor bit trä och brinner snabbare.', 'ja': '{細|ほそ}い{枝|えだ}は{大|おお}きな{木|き}の{塊|かたまり}より{接触面積|せっしょくめんせき}が{大|おお}きいので、{速|はや}く{燃|も}えます。'},
 {'sv': 'Om man maler kaffebönorna blir kontaktytan större.', 'ja': 'コーヒー{豆|まめ}をひくと、{接触面積|せっしょくめんせき}が{大|おお}きくなります。'}])
reading = ('Olika metaller för olika uppgifter', [
 'Metaller används till många saker i vardagen, eftersom de har olika egenskaper. Alla metaller är bra ledare för el och värme. Därför är sladdar gjorda av koppar. Runt kopparn sitter plast, som är en isolator, så att man inte får en stöt när man tar i sladden.',
 'Aluminium är en lättmetall. Den väger lite men är ändå stark, och därför används den i cyklar och flygplan. Stål är järn med lite kol i. Det är mycket starkt och används i allt från knivar till broar och höga hus.',
 'Kvicksilver är en tungmetall. Den är flytande och mycket giftig. Förr fanns kvicksilver i termometrar, men i dag är det förbjudet i Sverige. Tungmetaller får aldrig slängas i naturen, eftersom de stannar kvar där i mycket lång tid.',
 'Järn och stål korroderar i vatten och luft, och det bildas rost. Små bitar av järn rostar snabbare än en stor bit, eftersom kontaktytan mot luft och vatten är större. Salt på vägarna gör också att bilar rostar snabbare på vintern.',
 'Ädelmetaller, som guld och silver, korroderar nästan inte alls. En ring av guld kan ligga i jorden i tusen år och ändå se ut som ny. Därför har människor alltid gjort smycken och mynt av ädelmetaller.'],
 [ch('q1', 'detail', 'Varför sitter det plast runt kopparn i en sladd?', ['Plasten är en isolator', 'Plasten är en bra ledare', 'Plasten gör sladden tyngre', 'Plasten stoppar rost'],
     'Runt kopparn sitter plast, som är en isolator, så att man inte får en stöt när man tar i sladden.', 'プラスチックは{絶縁体|ぜつえんたい}なので、コードに{触|さわ}っても{感電|かんでん}しません。'),
  ch('q2', 'usage', 'Vilken metall är en lättmetall?', ['Aluminium', 'Kvicksilver', 'Guld', 'Järn'],
     'Aluminium är en lättmetall.', 'アルミニウムは{軽金属|けいきんぞく}です。'),
  tf('q3', 'detail', 'Det är tillåtet att ha kvicksilver i termometrar i Sverige i dag.', False,
     'Förr fanns kvicksilver i termometrar, men i dag är det förbjudet i Sverige.', '{今|いま}スウェーデンでは、{温度計|おんどけい}に{水銀|すいぎん}を{使|つか}うことは{禁止|きんし}されています。'),
  ch('q4', 'inference', 'Varför rostar små bitar av järn snabbare än en stor bit?', ['Kontaktytan är större', 'De är tyngre', 'De innehåller guld', 'De är isolatorer'],
     'Små bitar av järn rostar snabbare än en stor bit, eftersom kontaktytan mot luft och vatten är större.', '{小|ちい}さく{分|わ}かれていると、{空気|くうき}や{水|みず}との{接触面積|せっしょくめんせき}が{大|おお}きくなるからです。'),
  tf('q5', 'inference', 'Guld är bra för smycken eftersom det nästan inte korroderar.', True,
     'Ädelmetaller, som guld och silver, korroderar nästan inte alls.', '{金|きん}はほとんど{腐食|ふしょく}しないので、{長|なが}い{間|あいだ}きれいなままです。')])
conv = ('Ni pratar om metaller som ni använder varje dag.',
 ['Vilka saker av metall använder du varje dag?', 'Har du sett mycket rost på bilar eller cyklar? Varför tror du att det blev så?',
  'Hur slänger man gamla termometrar och batterier där du bor?', 'Har du något smycke av guld eller silver som är viktigt för dig?'])
fo(129, 'metaller-i-vardagen', 'Metaller i vardagen', '{身|み}の{回|まわ}りの{金属|きんぞく}',
   'Lär dig beskriva vad olika metaller används till, varför vissa metaller är farliga och varför järn rostar men inte guld.',
   'いろいろな{金属|きんぞく}が{何|なに}に{使|つか}われるか、なぜ{危険|きけん}な{金属|きんぞく}があるのか、そしてなぜ{鉄|てつ}はさびて{金|きん}はさびないのかを{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['natur', 'kemi', 'metaller'])
