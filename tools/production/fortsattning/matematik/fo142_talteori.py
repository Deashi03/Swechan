import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fo import *
fix('s.minsta-gemensamma-multipel.1', explanation={
 'sv': 'Man använder den när två saker händer om och om igen i olika takt och man vill veta när de händer samtidigt. Om en buss går var fjärde minut och en annan var sjätte minut, går de samtidigt var 12:e minut. Man använder den också när man lägger ihop bråk med olika nämnare.',
 'ja': '{二|ふた}つのことが{違|ちが}うペースでくり{返|かえ}されるとき、いつ{同時|どうじ}に{起|お}こるかを{知|し}りたい{場合|ばあい}に{使|つか}います。4{分|ふん}ごとに{出|で}るバスと6{分|ふん}ごとに{出|で}るバスは、12{分|ふん}ごとに{同時|どうじ}に{出発|しゅっぱつ}します。{分母|ぶんぼ}の{違|ちが}う{分数|ぶんすう}を{足|た}すときにも{使|つか}います。'})
fix('s.topologi.1',
 defSv='Den del av matematiken som studerar vad som inte ändras när man drar ut eller böjer en form, så länge man inte klipper eller limmar.',
 explanation={
 'sv': 'I topologi spelar längder och vinklar ingen roll. Det som räknas är till exempel hur många hål en sak har och vilka delar som hänger ihop. Därför säger man på skämt att man i topologi inte kan skilja en kaffekopp från en munk: båda har ett hål. Topologi används bland annat i fysik och när man ritar kartor över nät av kablar och vägar.',
 'ja': '{位相幾何学|いそうきかがく}では、{長|なが}さや{角度|かくど}は{関係|かんけい}ありません。{大切|たいせつ}なのは、{穴|あな}がいくつあるか、どの{部分|ぶぶん}がつながっているか、といったことです。そのため「トポロジーの{専門家|せんもんか}にはコーヒーカップとドーナツの{区別|くべつ}がつかない」という{冗談|じょうだん}があります。どちらも{穴|あな}が{一|ひと}つだからです。{物理学|ぶつりがく}や、ケーブルや{道路|どうろ}の{網|あみ}の{地図|ちず}を{描|か}くときなどに{使|つか}われます。'})
reading = ('Talens hemligheter', [
 'Talteori handlar om heltal och hur de hänger ihop. Ett primtal har bara två delare: 1 och talet självt, som 2, 3, 5, 7 och 11. Tal som 9 och 12 är sammansatta tal. Varje sammansatt tal har en primtalsfaktorisering, till exempel 60 = 2 · 2 · 3 · 5.',
 'Det finns enkla knep. Siffersumman av 471 är 4 + 7 + 1 = 12. Eftersom 3 går jämnt upp i 12, går 3 också jämnt upp i 471. Och mycket riktigt: 471 = 3 · 157.',
 'Talteori finns också i vardagen. Om man har 12 onigiri och 18 kakor och vill lägga dem på så många likadana tallrikar som möjligt, behöver man den största gemensamma delaren till 12 och 18. Den är 6. Om en buss går var fjärde minut och en annan var sjätte, går de samtidigt var 12:e minut, eftersom 12 är den minsta gemensamma multipeln av 4 och 6.',
 'Redan för mer än 2 000 år sedan visade man i Grekland att det finns oändligt många primtal. Men ingen vet om det finns oändligt många tvillingprimtal, som 11 och 13. I klockaritmetik är 10 + 5 = 3, eftersom man bara tittar på resten när man delar med 12.',
 'En helt annan del av matematiken är topologi. Där spelar längder ingen roll, bara hur många hål en sak har. En kaffekopp och en munk har båda ett hål och räknas därför som samma form.'],
 [ch('q1', 'detail', 'Hur många delare har ett primtal?', ['Två', 'En', 'Tre', 'Många'],
     'Ett primtal har bara två delare: 1 och talet självt, som 2, 3, 5, 7 och 11.', '{素数|そすう}の{約数|やくすう}は、1とその{数|かず}{自身|じしん}の2つだけです。'),
  ch('q2', 'usage', 'Varför går 3 jämnt upp i 471?', ['Siffersumman 12 går att dela med 3', 'Talet slutar på 1', '471 är ett primtal', '4 och 7 är udda'],
     'Eftersom 3 går jämnt upp i 12, går 3 också jämnt upp i 471.', '{各位|かくい}の{数字|すうじ}の{和|わ}12が3で{割|わ}り{切|き}れるので、471も3で{割|わ}り{切|き}れます。'),
  ch('q3', 'detail', 'Hur ofta går de två bussarna samtidigt?', ['Var 12:e minut', 'Var fjärde minut', 'Var sjätte minut', 'Var 24:e minut'],
     'Om en buss går var fjärde minut och en annan var sjätte, går de samtidigt var 12:e minut, eftersom 12 är den minsta gemensamma multipeln av 4 och 6.', '4と6の{最小公倍数|さいしょうこうばいすう}は12なので、12{分|ふん}ごとに{同時|どうじ}に{出|で}ます。'),
  tf('q4', 'detail', 'Man vet säkert att det finns oändligt många tvillingprimtal.', False,
     'Men ingen vet om det finns oändligt många tvillingprimtal, som 11 och 13.', '{双子素数|ふたごそすう}が{無限|むげん}にあるかどうかは、まだわかっていません。'),
  tf('q5', 'inference', 'I topologi räknas en kaffekopp och en munk som samma form.', True,
     'En kaffekopp och en munk har båda ett hål och räknas därför som samma form.', 'どちらも{穴|あな}が{一|ひと}つなので、トポロジーでは{同|おな}じ{形|かたち}とみなされます。')])
conv = ('Ni pratar om tal och mönster i vardagen.',
 ['Vilket tal tycker du om, och varför?', 'Kan du hitta på ett problem där man behöver den största gemensamma delaren?',
  'Var använder du klockaritmetik i vardagen utan att tänka på det?', 'Vilka saker hemma har ett hål, som en kaffekopp?'])
fo(142, 'talteori', 'Talteori', '{整数論|せいすうろん}',
   'Lär dig beskriva hur heltal är byggda av primtal, använda några enkla knep och regler om delare och förklara några kända frågor i matematiken.',
   '{整数|せいすう}が{素数|そすう}からどのようにできているかを{説明|せつめい}し、{約数|やくすう}についての{簡単|かんたん}な{方法|ほうほう}や{規則|きそく}を{使|つか}い、{数学|すうがく}の{有名|ゆうめい}な{問題|もんだい}をいくつか{説明|せつめい}できるようになります。',
   'C1', reading, conv, tags=['matematik', 'talteori'])
