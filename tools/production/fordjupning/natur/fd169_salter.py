import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
fix('s.konstgödsel.1', defSv='Näring för växter som har tillverkats i en fabrik, ofta som små korn.',
    defJa='{工場|こうじょう}で{作|つく}られた、{植物|しょくぶつ}のための{栄養|えいよう}。{小|ちい}さな{粒|つぶ}になっていることが{多|おお}い。',
    explanation={'sv': 'Konstgödsel tillverkas i fabrik och innehåller ämnen som växter behöver, till exempel kväve. Den verkar snabbt. Men om man använder för mycket kan näringen rinna ut i sjöar och hav. Därför väljer många hellre naturlig näring, som kompost.',
 'ja': '「konstgödsel」は{工場|こうじょう}で{作|つく}られ、{窒素|ちっそ}など{植物|しょくぶつ}に{必要|ひつよう}な{物質|ぶっしつ}が{入|はい}っています。{効|き}き{目|め}が{早|はや}いですが、{使|つか}いすぎると{栄養分|えいようぶん}が{湖|みずうみ}や{海|うみ}に{流|なが}れ{出|だ}すことがあります。そのため、{堆肥|たいひ}のような{自然|しぜん}の{肥料|ひりょう}を{選|えら}ぶ{人|ひと}も{多|おお}いです。'})
fix('s.njursten.1', defSv='En liten hård sten som kan bildas av ämnen i urinen och ge mycket ont.',
    defJa='{尿|にょう}の{中|なか}の{物質|ぶっしつ}からできることがある、ひどい{痛|いた}みのもとになる{小|ちい}さな{硬|かた}い{石|いし}。',
    explanation={'sv': 'Njursten är små stenar som bildas av ämnen i urinen. Så länge de ligger stilla märks de oftast inte. Men om en sten börjar röra sig nedåt gör det mycket ont i sidan eller ryggen. Många säger att de aldrig har haft så ont. Att dricka mycket vatten minskar risken.',
 'ja': '「njursten」は、{尿|にょう}の{中|なか}の{物質|ぶっしつ}からできる{小|ちい}さな{石|いし}です。じっとしている{間|あいだ}は、たいてい{気|き}づきません。でも{石|いし}が{下|した}へ{動|うご}き{始|はじ}めると、{脇腹|わきばら}や{背中|せなか}がひどく{痛|いた}みます。これほど{痛|いた}かったことはないと{言|い}う{人|ひと}も{多|おお}いです。{水|みず}をたくさん{飲|の}むとリスクが{下|さ}がります。'})
reading = ('Salter omkring oss', [
 'Inom kemin är ett salt ett ämne som består av positiva och negativa joner. Det mest kända saltet är koksalt, som vi har i maten. Kemiskt heter det natriumklorid. Havsvatten innehåller ungefär 35 gram salt per liter, och det mesta är koksalt.',
 'När man rör ner salt i vatten kan man inte längre se det. Det bildas en lösning. Men vatten kan inte ta emot hur mycket salt som helst. Till slut blir lösningen mättad, och saltet som man häller i ligger kvar på botten. Om vattnet sedan får avdunsta, kristalliserar saltet. Så får man fram salt ur havsvatten.',
 'Alla salter löser sig inte lika lätt. Kopparsulfat löser sig bra och gör vattnet blått. I skolan odlar man ofta stora blå kristaller av det. Kalciumkarbonat löser sig däremot nästan inte alls i vatten. Det finns i kalksten och marmor, och det är också den vita kalken i vattenkokaren.',
 'Många salter är mineral, alltså fasta ämnen som har bildats i naturen. Andra tillverkas i fabriker. Konstgödsel består till stor del av salter med kväve, som växterna behöver för att växa.',
 'Salter kan också bildas i kroppen. Om urinen innehåller mycket av vissa ämnen kan de bilda en njursten. Det gör mycket ont, och läkare säger att man ska dricka mycket vatten för att minska risken.',
 'Salter har oftast ingen lukt. Det som doftar när man går längs havet är alltså inte saltet själv, utan andra ämnen från alger och små djur i vattnet.'],
 [ch('q1', 'detail', 'Vad heter koksalt kemiskt?', ['Natriumklorid', 'Kalciumkarbonat', 'Kopparsulfat', 'Kväve'],
     'Kemiskt heter det natriumklorid.', '{食塩|しょくえん}の{化学的|かがくてき}な{名前|なまえ}は{塩化|えんか}ナトリウムです。'),
  tf('q2', 'detail', 'En mättad lösning kan ta emot mer salt.', False,
     'Till slut blir lösningen mättad, och saltet som man häller i ligger kvar på botten.', '{飽和|ほうわ}した{溶液|ようえき}にはそれ{以上|いじょう}{塩|しお}が{溶|と}けず、{底|そこ}に{残|のこ}ります。'),
  ch('q3', 'usage', 'Vilket ord passar? ”När vattnet avdunstar … saltet.”', ['kristalliserar', 'doftar', 'löser', 'växer'],
     'Om vattnet sedan får avdunsta, kristalliserar saltet.', '{水|みず}が{蒸発|じょうはつ}すると、{塩|しお}は{結晶|けっしょう}になります。'),
  ch('q4', 'inference', 'Varför ligger det kalk kvar i vattenkokaren?', ['Kalciumkarbonat löser sig nästan inte i vatten', 'Kalk doftar starkt', 'Vattnet innehåller koksalt', 'Kalk är ett konstgödsel'],
     'Kalciumkarbonat löser sig däremot nästan inte alls i vatten.', '{炭酸|たんさん}カルシウムは{水|みず}にほとんど{溶|と}けないので、ケトルに{残|のこ}ります。'),
  tf('q5', 'inference', 'Lukten vid havet kommer inte från saltet.', True,
     'Det som doftar när man går längs havet är alltså inte saltet själv, utan andra ämnen från alger och små djur i vattnet.', '{海辺|うみべ}のにおいは{塩|しお}ではなく、{藻|も}や{小|ちい}さな{生|い}き{物|もの}から{出|で}る{物質|ぶっしつ}のにおいです。')])
conv = ('Ni pratar om salter i köket, i naturen och i kroppen.',
 ['Hur mycket salt använder du när du lagar mat?', 'Har du sett salt kristallisera, till exempel på stranden eller i köket?',
  'Hur tar man bort kalk i en vattenkokare där du bor?', 'Är det bra eller dåligt att bönder använder konstgödsel? Varför?'])
fd(169, 'salter', 'Salter', '{塩|えん}（{化学|かがく}）',
   'Lär dig förklara vad ett salt är, beskriva hur salter löser sig och kristalliserar och ge exempel på salter i köket, i naturen och i kroppen.',
   '{化学|かがく}でいう{塩|えん}とは{何|なに}かを{説明|せつめい}し、{塩|えん}が{溶|と}けたり{結晶|けっしょう}になったりする{様子|ようす}を{描写|びょうしゃ}し、{台所|だいどころ}や{自然|しぜん}、{体|からだ}の{中|なか}の{塩|えん}の{例|れい}を{挙|あ}げられるようになります。',
   'B2', reading, conv, tags=['kemi', 'salter'])
