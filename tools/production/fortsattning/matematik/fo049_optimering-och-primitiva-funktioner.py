import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fo import *
fix('s.minimera.1', explanation={
 'sv': 'Att minimera betyder att göra något så litet som möjligt, till exempel en kostnad, en risk eller hur mycket material man använder. Motsatsen är att göra något så stort som möjligt. I matematik minimerar man en funktion genom att hitta dess minsta värde, ofta med hjälp av derivatan.',
 'ja': '「minimera」は、コスト、リスク、{材料|ざいりょう}の{量|りょう}などを、できるだけ{小|ちい}さくすることです。{反対|はんたい}は、できるだけ{大|おお}きくすることです。{数学|すうがく}では、{多|おお}くの{場合|ばあい}{微分|びぶん}を{使|つか}って{最小値|さいしょうち}を{見|み}つけ、{関数|かんすう}を{最小化|さいしょうか}します。'})
fix('s.minimera.2',
 defSv='Göra ett fönster på datorn så litet att det bara syns som en liten bild längst ner på skärmen.',
 defJa='パソコンのウィンドウを{小|ちい}さくして、{画面|がめん}のいちばん{下|した}に{小|ちい}さな{絵|え}（アイコン）としてしまう。',
 examples=[{'sv': 'Hon minimerade alla fönster och såg skrivbordet.', 'ja': '{彼女|かのじょ}はウィンドウを{全部|ぜんぶ}{最小化|さいしょうか}して、デスクトップを{見|み}ました。'},
  {'sv': 'Fönstret är minimerat, men det är fortfarande öppet.', 'ja': 'ウィンドウは{最小化|さいしょうか}されていますが、まだ{開|ひら}いています。'}])
reading = ('Från bästa lösning till primitiv funktion', [
 'För att undersöka en funktion gör man ofta en teckentabell. Där skriver man derivatans nollställen och om derivatan är positiv eller negativ mellan dem. Då ser man var funktionen ökar och minskar. Om derivatan är noll men inte byter tecken, är punkten en terrasspunkt. Grafen till x³ har en sådan punkt i origo.',
 'Man kan också använda andraderivatan, alltså derivatan av derivatan. Om andraderivatan är negativ i en punkt där derivatan är noll, har man en maximipunkt. Om den är positiv, har man en minimipunkt.',
 'Detta används för att hitta optimala lösningar. Ett företag som gör burkar vill minimera materialåtgången, men det måste ändå få plats en viss mängd i burken. Med derivatan kan man räkna ut att burken använder minst plåt när den är lika hög som bred.',
 'Ibland vill man gå åt andra hållet: man vet derivatan och vill hitta den ursprungliga funktionen. Den kallas en primitiv funktion, och att hitta den kallas att integrera. Om f(x) = 2x, är F(x) = x² en primitiv funktion, eftersom derivatan av x² är 2x.',
 'Men x² + 5 är också en primitiv funktion till 2x, för derivatan av ett tal är noll. Därför skriver man F(x) = x² + C, där C kan vara vilket tal som helst. För ett polynom som 3x² + 4x + 1 blir den primitiva funktionen x³ + 2x² + x + C.'],
 [ch('q1', 'detail', 'Vad visar en teckentabell?', ['Var funktionen ökar och minskar', 'Hur mycket plåt en burk behöver', 'Vilka tal C kan vara', 'Hur grafen ser ut i origo'],
     'Då ser man var funktionen ökar och minskar.', '{増減表|ぞうげんひょう}を{見|み}ると、{関数|かんすう}が{増|ふ}えるところと{減|へ}るところがわかります。'),
  tf('q2', 'inference', 'I en terrasspunkt byter derivatan tecken.', False,
     'Om derivatan är noll men inte byter tecken, är punkten en terrasspunkt.', '{接線|せっせん}が{水平|すいへい}な{変曲点|へんきょくてん}では、{微分係数|びぶんけいすう}の{符号|ふごう}は{変|か}わりません。'),
  ch('q3', 'usage', 'Vad betyder det när andraderivatan är positiv i en punkt där derivatan är noll?', ['Punkten är en minimipunkt', 'Punkten är en maximipunkt', 'Punkten är en terrasspunkt', 'Funktionen saknar värde där'],
     'Om den är positiv, har man en minimipunkt.', '{第二次導関数|だいにじどうかんすう}が{正|せい}なら、{極小点|きょくしょうてん}です。'),
  ch('q4', 'detail', 'När använder burken minst plåt?', ['När den är lika hög som bred', 'När den är mycket hög och smal', 'När den är mycket låg och bred', 'När den är så liten som möjligt'],
     'Med derivatan kan man räkna ut att burken använder minst plåt när den är lika hög som bred.', '{缶|かん}は、{高|たか}さと{幅|はば}が{同|おな}じときに{材料|ざいりょう}がいちばん{少|すく}なくなります。'),
  tf('q5', 'detail', 'Funktionen x² + 5 är en primitiv funktion till 2x.', True,
     'Men x² + 5 är också en primitiv funktion till 2x, för derivatan av ett tal är noll.', '{定数|ていすう}を{微分|びぶん}すると 0 になるので、x² + 5 も 2x の{原始関数|げんしかんすう}です。')])
conv = ('Ni pratar om att hitta den bästa lösningen i matematik och i vardagen.',
 ['Vad skulle du vilja minimera i din vardag: tid, pengar eller något annat?', 'Kan du komma på en förpackning som använder för mycket material?',
  'Hur skulle du förklara för en vän vad det betyder att integrera?', 'Varför tror du att det finns många primitiva funktioner till samma funktion?'])
fo(49, 'optimering-och-primitiva-funktioner', 'Optimering och primitiva funktioner', '{最適化|さいてきか}と{原始関数|げんしかんすう}',
   'Lär dig undersöka var en funktion ökar och minskar, använda det för att hitta den bästa lösningen på ett problem och räkna baklänges från en derivata.',
   '{関数|かんすう}が{増|ふ}えるところと{減|へ}るところを{調|しら}べ、それを{使|つか}って{問題|もんだい}のいちばんよい{答|こた}えを{見|み}つけ、{導関数|どうかんすう}からもとの{関数|かんすう}を{求|もと}められるようになります。',
   'C1', reading, conv, tags=['matematik', 'analys'])
