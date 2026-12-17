import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from vd import *
reading = ('Olles dag på förskolan', [
 'Olle är fyra år och ett vanligt förskolebarn. Varje morgon cyklar hans pappa Simon med honom till dagis. Där väntar Anna, som barnen kallar fröken. Hon säger god morgon till alla barn.',
 'Olles bästa lekkamrat heter Albin. Båda har stor fantasi. I deras låtsaslek är gräset ett hav och den stora stenen på gården en båt. Ibland är de hundar som springer runt på alla fyra.',
 'På fredagar får barnen klä ut sig. Olle vill alltid vara en katt, och Albin vill vara polis. Efter lunch bygger de en koja av filtar och kuddar under ett bord.',
 'På eftermiddagen vill alla barn leka kurragömma på gården. Olle gömmer sig bakom ett träd, men Albin hittar honom direkt. Olle skrattar så mycket att han inte kan vara tyst.',
 'Hemma pratar Olle ofta om en kompis som ingen annan har sett. Det är hans låtsaskompis, och hon bor under hans säng. – Hon vill också ha glass, säger Olle vid middagen. Simon ler och tar fram en skål till.'],
 [ch('q1', 'detail', 'Hur gammal är Olle?', ['Fyra år', 'Två år', 'Sex år', 'Åtta år'],
     'Olle är fyra år och ett vanligt förskolebarn.', 'オッレは4{歳|さい}の、{普通|ふつう}の{未就学児|みしゅうがくじ}です。'),
  ch('q2', 'detail', 'Vad bygger Olle och Albin efter lunch?', ['En koja av filtar och kuddar', 'Ett hus av sand', 'En båt av papper', 'En hög av stenar'],
     'Efter lunch bygger de en koja av filtar och kuddar under ett bord.', '{昼食|ちゅうしょく}のあと、テーブルの{下|した}に{毛布|もうふ}とクッションで{秘密基地|ひみつきち}を{作|つく}ります。'),
  ch('q3', 'usage', 'Vem är ”fröken” på dagis?', ['En kvinna som arbetar där', 'Ett barn i gruppen', 'Olles mamma', 'En granne'],
     'Där väntar Anna, som barnen kallar fröken.', '「fröken」は、{子|こ}どもたちが{保育園|ほいくえん}の{先生|せんせい}を{呼|よ}ぶ{言葉|ことば}です。'),
  tf('q4', 'detail', 'Albin hittar inte Olle när de leker kurragömma.', False,
     'Olle gömmer sig bakom ett träd, men Albin hittar honom direkt.', 'オッレは{木|き}の{後|うし}ろに{隠|かく}れますが、アルビンはすぐに{見|み}つけます。'),
  tf('q5', 'inference', 'Simon låtsas att låtsaskompisen finns.', True,
     'Simon ler och tar fram en skål till.', 'シモンはほほえんで、もう{一|ひと}つ{器|うつわ}を{出|だ}します。{空想|くうそう}の{友達|ともだち}に{付|つ}き{合|あ}ってあげているのです。')])
conv = ('Ni pratar om lek och fantasi när man är liten.',
 ['Vad lekte du helst när du var fyra eller fem år?', 'Hade du eller ditt barn en låtsaskompis?',
  'Vad är skillnaden mellan förskolan i Sverige och hoikuen eller youchien i Japan?', 'Vad tyckte du om att klä ut dig till?'])
vd(166, 'lek-och-fantasi-pa-forskolan', 'Lek och fantasi på förskolan', '{保育園|ほいくえん}での{遊|あそ}びと{想像力|そうぞうりょく}',
   'Lär dig berätta om små barns vardag på förskolan och om hur de leker och använder sin fantasi.',
   '{保育園|ほいくえん}での{小|ちい}さな{子|こ}どもの{毎日|まいにち}や、{子|こ}どもがどのように{遊|あそ}び、{想像力|そうぞうりょく}を{使|つか}うかについて{話|はな}せるようになります。',
   'A2', reading, conv, tags=['barn', 'förskola', 'lek'])
