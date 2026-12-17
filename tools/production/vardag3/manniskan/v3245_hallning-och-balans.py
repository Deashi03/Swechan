import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v3 import *
fix('s.kutryggig.1', explanation={
    'sv': 'Den som är kutryggig har en rygg som är böjd framåt högt upp, så att axlarna kommer fram och huvudet hänger lite. Det kan komma av att man sitter framåtlutad i många år, men också av sjukdomar i ryggen. Ordet är vardagligt och kan låta lite negativt.',
    'ja': '「kutryggig」は、{背中|せなか}の{上|うえ}のほうが{前|まえ}に{曲|ま}がっていて、{肩|かた}が{前|まえ}に{出|で}て、{頭|あたま}が{少|すこ}し{下|さ}がっている{状態|じょうたい}です。{何年|なんねん}も{前|まえ}かがみで{座|すわ}っていることが{原因|げんいん}のこともあれば、{背中|せなか}の{病気|びょうき}が{原因|げんいん}のこともあります。くだけた{言葉|ことば}で、{少|すこ}し{悪|わる}い{感|かん}じに{聞|き}こえることもあります。'})
reading = ('Daniel och mormor tränar', [
 'Daniel jobbar vid en dator hela dagarna. Han sitter ofta framåtlutad över tangentbordet, och på kvällen har han ont i nacken. – Du börjar bli kutryggig, säger hans sambo. Du måste byta sittställning oftare.',
 'Daniels mormor Elsa är 82 år. Förra vintern snubblade hon på en matta hemma. Hon tappade balansen och ramlade, och lårbenet gick av. Hon blev opererad och fick ligga på sjukhuset i två veckor.',
 'Efter operationen var hon ostadig på benen och rädd för att ramla igen. Nu går hon till en fysioterapeut två gånger i veckan. Där övar hon på att hålla balansen. Hon balanserar på ett ben och lutar sig mot en stol om det behövs.',
 'En dag följer Daniel med. Fysioterapeuten ber honom också stå på ett ben. Efter tio sekunder börjar han vingla. Mormor skrattar. – Du behöver träna mer än jag!',
 'Nu tränar de tillsammans en gång i veckan. Daniel har köpt en ny stol till jobbet, och mormor har tagit bort mattorna hemma. – Det är aldrig för sent att börja, säger hon.',
 ], [
  ch('q1', 'detail', 'Hur sitter Daniel ofta vid datorn?', ['Framåtlutad', 'Rak i ryggen', 'Med benen på bordet', 'Liggande på soffan'],
     'Han sitter ofta framåtlutad över tangentbordet, och på kvällen har han ont i nacken.', 'キーボードの{上|うえ}に{前|まえ}かがみで{座|すわ}っています。'),
  ch('q2', 'detail', 'Varför ramlade mormor Elsa?', ['Hon snubblade på en matta.', 'Hon halkade på isen.', 'Hon blev yr.', 'Hon föll från en stol.'],
     'Förra vintern snubblade hon på en matta hemma.', '{家|いえ}でマットにつまずきました。'),
  tf('q3', 'detail', 'Elsa bröt armen när hon ramlade.', False,
     'Hon tappade balansen och ramlade, och lårbenet gick av.', '{折|お}れたのは{腕|うで}ではなく{大腿骨|だいたいこつ}です。'),
  ch('q4', 'usage', 'Vad övar Elsa på hos fysioterapeuten?', ['Att hålla balansen', 'Att springa fort', 'Att simma', 'Att lyfta tungt'],
     'Där övar hon på att hålla balansen.', 'バランスを{保|たも}つ{練習|れんしゅう}をしています。'),
  tf('q5', 'inference', 'Elsa har ändrat något hemma för att inte ramla igen.', True,
     'Daniel har köpt en ny stol till jobbet, och mormor har tagit bort mattorna hemma.', 'つまずかないように、{家|いえ}のマットを{片|かた}づけました。'),
 ])
conv = ('Ni pratar om hållning, balans och om att inte ramla.',
 ['Hur sitter du när du jobbar eller pluggar?', 'Hur länge kan du stå på ett ben?', 'Har du någon gång snubblat och ramlat? Vad hände?', 'Vad gör äldre i Japan för att träna balansen?'])
v3(245, 'hallning-och-balans', 'Hållning och balans', '{姿勢|しせい}とバランス',
   'Lär dig beskriva hur någon sitter, står och går, och prata om att hålla balansen och om hur man kan undvika att ramla.',
   '{座|すわ}り{方|かた}・{立|た}ち{方|かた}・{歩|ある}き{方|かた}を{説明|せつめい}し、バランスを{保|たも}つことや{転|ころ}ばないようにする{方法|ほうほう}について{話|はな}せるようになります。',
   'B1', reading, conv, tags=['kroppen', 'hälsa', 'äldre'])
