import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v4 import *
fix('s.seninflammation.1', defSv='När en sena blir inflammerad och gör ont, ofta för att den har använts för mycket.',
    defJa='{使|つか}いすぎなどで、{腱|けん}に{炎症|えんしょう}が{起|お}きて{痛|いた}むこと。',
    explanation={'sv': 'Seninflammation betyder att en sena har blivit inflammerad, så att det gör ont när man använder den. Det händer ofta när man plötsligt tränar mycket mer än vanligt eller gör samma rörelse om och om igen. Det bästa är oftast att vila, och sedan börja träna långsamt igen.',
                 'ja': '「seninflammation」は、{腱|けん}に{炎症|えんしょう}が{起|お}きて、{使|つか}うと{痛|いた}む{状態|じょうたい}です。{急|きゅう}にいつもよりずっと{多|おお}く{運動|うんどう}したり、{同|おな}じ{動|うご}きを{何度|なんど}も{繰|く}り{返|かえ}したりするとよく{起|お}こります。たいていはまず{休|やす}み、それからゆっくりトレーニングを{再開|さいかい}するのがいちばんです。'})
reading = ('Jonas tränar för mycket', [
 'Jonas har börjat springa igen efter en lång paus. Han vill bli snabb fort, så han springer varje dag och sprintar de sista hundra metrarna. Efter två veckor gör det ont bak på foten.',
 'Till slut haltar han när han går till jobbet. Hans kollega Karin skrattar lite. – Nu går du som min lilla son, säger hon. Han har precis lärt sig gå och stapplar runt i hela lägenheten.',
 'Jonas går till läkaren. Hon känner på foten och säger att han har seninflammation i hälsenan. – Du har överbelastat senan, säger hon. Den behöver vila i några veckor.',
 'Läkaren förklarar att det ofta gör ont vid ett muskelfäste, där senan sitter fast i benet. – Samma sak händer i händerna, säger hon. Den som skriver mycket kan få ont i en senskida i handleden.',
 'På jobbet berättar Jonas om besöket. – Jag har tennisarmbåge, säger Karin, och jag har aldrig spelat tennis. Jag har bara burit för många tunga lådor. När Jonas sedan börjar träna igen springer han lugnt, och ibland en bit baklänges för att variera.'],
 [ch('q1', 'detail', 'Var gör det ont för Jonas?', ['Bak på foten', 'I armbågen', 'I handleden', 'I ryggen'],
     'Efter två veckor gör det ont bak på foten.', '2{週間|しゅうかん}{後|ご}、{足|あし}の{後|うし}ろが{痛|いた}くなりました。'),
  tf('q2', 'usage', 'Karins son stapplar eftersom han har ont i foten.', False,
     'Han har precis lärt sig gå och stapplar runt i hela lägenheten.', '{息子|むすこ}は{歩|ある}けるようになったばかりなので、よちよち{歩|ある}いています。{足|あし}が{痛|いた}いからではありません。'),
  ch('q3', 'detail', 'Varför har Jonas fått seninflammation?', ['Han har överbelastat senan.', 'Han har ramlat på isen.', 'Han har spelat tennis.', 'Han har burit tunga lådor.'],
     '– Du har överbelastat senan, säger hon.', '{腱|けん}に{負担|ふたん}をかけすぎたからです。'),
  tf('q4', 'inference', 'Man kan få tennisarmbåge utan att spela tennis.', True,
     '– Jag har tennisarmbåge, säger Karin, och jag har aldrig spelat tennis.', 'カリンはテニスをしたことがないのに、テニス{肘|ひじ}になりました。'),
  ch('q5', 'inference', 'Vad har Jonas lärt sig?', ['Att träna lugnare', 'Att sprinta varje dag', 'Att aldrig springa igen', 'Att bara gå baklänges'],
     'När Jonas sedan börjar träna igen springer han lugnt, och ibland en bit baklänges för att variera.', 'また{走|はし}り{始|はじ}めたとき、ヨナスはゆっくり{走|はし}るようになりました。')])
conv = ('Ni pratar om träning och om att få ont i kroppen.',
 ['Hur tränar du helst, och hur ofta?', 'Har du någon gång tränat för mycket? Vad hände?',
  'Vad gör du när det gör ont någonstans i kroppen?', 'Vilka arbeten tror du är svåra för händer och armar?'])
v4(7, 'halta-och-ont-i-senorna', 'Halta och ont i senorna', '{足|あし}を{引|ひ}きずることと{腱|けん}の{痛|いた}み',
   'Lär dig beskriva olika sätt att gå och springa, och berätta om skador som kommer av att man tränar eller arbetar för mycket.',
   'いろいろな{歩|ある}き{方|かた}・{走|はし}り{方|かた}を{表現|ひょうげん}し、{運動|うんどう}や{作業|さぎょう}のしすぎで{起|お}こるけがについて{話|はな}せるようになります。',
   'B2', reading, conv, tags=['vardag', 'hälsa', 'kroppen'])
