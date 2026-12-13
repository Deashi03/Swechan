import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from gk import *
fix('s.subtrahera.1', examples=[
 {'sv': 'Om man subtraherar 3 från 10 får man 7.', 'ja': '10から3を{引|ひ}くと7になります。'},
 {'sv': 'Hon subtraherade det hon hade betalat för maten från sin lön.', 'ja': '{彼女|かのじょ}は{給料|きゅうりょう}から{食費|しょくひ}を{引|ひ}きました。'}])
# Obs: på vägen kommer tiomodul 102 före tiomodul 15 (atom, proton, neutron, elektron, laddning …) och 21 (kol, väte).
# Därför används orden från tiomodul 34: ett grundämnes minsta byggsten, nukleon, positiv laddning, elektronhölje.
fix('s.atomnummer.1',
    defSv='Ett tal som visar hur många nukleoner med positiv laddning det finns i kärnan hos ett grundämnes minsta byggstenar.',
    defJa='ある{元素|げんそ}の{原子|げんし}の{原子核|げんしかく}に、{正|せい}の{電荷|でんか}をもつ{核子|かくし}（{陽子|ようし}）がいくつあるかを{示|しめ}す{数|かず}。',
    examples=[{'sv': 'Kväve har atomnummer 7, eftersom kärnan har sju nukleoner med positiv laddning.', 'ja': '{窒素|ちっそ}の{原子核|げんしかく}には{陽子|ようし}が7つあるので、{原子番号|げんしばんごう}は7です。'},
              {'sv': 'Syre har atomnummer 8 och står därför efter kväve.', 'ja': '{酸素|さんそ}は{原子番号|げんしばんごう}が8なので、{窒素|ちっそ}の{次|つぎ}に{並|なら}んでいます。'}],
    explanation={'sv': 'Atomnumret är antalet nukleoner med positiv laddning i kärnan. Det bestämmer vilket grundämne det är: alla byggstenar med två sådana nukleoner är helium, alla med sju är kväve och så vidare. I tabellen över alla grundämnen står atomnumret ofta som ett litet tal ovanför ämnets tecken.',
                 'ja': '「atomnummer（{原子番号|げんしばんごう}）」は、{原子核|げんしかく}の{中|なか}の、{正|せい}の{電荷|でんか}をもつ{核子|かくし}（{陽子|ようし}）の{数|かず}です。この{数|かず}で、どの{元素|げんそ}かが{決|き}まります。{陽子|ようし}が2つならヘリウム、7つなら{窒素|ちっそ}です。{元素|げんそ}をまとめた{表|ひょう}（{周期表|しゅうきひょう}）では、{元素記号|げんそきごう}の{上|うえ}に{小|ちい}さな{数字|すうじ}で{書|か}かれていることがよくあります。'})
fix('s.masstal.1',
    defSv='Antalet nukleoner i en kärna, alltså alla delar i kärnan tillsammans.',
    defJa='{原子核|げんしかく}の{中|なか}の{核子|かくし}（{陽子|ようし}と{中性子|ちゅうせいし}）の{数|かず}。',
    examples=[{'sv': 'Vanligt helium har masstalet 4: två nukleoner med positiv laddning och två utan.', 'ja': 'ふつうのヘリウムの{質量数|しつりょうすう}は4で、{陽子|ようし}が2つ、{中性子|ちゅうせいし}が2つです。'},
              {'sv': 'Kväve har oftast masstalet 14.', 'ja': '{窒素|ちっそ}の{質量数|しつりょうすう}はたいてい14です。'}],
    explanation={'sv': 'Masstalet är antalet nukleoner i kärnan. Elektronhöljet räknas inte, eftersom det väger nästan ingenting. Byggstenar av samma grundämne har samma atomnummer men kan ha olika masstal. De har då olika många nukleoner som inte har positiv laddning.',
                 'ja': '「masstal（{質量数|しつりょうすう}）」は、{原子核|げんしかく}の{核子|かくし}の{数|かず}です。{電子|でんし}の{部分|ぶぶん}はほとんど{重|おも}さがないので{数|かぞ}えません。{同|おな}じ{元素|げんそ}の{原子|げんし}は{原子番号|げんしばんごう}が{同|おな}じですが、{質量数|しつりょうすう}が{違|ちが}うことがあります（{同位体|どういたい}）。そのときは、{正|せい}の{電荷|でんか}をもたない{核子|かくし}（{中性子|ちゅうせいし}）の{数|かず}が{違|ちが}います。'})
fix('s.kemiskt-tecken.1',
    defSv='En eller två bokstäver som står för ett grundämne, till exempel O för syre och N för kväve.',
    defJa='{元素|げんそ}を{表|あらわ}す{一|ひと}つか{二|ふた}つのアルファベット。たとえば{酸素|さんそ}は O、{窒素|ちっそ}は N。',
    examples=[{'sv': 'Det kemiska tecknet för syre är O.', 'ja': '{酸素|さんそ}の{元素記号|げんそきごう}は O です。'},
              {'sv': 'Jod har det kemiska tecknet I, som kommer från ett gammalt ord på ett annat språk.', 'ja': 'ヨウ{素|そ}の{元素記号|げんそきごう}は I で、ほかの{言語|げんご}の{古|ふる}い{言葉|ことば}から{来|き}ています。'}],
    explanation={'sv': 'Varje grundämne har ett kemiskt tecken med en eller två bokstäver. Den första bokstaven är alltid stor och den andra liten. Många tecken kommer från grundämnets gamla namn på ett annat språk, och därför liknar de inte alltid det svenska namnet: kväve heter N och jod heter I. Samma tecken används i hela världen, också i Japan.',
                 'ja': 'すべての{元素|げんそ}には、{一|ひと}つか{二|ふた}つの{文字|もじ}の「kemiskt tecken（{元素記号|げんそきごう}）」があります。{一文字目|ひともじめ}はいつも{大文字|おおもじ}、{二文字目|ふたもじめ}は{小文字|こもじ}です。ほかの{言語|げんご}（ラテン{語|ご}など）の{古|ふる}い{名前|なまえ}から{来|き}ているものが{多|おお}いので、スウェーデン{語|ご}の{名前|なまえ}と{似|に}ていないこともあります。{窒素|ちっそ}（kväve）は N、ヨウ{素|そ}（jod）は I です。{記号|きごう}は{世界|せかい}{共通|きょうつう}で、{日本|にほん}でも{同|おな}じです。'})
fix('s.periodiska-systemet.1',
    defSv='En tabell där alla grundämnen står i ordning efter sitt atomnummer.',
    defJa='すべての{元素|げんそ}を、{原子番号|げんしばんごう}の{順|じゅん}に{並|なら}べた{表|ひょう}。',
    explanation={'sv': 'Periodiska systemet är en stor tabell över alla grundämnen. Grundämnena står i ordning efter atomnummer. Ämnen som liknar varandra hamnar i samma kolumn. Tabellen finns nästan alltid på väggen i klassrummet där man har kemi.',
                 'ja': '「periodiska systemet（{周期表|しゅうきひょう}）」は、すべての{元素|げんそ}をまとめた{大|おお}きな{表|ひょう}です。{元素|げんそ}は{原子番号|げんしばんごう}の{順|じゅん}に{並|なら}んでいます。{性質|せいしつ}の{似|に}ている{元素|げんそ}は{同|おな}じ{縦|たて}の{列|れつ}に{入|はい}ります。{化学|かがく}の{授業|じゅぎょう}をする{教室|きょうしつ}の{壁|かべ}には、たいていこの{表|ひょう}が{貼|は}ってあります。'})
fix('s.atommassa.1',
    defSv='Hur mycket ett grundämnes minsta byggsten väger i medeltal. Man skriver det ofta med decimaler, till exempel 35,45 för klor.',
    defJa='ある{元素|げんそ}の{原子|げんし}（いちばん{小|ちい}さな{構成要素|こうせいようそ}）の{平均|へいきん}の{重|おも}さ。{塩素|えんそ}なら35.45のように、よく{小数|しょうすう}で{書|か}く。',
    examples=[{'sv': 'Atommassan för syre är ungefär 16.', 'ja': '{酸素|さんそ}の{原子量|げんしりょう}はおよそ16です。'},
              {'sv': 'Helium har en mycket liten atommassa.', 'ja': 'ヘリウムの{原子量|げんしりょう}はとても{小|ちい}さいです。'}],
    explanation={'sv': 'Atommassan visar hur mycket ett grundämnes minsta byggsten väger. Eftersom byggstenarna är så små, mäter man i u, där en nukleon väger ungefär 1 u. I periodiska systemet står atommassan ofta med decimaler, till exempel 35,45 för klor. Det beror på att den är ett medelvärde: alla byggstenar av ett grundämne väger inte exakt lika mycket.',
                 'ja': '「atommassa（{原子量|げんしりょう}）」は、{元素|げんそ}の{原子|げんし}の{重|おも}さを{表|あらわ}します。{原子|げんし}はとても{小|ちい}さいので、u という{単位|たんい}で{表|あらわ}し、{核子|かくし}{一|ひと}つがおよそ 1 u です。{周期表|しゅうきひょう}では、{塩素|えんそ}の 35.45 のように、よく{小数|しょうすう}で{書|か}かれています。これは{平均|へいきん}の{値|あたい}だからです。ある{元素|げんそ}の{原子|げんし}が、すべてまったく{同|おな}じ{重|おも}さとはかぎりません。'})
reading = ('Räkna med grundämnen', [
 'Takeshi läser kemi på kvällarna. På kylskåpet sitter periodiska systemet, och där har varje grundämne ett kemiskt tecken. S står för svavel och O för syre. – Varför står det N för kväve? frågar hans dotter Emma. – Det kommer från ett gammalt namn på ett annat språk, säger Takeshi.',
 'Ovanför varje kemiskt tecken står atomnumret. Det är antalet nukleoner med positiv laddning i kärnan. Helium har atomnummer 2, kväve har 7 och syre har 8. Elektronhöljet har lika många delar med negativ laddning. Därför finns det lika mycket positiv som negativ laddning i hela byggstenen.',
 'Sedan läser Takeshi om masstalet. Det är antalet nukleoner i kärnan, både de med positiv laddning och de andra. Om man vill räkna ut hur många av de andra nukleonerna det finns, subtraherar man atomnumret från masstalet. Skillnaden är svaret.',
 'Men för klor står det också 35,45. – Vad är det för tal? frågar Emma. – Det är atommassan, säger Takeshi. Den visar hur mycket klor väger i medeltal. Några av klorets byggstenar har två nukleoner mer än de andra och väger lite mer. Därför är atommassan inget heltal.',
 'Emma vill testa sin pappa. – Järn har atomnummer 26 och masstal 56. Hur många av de andra nukleonerna finns det i kärnan? Takeshi räknar i huvudet: 56 minus 26 är 30. – Rätt! säger Emma. Summan av 26 och 30 blir ju 56.'],
 [ch('q1', 'detail', 'Vad visar atomnumret?', ['Antalet nukleoner med positiv laddning', 'Hur mycket grundämnet väger', 'Antalet nukleoner i hela kärnan', 'Hur gammalt grundämnet är'],
     'Det är antalet nukleoner med positiv laddning i kärnan.', '{原子番号|げんしばんごう}は、{原子核|げんしかく}の{中|なか}の{正|せい}の{電荷|でんか}をもつ{核子|かくし}（{陽子|ようし}）の{数|かず}です。'),
  ch('q2', 'usage', 'Hur räknar man ut hur många av de andra nukleonerna det finns?', ['Man subtraherar atomnumret från masstalet', 'Man lägger ihop atomnumret och masstalet', 'Man tittar på det kemiska tecknet', 'Man räknar elektronhöljet'],
     'Om man vill räkna ut hur många av de andra nukleonerna det finns, subtraherar man atomnumret från masstalet.', '{中性子|ちゅうせいし}の{数|かず}を{知|し}りたいときは、{質量数|しつりょうすう}から{原子番号|げんしばんごう}を{引|ひ}きます。'),
  ch('q3', 'inference', 'Varför är atommassan för klor inget heltal?', ['Klorets byggstenar väger inte alla lika mycket', 'Klor är en gas', 'Klor har inget atomnummer', 'Klor har ett kemiskt tecken med två bokstäver'],
     'Några av klorets byggstenar har två nukleoner mer än de andra och väger lite mer.', '{塩素|えんそ}の{原子|げんし}には、ほかより{核子|かくし}が2つ{多|おお}く、{少|すこ}し{重|おも}いものがあるので、{平均|へいきん}の{原子量|げんしりょう}は{整数|せいすう}になりません。'),
  tf('q4', 'inference', 'Syre har fler nukleoner med positiv laddning än kväve.', True,
     'Helium har atomnummer 2, kväve har 7 och syre har 8.', '{酸素|さんそ}の{原子番号|げんしばんごう}は8、{窒素|ちっそ}は7なので、{酸素|さんそ}のほうが{陽子|ようし}が{多|おお}いです。'),
  tf('q5', 'detail', 'Det finns 30 av de andra nukleonerna i kärnan hos järn.', True,
     'Takeshi räknar i huvudet: 56 minus 26 är 30.', '56から26を{引|ひ}くと30なので、{鉄|てつ}の{原子核|げんしかく}には{中性子|ちゅうせいし}が30あります。')])
conv = ('Ni pratar om att räkna med grundämnen och om periodiska systemet.',
 ['Tycker du om att räkna? Var i vardagen räknar du mest?', 'Vilka kemiska tecken kan du utan att titta?',
  'Varför tror du att alla länder använder samma kemiska tecken?', 'Hur skulle du förklara skillnaden mellan atomnummer och masstal?'])
gk(102, 'atomnummer-och-masstal', 'Atomnummer och masstal', '{原子番号|げんしばんごう}と{質量数|しつりょうすう}',
   'Lär dig läsa periodiska systemet och räkna med atomnummer, masstal och atommassa.',
   '{周期表|しゅうきひょう}を{読|よ}み、{原子番号|げんしばんごう}・{質量数|しつりょうすう}・{原子量|げんしりょう}を{使|つか}って{計算|けいさん}できるようになります。',
   'B2', reading, conv, tags=['kemi', 'grundämnen'])
