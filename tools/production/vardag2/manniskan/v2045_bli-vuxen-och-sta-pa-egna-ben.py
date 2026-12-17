import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v2 import *

fix('s.mognad.1', usageNote={'sv': 'Mognad handlar om hur man tänker och tar ansvar. Självständighet handlar om att klara sig och bestämma själv. Man kan klara sig själv utan att visa stor mognad.',
    'ja': '「mognad」は、{考|かんが}え{方|かた}や{責任|せきにん}の{取|と}り{方|かた}についての{言葉|ことば}です。「självständighet（{自立|じりつ}）」は、{自分|じぶん}でやっていき、{自分|じぶん}で{決|き}めることです。{自分|じぶん}でやっていけても、{成熟|せいじゅく}しているとはかぎりません。'})

reading = ('Majas frihet', [
 'Maja är sexton år och vill ha mer självständighet. Hon vill bestämma själv när hon kommer hem på kvällen. Hennes mamma Lena tycker att det är svårt att släppa taget.',
 '– Du är lite överbeskyddande, säger Lenas vän Karin. Det är normalt att tonåringar vill frigöra sig från sina föräldrar. Ni har ju en trygg anknytning sedan hon var liten. Hon kommer inte att försvinna.',
 'Lena och Maja gör upp en plan. Hemma ska det vara frihet under ansvar. Maja får vara ute längre på helgen, men hon måste passa tider och skicka ett meddelande om hon blir sen.',
 'I två månader sköter sig Maja mycket bra. Men en lördag kommer hon hem två timmar för sent och svarar inte i telefonen. Lena är först rädd och sedan arg. Maja får utegångsförbud i en vecka.',
 'Nästa dag ber Maja om ursäkt. Hon säger att hon förstår varför mamma blev orolig. Lena blir glad över hennes mognad. – Snart flyttar du hemifrån och står på egna ben, säger hon. Det är bra att vi övar nu.',
 ], [
  ch('q1', 'detail', 'Vad vill Maja bestämma själv?', ['När hon kommer hem på kvällen', 'Vad familjen ska äta', 'Vilken skola hon ska gå i', 'När hon ska flytta'],
     'Hon vill bestämma själv när hon kommer hem på kvällen.', 'マヤは、{夜|よる}{何時|なんじ}に{帰|かえ}るかを{自分|じぶん}で{決|き}めたいと{思|おも}っています。'),
  ch('q2', 'usage', 'Vad menar Karin när hon säger att Lena är ”överbeskyddande”?', ['Lena skyddar Maja för mycket.', 'Lena är för sträng mot sig själv.', 'Lena bryr sig inte om Maja.', 'Lena arbetar för mycket.'],
     '– Du är lite överbeskyddande, säger Lenas vän Karin.', 'カリンは、レーナがマヤを{守|まも}りすぎていると{思|おも}っています。'),
  tf('q3', 'detail', 'Maja måste skicka ett meddelande om hon blir sen.', True,
     'Maja får vara ute längre på helgen, men hon måste passa tider och skicka ett meddelande om hon blir sen.', 'マヤは{遅|おく}れるときはメッセージを{送|おく}らなければなりません。'),
  ch('q4', 'inference', 'Varför får Maja utegångsförbud?', ['Hon kom hem för sent och svarade inte.', 'Hon hade inte gjort läxorna.', 'Hon bråkade med Karin.', 'Hon glömde att städa.'],
     'Men en lördag kommer hon hem två timmar för sent och svarar inte i telefonen.', 'マヤは2{時間|じかん}も{遅|おく}れて{帰|かえ}り、{電話|でんわ}にも{出|で}なかったからです。'),
  tf('q5', 'inference', 'Lena tycker att Maja visade att hon är på väg att bli vuxen när hon bad om ursäkt.', True,
     'Lena blir glad över hennes mognad.', 'レーナは、マヤが{大人|おとな}らしくなったことを{喜|よろこ}んでいます。'),
 ])
conv = ('Ni pratar om hur unga blir självständiga.',
 ['När flyttade du hemifrån, eller när vill du göra det?', 'Vilka regler hade du hemma när du var tonåring?', 'Är föräldrar i Japan mer eller mindre överbeskyddande än i Sverige, tycker du?', 'Vad betyder frihet under ansvar för dig?'])
v2(45, 'bli-vuxen-och-sta-pa-egna-ben', 'Bli vuxen och stå på egna ben', '{大人|おとな}になって{自立|じりつ}する',
   'Lär dig prata om hur unga får mer frihet, vilka regler som gäller hemma och vad som händer när man inte följer dem.',
   '{若者|わかもの}がどうやって{自由|じゆう}を{得|え}ていくか、{家|いえ}のルールや、ルールを{守|まも}らなかったらどうなるかを{話|はな}せるようになります。',
   'B2', reading, conv, tags=['vardag', 'familj', 'unga'])
