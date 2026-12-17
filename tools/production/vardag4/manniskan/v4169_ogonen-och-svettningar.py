import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v4 import *
fix('s.tårvätska.1', explanation={
    'sv': 'Tårvätska är den tunna vätska som hela tiden ligger över ögat. Varje gång man blinkar kommer den ut över hela ögat, så att ögat inte blir torrt. Om man tittar på en skärm länge blinkar man mindre, och då kan ögonen bli torra och svida. Därför kan man köpa droppar som ersätter tårvätskan.',
    'ja': '「tårvätska」は{常|つね}に{目|め}の{表面|ひょうめん}を{覆|おお}っている{薄|うす}い{液体|えきたい}です。まばたきのたびに{広|ひろ}がって、{目|め}が{乾|かわ}かないようにしています。{長|なが}く{画面|がめん}を{見|み}るとまばたきが{減|へ}り、{目|め}が{乾|かわ}いてしみることがあります。そのため、{涙|なみだ}の{代|か}わりになる{目薬|めぐすり}を{買|か}うことができます。'})
reading = ('Saki hos ögonläkaren', [
 'Saki arbetar vid datorn hela dagarna, och de senaste veckorna har ögonen varit röda och torra. I dag har hon en tid hos en ögonläkare. Hon tycker inte om när någon tittar nära på hennes ögon, och hon kallsvettas redan i väntrummet.',
 'Läkaren är lugn och förklarar allt hon gör. Först tittar hon på hornhinnan, den tunna delen längst fram på ögat. – Den ser bra ut, ingen repa, säger hon. Sedan lyser hon in i ögat för att se näthinnan och synnerven längst bak.',
 '– Du har vackra ögon, säger läkaren. Irisen är brun med lite grönt. Men du har för lite tårvätska. När man tittar på en skärm blinkar man mindre, och då blir ögonen torra. Saki får droppar och rådet att ta pauser och titta ut genom fönstret.',
 'Läkaren berättar också varför det rinner ur näsan när man gråter: tårarna går genom en tårkanal ner i näsan.',
 'När Saki går hem är det varmt ute. På en skylt vid bussen står det: ”Transpirera inte i onödan!” Det är reklam för en deodorant. Saki skrattar. Svettning är ju bara kroppens sätt att bli av med kroppsvärme, tänker hon.'],
 [ch('q1', 'detail', 'Varför går Saki till ögonläkaren?', ['Hennes ögon är röda och torra.', 'Hon ser dåligt på avstånd.', 'Hon har fått något i ögat.', 'Hon behöver nya glasögon.'],
     'Saki arbetar vid datorn hela dagarna, och de senaste veckorna har ögonen varit röda och torra.', 'サキは{一日中|いちにちじゅう}パソコンで{仕事|しごと}をしていて、{最近|さいきん}{目|め}が{赤|あか}く{乾|かわ}いています。'),
  tf('q2', 'inference', 'Saki är nervös innan undersökningen.', True,
     'Hon tycker inte om när någon tittar nära på hennes ögon, och hon kallsvettas redan i väntrummet.', 'サキは{待合室|まちあいしつ}ですでに{冷|ひ}や{汗|あせ}をかいているので、{緊張|きんちょう}しています。'),
  ch('q3', 'detail', 'Vilken del av ögat ger ögat dess färg?', ['Irisen', 'Hornhinnan', 'Näthinnan', 'Synnerven'],
     'Irisen är brun med lite grönt.', '{目|め}の{色|いろ}を{決|き}めるのは{虹彩|こうさい}です。'),
  tf('q4', 'detail', 'Tårarna går genom en tårkanal ner i munnen.', False,
     'Läkaren berättar också varför det rinner ur näsan när man gråter: tårarna går genom en tårkanal ner i näsan.', '{涙|なみだ}は{涙管|るいかん}を{通|とお}って{口|くち}ではなく{鼻|はな}に{流|なが}れます。'),
  ch('q5', 'usage', 'Vad betyder ”transpirera” på skylten?', ['Svettas', 'Gråta', 'Blinka', 'Frysa'],
     'På en skylt vid bussen står det: ”Transpirera inte i onödan!”', '「transpirera」は「svettas（{汗|あせ}をかく）」の{改|あらた}まった{言|い}い{方|かた}です。')])
conv = ('Ni pratar om ögonen och om att svettas.',
 ['Vad gör du för att ögonen inte ska bli trötta vid datorn?', 'Har du någon gång kallsvettats? När?',
  'Vad tycker du om att gå till läkaren eller tandläkaren?', 'Hur gör man i Japan när det är varmt och man svettas mycket?'])
v4(169, 'ogonen-och-svettningar', 'Ögonen och svettningar', '{目|め}と{汗|あせ}',
   'Lär dig förstå vad en ögonläkare säger om ögats delar och prata om att svettas av värme och av nervositet.',
   '{眼科医|がんかい}が{目|め}の{部分|ぶぶん}について{言|い}うことを{理解|りかい}し、{暑|あつ}さや{緊張|きんちょう}で{汗|あせ}をかくことについて{話|はな}せるようになります。',
   'B2', reading, conv, tags=['vardag', 'hälsa', 'kroppen'])
