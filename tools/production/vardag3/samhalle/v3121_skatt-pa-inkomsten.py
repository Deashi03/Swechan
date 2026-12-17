import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v3 import *
reading = ('Vart tar skatten vägen?', [
 'Maria har börjat jobba som undersköterska i Uppsala. Hennes bruttolön är 31 000 kronor i månaden, men på kontot kommer det bara in ungefär 24 000 kronor. Skillnaden är skatten. Nettolönen är alltså lägre än lönen i hennes avtal.',
 'Det är arbetsgivaren som drar skatt från lönen och betalar den till Skatteverket. Hur mycket som dras står i en skattetabell, och den beror på vilken kommun man bor i. Det mesta av Marias inkomstskatt är kommunalskatt. Den går till kommunen och regionen och betalar till exempel skola och sjukvård.',
 'Statlig inkomstskatt betalar man bara på den del av inkomsten som är över en viss gräns. Dit når Maria inte. Tack vare jobbskatteavdraget blir skatten på hennes lön också lite lägre.',
 'Skatten som dras varje månad är en preliminärskatt. På våren deklarerar Maria. I deklarationen kan hon göra avdrag, till exempel för resor till jobbet om de är långa. Om hon har betalat för mycket skatt får hon pengar tillbaka, och om hon har betalat för lite får hon kvarskatt.',
 'Man betalar inte skatt på allt. Barnbidraget är till exempel fritt från skatt. Men på lön för ett extrajobb betalar man alltid skatt, även om det bara är några timmar i veckan. Den som tar svartjobb betalar ingen skatt och får inte heller pension för de pengarna.'],
 [ch('q1', 'usage', 'Vad är skillnaden mellan Marias bruttolön och nettolön?', ['Skatten', 'Hyran', 'Pensionen', 'Barnbidraget'],
     'Skillnaden är skatten.', '{額面給与|がくめんきゅうよ}と{手取|てど}りの{差|さ}は{税金|ぜいきん}です。'),
  ch('q2', 'detail', 'Vem betalar skatten på Marias lön till Skatteverket?', ['Arbetsgivaren', 'Maria själv', 'Kommunen', 'Banken'],
     'Det är arbetsgivaren som drar skatt från lönen och betalar den till Skatteverket.', '{雇用主|こようぬし}が{税金|ぜいきん}を{天引|てんび}きして{税務署|ぜいむしょ}に{納|おさ}めます。'),
  ch('q3', 'detail', 'När får man kvarskatt?', ['När man har betalat för lite skatt under året', 'När man har betalat för mycket skatt', 'När man deklarerar tidigt', 'När man får barnbidrag'],
     'Om hon har betalat för mycket skatt får hon pengar tillbaka, och om hon har betalat för lite får hon kvarskatt.', '{年|ねん}の{途中|とちゅう}に{払|はら}った{税金|ぜいきん}が{足|た}りなかったときです。'),
  tf('q4', 'detail', 'Maria betalar statlig inkomstskatt.', False,
     'Dit når Maria inte.', 'マリアの{収入|しゅうにゅう}はその{境目|さかいめ}より{低|ひく}いので、{国|くに}の{所得税|しょとくぜい}は{払|はら}いません。'),
  tf('q5', 'inference', 'Den som tar svartjobb kan få lägre pension.', True,
     'Den som tar svartjobb betalar ingen skatt och får inte heller pension för de pengarna.', '{闇|やみ}{仕事|しごと}の{収入|しゅうにゅう}は{年金|ねんきん}につながりません。')])
conv = ('Ni pratar om skatt på lön och om deklarationen.',
 ['Hur mycket skatt betalar man på lön i ditt hemland, ungefär?', 'Tycker du att det är bra att arbetsgivaren drar skatten?',
  'Har du deklarerat i Sverige? Hur gick det?', 'Varför är svartjobb ett problem för både personen och samhället?'])
v3(121, 'skatt-pa-inkomsten', 'Skatt på inkomsten', '{所得|しょとく}にかかる{税金|ぜいきん}',
   'Här lär du dig hur skatten på lönen fungerar i Sverige. Du förstår skillnaden mellan bruttolön och nettolön, vet vem som drar skatten och kan berätta vad som händer när du deklarerar på våren.',
   'スウェーデンで{給料|きゅうりょう}にかかる{税金|ぜいきん}のしくみを{学|まな}びます。{額面|がくめん}と{手取|てど}りの{違|ちが}い、だれが{税金|ぜいきん}を{天引|てんび}きするかがわかり、{春|はる}の{確定申告|かくていしんこく}で{何|なに}が{起|お}こるかを{話|はな}せるようになります。',
   'B2', reading, conv, tags=['vardag', 'privatekonomi', 'skatt'],
   factSources=[{'text': 'Inkomstskatten består av kommunalskatt och, över en viss inkomstgräns, statlig inkomstskatt på 20 procent. Arbetsgivaren drar preliminärskatt enligt skattetabellen.', 'source': 'Skatteverket: Belopp och procent – inkomstår 2026; Inkomstskattelagen (1999:1229)', 'checked': '2026-12-02', 'recheck': 'årligen'},
                {'text': 'Jobbskatteavdraget infördes 2007 och ingår i skattetabellerna.', 'source': 'Skatteverket: Jobbskatteavdrag', 'checked': '2026-12-02', 'recheck': 'aldrig'},
                {'text': 'Barnbidraget är skattefritt.', 'source': 'Försäkringskassan: Barnbidrag; Inkomstskattelagen (1999:1229)', 'checked': '2026-12-02', 'recheck': 'årligen'}])
