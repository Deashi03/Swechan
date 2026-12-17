import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v3 import *
reading = ('Ingrid och Albin', [
 'Ingrid är 78 år och ensamboende sedan hennes man dog. Hon har svårt att gå, och på vintern går hon nästan aldrig ut. Hon har blivit isolerad. Hon har en katt, men ett sällskapsdjur kan inte prata.',
 'Hennes barnbarn Albin är sexton. Han är mitt i en tonårsrevolt. Han säger emot sina föräldrar, och efter skolan brukar han stänga in sig på sitt rum. Hans mamma är orolig. – Han har börjat dra sig undan, säger hon.',
 'En dag får Albin en uppgift i skolan: han ska intervjua en äldre person. Han ringer till mormor. Hon blir så glad att hon nästan gråter.',
 'Albin kommer till Ingrid varje tisdag. De pratar om hur det var när hon var ung. – Det är ofrivillig ensamhet, säger Ingrid en dag. Jag har inte valt att vara ensam. Man kan känna sig ensam i en stad full av människor.',
 'Albin hittar en mötesplats för äldre på biblioteket. Där är det kaffe och samvaro varje torsdag. Nu går Ingrid dit, och Albin följer ibland med. – Hon är gladare nu, säger Albins mamma. Och Albin också.',
 ], [
  ch('q1', 'detail', 'Varför har Ingrid blivit isolerad?', ['Hon har svårt att gå och går nästan aldrig ut på vintern.', 'Hon bor på en ö.', 'Hon vill inte träffa någon.', 'Hon har flyttat till en ny stad.'],
     'Hon har svårt att gå, och på vintern går hon nästan aldrig ut.', '{歩|ある}くのが{大変|たいへん}で、{冬|ふゆ}はほとんど{外|そと}に{出|で}ないからです。'),
  tf('q2', 'detail', 'Albin brukar stänga in sig på sitt rum efter skolan.', True,
     'Han säger emot sina föräldrar, och efter skolan brukar han stänga in sig på sitt rum.', '{放課後|ほうかご}は{自分|じぶん}の{部屋|へや}に{閉|と}じこもります。'),
  ch('q3', 'usage', 'Vad menar Ingrid med ”ofrivillig ensamhet”?', ['Att hon inte har valt att vara ensam', 'Att hon tycker om att vara ensam', 'Att hon bor med sin katt', 'Att hon inte vill träffa Albin'],
     'Jag har inte valt att vara ensam.', '「ofrivillig」は「{自分|じぶん}で{選|えら}んだのではない」という{意味|いみ}です。'),
  ch('q4', 'detail', 'Vad finns på biblioteket varje torsdag?', ['Kaffe och samvaro för äldre', 'En kurs för tonåringar', 'En läkare', 'En bokrea'],
     'Där är det kaffe och samvaro varje torsdag.', '{毎週|まいしゅう}{木曜日|もくようび}に、コーヒーを{飲|の}んで{交流|こうりゅう}する{時間|じかん}があります。'),
  tf('q5', 'inference', 'Träffarna med mormor är bra också för Albin.', True,
     'Och Albin också.', 'アルビンのお{母|かあ}さんは、アルビンも{前|まえ}より{元気|げんき}になったと{言|い}っています。'),
 ])
conv = ('Ni pratar om ensamhet och om att hitta gemenskap.',
 ['När har du känt dig ensam?', 'Var kan man träffa nya människor där du bor?', 'Tror du att ett sällskapsdjur kan hjälpa mot ensamhet?', 'Är ofrivillig ensamhet ett problem i Japan också?'])
v3(179, 'ensamhet-och-gemenskap', 'Ensamhet och gemenskap', '{孤独|こどく}とつながり',
   'Lär dig prata om att känna sig ensam och om att dra sig undan, och berätta var och hur man kan hitta gemenskap med andra.',
   '{寂|さび}しさや{人|ひと}を{避|さ}けることについて{話|はな}し、どこでどうやってほかの{人|ひと}とのつながりを{見|み}つけられるかを{説明|せつめい}できるようになります。',
   'B1', reading, conv, tags=['människan', 'relationer', 'äldre'])
