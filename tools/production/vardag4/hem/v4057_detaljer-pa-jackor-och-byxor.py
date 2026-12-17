import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v4 import *
reading = ('Jackor till hela familjen', [
 'Det börjar bli kallt, och Jonas och Lena ska köpa nya vinterkläder. Deras dotter Elin är fem år och har vuxit ur sin gamla jacka. I affären hittar de en röd jacka som är fodrad med mjukt foder. Den är både varm och lätt.',
 'Jackan har inga knappar. I stället har den tryckknappar som Elin kan stänga själv. Det finns också en dragsko i huvan, så att den sitter bättre när det blåser. Elins nya byxor har resår i midjan och kardborreband nere vid foten, så att snön inte kommer in.',
 'Jonas provar en mörkblå kappa till jobbet. Den har stora fickor med ficklock, så att mobilen inte ramlar ut. Men ett av knapphålen är för litet, och knappen går inte igenom. – Ta en annan, säger Lena.',
 'Lena hittar en gammal kavaj från åttiotalet i ett hörn. Den har stora axelvaddar och ser rolig ut. Hon skrattar och hänger tillbaka den.',
 'Till sist ser Elin en tröja med paljetter som glittrar när hon rör den. – Får jag den till julen? frågar hon. Jonas och Lena tittar på varandra och säger ja.'],
 [ch('q1', 'detail', 'Hur stänger man Elins nya jacka?', ['Med tryckknappar', 'Med vanliga knappar', 'Med kardborreband', 'Med en dragsko'],
     'I stället har den tryckknappar som Elin kan stänga själv.', 'エリンのジャケットはスナップボタンで{閉|し}めます。'),
  ch('q2', 'usage', 'Vad är ett ficklock till för?', ['Att täcka fickan så att saker inte ramlar ut', 'Att göra fickan större', 'Att göra kappan varmare', 'Att stänga huvan'],
     'Den har stora fickor med ficklock, så att mobilen inte ramlar ut.', 'ポケットのふたは、{中|なか}のものが{落|お}ちないように{覆|おお}うものです。'),
  tf('q3', 'detail', 'Jonas köper kappan direkt.', False,
     'Men ett av knapphålen är för litet, och knappen går inte igenom.', 'ボタン{穴|あな}が{小|ちい}さすぎて、ボタンが{通|とお}りません。'),
  tf('q4', 'inference', 'Byxorna gör att Elins fötter blir torra i snön.', True,
     'Elins nya byxor har resår i midjan och kardborreband nere vid foten, så att snön inte kommer in.', '{足首|あしくび}のマジックテープで{雪|ゆき}が{入|はい}らないので、{足|あし}がぬれません。'),
  ch('q5', 'inference', 'Varför tycker Lena att kavajen är rolig?', ['Den har stora axelvaddar.', 'Den har paljetter.', 'Den är för liten.', 'Den saknar knappar.'],
     'Den har stora axelvaddar och ser rolig ut.', '{大|おお}きな{肩|かた}パッドがあって、おもしろく{見|み}えるからです。')])
conv = ('Ni pratar om detaljer på kläder.',
 ['Vilka detaljer tycker du är viktiga på en vinterjacka?', 'Har du kläder med paljetter? När har du dem på dig?',
  'Vad är bättre för barn: knappar, tryckknappar eller kardborreband?', 'Vilka kläder var populära när du var liten?'])
v4(57, 'detaljer-pa-jackor-och-byxor', 'Detaljer på jackor och byxor', 'ジャケットとズボンの{細部|さいぶ}',
   'Lär dig beskriva hur en jacka eller ett par byxor ser ut och fungerar, från foder till knappar.',
   '{裏地|うらじ}からボタンまで、ジャケットやズボンの{作|つく}りや{使|つか}い{方|かた}を{説明|せつめい}できるようになります。',
   'B1', reading, conv, tags=['vardag', 'kläder', 'detaljer'])
