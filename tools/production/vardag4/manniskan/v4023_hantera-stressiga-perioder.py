import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v4 import *
fix('s.förtrolig.1', synonyms=[{'senseId': 's.öppenhjärtig.1', 'relation': 'related'}], usageNote={'sv': 'Öppen beskriver en person som berättar mycket om sig själv, ibland för alla. Förtrolig handlar om att det man säger stannar mellan några som litar på varandra.',
    'ja': '「öppen」は、{自分|じぶん}のことをたくさん、ときには{誰|だれ}にでも{話|はな}す{人|ひと}のことです。「förtrolig」は、{話|はな}したことが{信頼|しんらい}し{合|あ}う{人|ひと}たちの{間|あいだ}にとどまることです。'})
fix('s.diskret.2', explanation={'sv': 'En diskret person berättar inte vidare det som andra har sagt i förtroende, och hen pratar inte högt om andras privata saker. Många yrken kräver att man är diskret, till exempel läkare och präster. Man kan också fråga något diskret, alltså så att andra inte märker det.',
    'ja': '「diskret」な{人|ひと}は、{打|う}ち{明|あ}けられたことをほかの{人|ひと}に{話|はな}さず、{他人|たにん}のプライベートなことを{大声|おおごえ}で{話|はな}したりしません。{医師|いし}や{牧師|ぼくし}など、{口|くち}の{堅|かた}さが{求|もと}められる{職業|しょくぎょう}はたくさんあります。「diskret」に{聞|き}く、つまりほかの{人|ひと}に{気|き}づかれないように{聞|き}く、という{使|つか}い{方|かた}もあります。'})
reading = ('En hektisk höst', [
 'Anna har två barn, ett och fyra år gamla. Hon och hennes man Per arbetar båda heltid. Hösten har varit hektisk: barnen har varit sjuka, Per har fått ett nytt jobb och Anna har fullt upp på kontoret.',
 'En kväll ringer hon sin gamla vän Karin. De har ett långt och förtroligt samtal. – Jag sliter hårt varje dag, säger Anna, men det känns ändå som om jag aldrig blir klar. Jag sover för lite och är arg på alla.',
 'Karin lyssnar. Hon har själv tre barn och vet hur det är. – Småbarnsåren är en stor påfrestning för många, säger hon. Det är inte konstigt att du är trött. Men du måste prioritera bort något. Allt kan inte vara lika viktigt.',
 '– Gör en sak i taget, säger Karin. Skriv en lista och välj det viktigaste. Och försök hålla huvudet kallt när det blir mycket. Det blir lättare när barnen blir större.',
 'Anna känner sig lugnare efter samtalet. Hon vet att Karin är diskret och inte berättar för någon annan. Nästa dag säger Anna nej till en extra uppgift på jobbet, och på kvällen går hon och lägger sig tidigt.'],
 [ch('q1', 'detail', 'Varför har hösten varit hektisk för Anna?', ['Barnen har varit sjuka och hon har mycket på jobbet.', 'Hon har flyttat till en ny stad.', 'Hon har börjat studera.', 'Hon har varit på en lång resa.'],
     'Hösten har varit hektisk: barnen har varit sjuka, Per har fått ett nytt jobb och Anna har fullt upp på kontoret.', '{子|こ}どもが{病気|びょうき}になり、ペールは{新|あたら}しい{仕事|しごと}を{始|はじ}め、アンナも{会社|かいしゃ}で{手|て}いっぱいでした。'),
  tf('q2', 'detail', 'Karin har inga egna barn.', False,
     'Hon har själv tre barn och vet hur det är.', 'カリンにも{子|こ}どもが3{人|にん}いて、{大変|たいへん}さが{分|わ}かります。'),
  ch('q3', 'usage', 'Vad menar Karin med att Anna ska prioritera bort något?', ['Hon ska välja att inte göra vissa saker just nu.', 'Hon ska göra allt snabbare.', 'Hon ska byta jobb.', 'Hon ska be Per göra allt.'],
     'Men du måste prioritera bort något.', '「prioritera bort」は、{今|いま}はほかのことが{大事|だいじ}なので、あることをしないと{決|き}めることです。'),
  ch('q4', 'usage', 'Varför kan Anna berätta allt för Karin?', ['Karin är diskret.', 'Karin är läkare.', 'Karin har fullt upp.', 'Karin bor nära.'],
     'Hon vet att Karin är diskret och inte berättar för någon annan.', 'カリンは{口|くち}が{堅|かた}く、ほかの{人|ひと}に{話|はな}さないと{分|わ}かっているからです。'),
  tf('q5', 'inference', 'Anna följer Karins råd redan nästa dag.', True,
     'Nästa dag säger Anna nej till en extra uppgift på jobbet, och på kvällen går hon och lägger sig tidigt.', '{次|つぎ}の{日|ひ}、{仕事|しごと}の{追加|ついか}の{仕事|しごと}を{断|ことわ}り、{夜|よる}は{早|はや}く{寝|ね}ました。カリンの{助言|じょげん}どおりです。')])
conv = ('Ni pratar om stressiga perioder i livet och om vad som hjälper.',
 ['När i livet har du haft det mest hektiskt?', 'Vad prioriterar du bort när du har fullt upp?',
  'Vem pratar du med när du behöver ett förtroligt samtal?', 'Hur gör du för att hålla huvudet kallt?'])
v4(23, 'hantera-stressiga-perioder', 'Hantera stressiga perioder', '{忙|いそが}しい{時期|じき}を{乗|の}り{切|き}る',
   'Lär dig berätta om en stressig tid i livet, ge råd om hur man klarar den och prata förtroligt med en vän.',
   '{人生|じんせい}の{忙|いそが}しい{時期|じき}について{話|はな}し、それを{乗|の}り{切|き}る{方法|ほうほう}をアドバイスし、{友|とも}だちと{打|う}ち{解|と}けて{話|はな}せるようになります。',
   'B2', reading, conv, tags=['vardag', 'stress', 'relationer'])
