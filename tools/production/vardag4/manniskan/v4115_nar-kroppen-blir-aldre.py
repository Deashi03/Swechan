import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v4 import *
fix('s.åldrande.1', examples=[{'sv': 'Grått hår är ett naturligt tecken på åldrande.', 'ja': '{白髪|しらが}は{老化|ろうか}の{自然|しぜん}なしるしです。'}])
reading = ('Morfar fyller åttio', [
 'På lördag fyller Annas morfar Gunnar åttio år. Hela familjen samlas i hans lägenhet i Västerås. Gunnar är gråhårig sedan länge, och han har många rynkor när han skrattar. Det gör han ofta.',
 'Anna tittar på gamla foton med sin bror Jonas. På ett foto från sjuttiotalet har morfar tjockt, mörkt hår. – Han började tappa håret när han var femtio, säger Jonas. – Nu har han nästan inget kvar.',
 'Morfar har sina krämpor. Han har ledvärk i knäna när det är kallt, och han har fått åldersfläckar på händerna. Han har också en hörselnedsättning, så alla måste prata högt och tydligt när de sitter vid bordet.',
 'Ändå är han pigg för sin ålder. Han promenerar varje dag och läser tidningen varje morgon. – Åldrandet går inte att stoppa, men man kan röra på sig, säger han.',
 'Hans fru, Annas mormor, är demenssjuk och bor på ett boende. Efter kaffet åker alla dit med tårta. Mormor känner inte igen Anna i dag, men hon sjunger med när de andra sjunger för morfar.'],
 [ch('q1', 'detail', 'Hur gammal blir morfar på lördag?', ['Åttio år', 'Sjuttio år', 'Femtio år', 'Nittio år'],
     'På lördag fyller Annas morfar Gunnar åttio år.', '{土曜日|どようび}に、アンナのおじいさんのグンナルは80{歳|さい}になります。'),
  tf('q2', 'detail', 'Morfar hade mörkt hår när han var ung.', True,
     'På ett foto från sjuttiotalet har morfar tjockt, mörkt hår.', '70{年代|ねんだい}の{写真|しゃしん}では、おじいさんは{濃|こ}い{黒|くろ}っぽい{髪|かみ}をしています。'),
  ch('q3', 'inference', 'Varför måste alla prata högt vid bordet?', ['Morfar hör sämre än förut.', 'Det är många barn där.', 'Morfar tycker om höga ljud.', 'Radion står på.'],
     'Han har också en hörselnedsättning, så alla måste prata högt och tydligt när de sitter vid bordet.', 'おじいさんは{耳|みみ}が{聞|き}こえにくくなっているので、みんな{大|おお}きな{声|こえ}ではっきり{話|はな}さなければなりません。'),
  ch('q4', 'usage', 'Vad betyder ”pigg för sin ålder”?', ['Piggare än andra som är lika gamla.', 'Piggare än när han var ung.', 'Lika trött som andra gamla.', 'Pigg bara på morgonen.'],
     'Ändå är han pigg för sin ålder.', '「för sin ålder」は、{同|おな}じ{年齢|ねんれい}のほかの{人|ひと}とくらべることです。おじいさんは{年|とし}のわりに{元気|げんき}です。'),
  tf('q5', 'detail', 'Mormor bor i samma lägenhet som morfar.', False,
     'Hans fru, Annas mormor, är demenssjuk och bor på ett boende.', 'おばあさんは{認知症|にんちしょう}で、{施設|しせつ}に{住|す}んでいます。')])
conv = ('Ni pratar om att bli äldre och om äldre människor ni känner.',
 ['Vad gör du för att må bra när du blir äldre?', 'Känner du någon som är pigg för sin ålder? Berätta.',
  'Hur bor äldre människor i Japan och i Sverige?', 'Vad tycker du är det svåraste med åldrandet?'])
v4(115, 'nar-kroppen-blir-aldre', 'När kroppen blir äldre', '{体|からだ}が{年|とし}をとるとき',
   'Lär dig beskriva hur kroppen förändras med åren och prata om vanliga problem som äldre människor har.',
   '{年|とし}とともに{体|からだ}がどう{変|か}わるかを{説明|せつめい}し、{高齢者|こうれいしゃ}によくある{問題|もんだい}について{話|はな}せるようになります。',
   'B2', reading, conv, tags=['vardag', 'kroppen', 'åldrande'])
