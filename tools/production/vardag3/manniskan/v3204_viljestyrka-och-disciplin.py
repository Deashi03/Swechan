import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v3 import *
fix('s.skärpa-sig.1', defSv='Bestämma sig för att bli bättre och sluta vara lat eller göra saker dåligt.',
    defJa='{怠|なま}けたり、いいかげんにしたりするのをやめて、よくなろうと{決心|けっしん}する。',
    usageNote={
    'sv': 'Skärpa sig betyder att man slutar vara lat eller bete sig illa. Ta sig samman handlar mer om att man samlar kraft efter att ha varit ledsen eller svag. Skärp dig! låter hårdare.',
    'ja': '「skärpa sig」は、{怠|なま}けたり{行儀|ぎょうぎ}{悪|わる}くしたりするのをやめることです。「ta sig samman」は、{悲|かな}しんだり{弱|よわ}ったりしたあとで{力|ちから}を{取|と}り{戻|もど}すことです。「Skärp dig!」はもっときつく{聞|き}こえます。'})
fix('s.ta-sig-samman.1', usageNote={
    'sv': 'Ta sig samman handlar om att samla sina krafter och kontrollera sina känslor. Skärpa sig handlar mer om att sluta vara lat eller göra saker dåligt. Sig ändras efter personen: jag tog mig samman.',
    'ja': '「ta sig samman」は、{力|ちから}を{集|あつ}めて{感情|かんじょう}をコントロールすることです。「skärpa sig」は、{怠|なま}けたりいいかげんにしたりするのをやめることです。「sig」は{人|ひと}によって{変|か}わります：jag tog mig samman（{私|わたし}は{気|き}を{取|と}り{直|なお}した）。'})
reading = ('Jonas springer ett halvmaraton', [
 'I januari bestämde Jonas att han skulle springa ett halvmaraton i september. Han gjorde en plan: springa tre gånger i veckan och sluta äta godis. – Det krävs viljestyrka, sa hans sambo Elin. Men du klarar det.',
 'De första veckorna var Jonas mycket disciplinerad. Han sprang varje måndag, onsdag och lördag, även när det snöade. Men i mars blev han odisciplinerad. Det var mörkt och kallt, och soffan var en stor frestelse.',
 'En kväll stod en skål med godis på bordet. Han försökte motstå den i en timme. Till slut var det för lätt att falla för frestelsen, och han åt upp allt. Efteråt förstod han att han måste skärpa sig.',
 'I april var han sjuk i två veckor. Han tappade all kondition och ville ge upp. Elin sa att det inte var farligt att ge efter ibland, men att han inte skulle sluta helt. Han lyckades ta sig samman och började springa igen.',
 'Det som hjälpte mest var självdisciplin och en enkel regel: aldrig två dagar i rad utan träning. I september sprang Jonas hela loppet. – Det var inte snabbt, säger han och ler. Men jag kom i mål!',
 ], [
  ch('q1', 'detail', 'Hur ofta skulle Jonas springa enligt planen?', ['Tre gånger i veckan', 'Varje dag', 'En gång i veckan', 'Två gånger i månaden'],
     'Han gjorde en plan: springa tre gånger i veckan och sluta äta godis.', '{週|しゅう}に3{回|かい}{走|はし}る{計画|けいかく}でした。'),
  ch('q2', 'usage', 'Vad betyder det att Jonas föll för frestelsen?', ['Han åt godiset fast han inte borde.', 'Han ramlade när han sprang.', 'Han slutade äta godis.', 'Han köpte nya skor.'],
     'Till slut var det för lätt att falla för frestelsen, och han åt upp allt.', '「falla för frestelsen」は、{誘惑|ゆうわく}に{負|ま}けて、すべきでないことをしてしまうことです。'),
  tf('q3', 'detail', 'Jonas var disciplinerad hela våren.', False,
     'Men i mars blev han odisciplinerad.', '3{月|がつ}には{規律|きりつ}がなくなってしまいました。'),
  tf('q4', 'inference', 'Jonas började träna igen efter att han hade varit sjuk.', True,
     'Han lyckades ta sig samman och började springa igen.', '{気|き}を{取|と}り{直|なお}して、また{走|はし}り{始|はじ}めました。'),
  ch('q5', 'detail', 'Vilken regel hjälpte Jonas mest?', ['Aldrig två dagar i rad utan träning', 'Aldrig äta godis', 'Springa varje morgon', 'Träna med Elin'],
     'Det som hjälpte mest var självdisciplin och en enkel regel: aldrig två dagar i rad utan träning.', '「トレーニングなしの{日|ひ}を2{日続|ふつかつづ}けない」というルールです。'),
 ])
conv = ('Ni pratar om viljestyrka, disciplin och frestelser.',
 ['Vad är din största frestelse?', 'När har du behövt mycket viljestyrka?', 'Är du disciplinerad eller odisciplinerad med träning eller studier?', 'Vad gör du när du vill ge upp?'])
v3(204, 'viljestyrka-och-disciplin', 'Viljestyrka och disciplin', '{意志|いし}の{力|ちから}と{規律|きりつ}',
   'Lär dig prata om att hålla fast vid ett beslut, om att stå emot eller ge efter för frestelser och om hur man tar nya tag när det går dåligt.',
   '{決|き}めたことをやり{通|とお}すこと、{誘惑|ゆうわく}に{耐|た}えたり{負|ま}けたりすること、うまくいかないときにどう{気|き}を{取|と}り{直|なお}すかについて{話|はな}せるようになります。',
   'B2', reading, conv, tags=['vilja', 'vanor', 'människan'])
