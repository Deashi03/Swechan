import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from vd import *
reading = ('Middag hos Sara', [
 'Yuki har bott i Uppsala i tre veckor. På lördag bjuder hennes kollega Sara henne på middag. Det kommer fler personer, och Yuki känner ingen av dem.',
 '– Det här är min bror Jonas, säger Sara och presenterar honom. – Hej, jag heter Yuki. Trevligt att träffas! – Detsamma! svarar Jonas. Sedan presenterar sig en kvinna vid bordet: – Jag heter Lisa. Var kommer du från, Yuki? – Jag kommer från Sapporo, i norra Japan.',
 '– Hur uttalar man ditt namn? frågar Jonas. Yuki säger det långsamt. Jonas säger det två gånger och skrattar. – Alla kallar mig Lillebror, säger han. Det är mitt smeknamn sedan jag var liten.',
 'Vid maten frågar Sara sin bror: – Du hade ju ett möte om ett nytt jobb i går. Hur gick det? – Jag fick jobbet! säger Jonas glatt. – Vad roligt att höra! säger Yuki.',
 'Sedan berättar Lisa att någon tog hennes cykel utanför jobbet förra veckan. – Vad tråkigt att höra, säger Yuki. När hon går hem tänker hon att det var en bra kväll. Nu känner hon tre personer till i Uppsala.'],
 [ch('q1', 'detail', 'Var kommer Yuki från?', ['Från Sapporo', 'Från Uppsala', 'Från Tokyo', 'Från Osaka'],
     '– Jag kommer från Sapporo, i norra Japan.', 'ユキは{日本|にほん}の{北|きた}にある{札幌|さっぽろ}の{出身|しゅっしん}です。'),
  tf('q2', 'detail', 'Jonas smeknamn är Lillebror.', True,
     'Det är mitt smeknamn sedan jag var liten.', 'ヨナスは「みんなぼくを『リッレブロール（{弟|おとうと}くん）』と{呼|よ}ぶ。{小|ちい}さいころからのあだ{名|な}だ」と{言|い}います。'),
  ch('q3', 'usage', 'Varför säger Yuki ”Vad roligt att höra!” till Jonas?', ['Han har fått ett nytt jobb', 'Han har en cykel', 'Han är Saras bror', 'Han kommer från Japan'],
     '– Jag fick jobbet! säger Jonas glatt.', 'ヨナスが{新|あたら}しい{仕事|しごと}に{決|き}まったといういい{知|し}らせを{話|はな}したからです。'),
  ch('q4', 'usage', 'Vad svarar Jonas när Yuki säger ”Trevligt att träffas”?', ['Detsamma!', 'Hur gick det?', 'Vad tråkigt att höra.', 'Var kommer du från?'],
     '– Detsamma! svarar Jonas.', 'ヨナスは「こちらこそ！」と{答|こた}えます。'),
  tf('q5', 'inference', 'Yuki är glad att hon gick till middagen.', True,
     'När hon går hem tänker hon att det var en bra kväll.', '{帰|かえ}り{道|みち}、ユキはいい{夜|よる}だったと{思|おも}います。')])
conv = ('Du är på en fest och träffar några av värdens vänner för första gången.',
 ['Hur presenterar du dig för någon du inte känner?', 'Är ditt namn lätt eller svårt att uttala på svenska?',
  'Har du ett smeknamn? Vem använder det?', 'Vad säger du när en vän berättar något bra eller något dåligt?'])
vd(17, 'presentera-sig-och-fraga-hur-det-gick', 'Presentera sig och fråga hur det gick', '{自己紹介|じこしょうかい}と「どうだった？」',
   'Lär dig presentera dig och andra, fråga hur ett namn uttalas och svara när någon berättar något bra eller dåligt.',
   '{自分|じぶん}やほかの{人|ひと}を{紹介|しょうかい}し、{名前|なまえ}の{発音|はつおん}をたずね、{誰|だれ}かがいいことや{悪|わる}いことを{話|はな}したときに{返事|へんじ}ができるようになります。',
   'A2', reading, conv, tags=['samtal', 'kommunikation'])
