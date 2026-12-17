import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from vd import *
fix('s.skandinavisk.1', defSv='Från Sverige, Norge eller Danmark. Om möbler och rum: ljus, enkel och med mycket trä.',
    defJa='スウェーデン、ノルウェー、デンマークの。{家具|かぐ}や{部屋|へや}では{明|あか}るくシンプルで{木|き}をたくさん{使|つか}ったもの。',
    explanation={'sv': 'Skandinavisk betyder från Sverige, Norge eller Danmark. Skandinaviska möbler och rum är ljusa och enkla, med vita väggar och mycket trä.',
                 'ja': '「skandinavisk」は、スウェーデン、ノルウェー、デンマークのという{意味|いみ}です。{北欧|ほくおう}の{家具|かぐ}や{部屋|へや}は{明|あか}るくシンプルで、{白|しろ}い{壁|かべ}と{木|き}をたくさん{使|つか}います。'})
reading = ('En fåtölj från mormor', [
 'Elsa har flyttat till sin första egna lägenhet. Den är liten och har nästan inga möbler. Hon har bara en säng, ett bord och två stolar.',
 'En dag ringer hennes mormor. – Jag har en gammal fåtölj som jag inte behöver. Vill du ha den? Fåtöljen är av brunt läder och har breda armstöd. Den är gammal men mycket fin, i en enkel skandinavisk stil.',
 'Elsa provar fåtöljen hos mormor. Den är mycket bekväm, och ryggstödet är högt, så hon kan luta huvudet mot det. – Jag tar den gärna! säger hon.',
 'Hennes vän Ali hjälper henne att bära hem den. Den är tung, men de klarar det. Elsa ställer fåtöljen vid fönstret och lägger en röd kudde i den.',
 'Hon köper också nya gardiner och en grå pläd. På kvällen sitter hon i fåtöljen med pläden och en kopp te. – Nu känns det som hemma, tänker hon.'],
 [ch('q1', 'detail', 'Vilka möbler har Elsa i början?', ['En säng, ett bord och två stolar', 'En soffa och en fåtölj', 'Bara en säng', 'Ett bord och en soffa'],
     'Hon har bara en säng, ett bord och två stolar.', 'ベッドとテーブルと{椅子|いす}2{脚|きゃく}しかありません。'),
  ch('q2', 'detail', 'Vad är fåtöljen gjord av?', ['Läder', 'Trä', 'Tyg', 'Papper'],
     'Fåtöljen är av brunt läder och har breda armstöd.', 'アームチェアは{茶色|ちゃいろ}の{革|かわ}でできていて、{広|ひろ}いひじ{掛|か}けがあります。'),
  ch('q3', 'usage', 'Elsa lutar huvudet mot ryggstödet. Var på fåtöljen är ryggstödet?', ['Bakom henne', 'Under henne', 'Vid armarna', 'Under fötterna'],
     'Den är mycket bekväm, och ryggstödet är högt, så hon kan luta huvudet mot det.', '{背|せ}もたれは{座|すわ}る{人|ひと}の{後|うし}ろにあります。{高|たか}いので{頭|あたま}をもたせかけられます。'),
  tf('q4', 'inference', 'Fåtöljen är lätt att bära.', False,
     'Den är tung, men de klarar det.', 'アームチェアは{重|おも}いですが、{二人|ふたり}で{運|はこ}べました。'),
  tf('q5', 'inference', 'Elsa trivs i lägenheten i slutet.', True,
     '– Nu känns det som hemma, tänker hon.', 'エルサは「これで{我|わ}が{家|や}みたい」と{思|おも}っています。')])
conv = ('Ni pratar om möbler och om hur man gör det skönt och trevligt hemma.',
 ['Vilken möbel hemma hos dig tycker du mest om? Varför?', 'Vad tycker du om skandinavisk stil?',
  'Har du fått en gammal möbel av någon i familjen?', 'Vad behöver ett rum för att kännas som hemma?'])
vd(108, 'skona-mobler-i-vardagsrummet', 'Sköna möbler i vardagsrummet', 'リビングの{快適|かいてき}な{家具|かぐ}',
   'Lär dig beskriva en fåtölj eller soffa, säga vad den är gjord av och om den är skön, och berätta hur du gör ett rum trevligt.',
   'アームチェアやソファについて、{何|なに}でできているか、{座|すわ}り{心地|ごこち}はどうかを{説明|せつめい}し、{部屋|へや}を{居心地|いごこち}よくする{方法|ほうほう}を{話|はな}せるようになります。',
   'B1', reading, conv, tags=['hem', 'möbler'])
