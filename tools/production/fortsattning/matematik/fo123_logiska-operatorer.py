import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fo import *
fix('s.omvändning.1', explanation={
 'sv': 'Omvändningen av ”om A, så B” är ”om B, så A”. Även om en implikation är sann behöver omvändningen inte vara det: om det regnar är gatan blöt, men en blöt gata kan också bero på att någon har hällt vatten på den. Att tro att omvändningen alltid gäller är ett vanligt tankefel.',
 'ja': '「AならばB」の{逆|ぎゃく}は「BならばA」です。もとの{命題|めいだい}が{正|ただ}しくても、{逆|ぎゃく}が{正|ただ}しいとはかぎりません。{雨|あめ}が{降|ふ}れば{道|みち}はぬれますが、{道|みち}がぬれているのは、だれかが{水|みず}をまいたからかもしれません。{逆|ぎゃく}もいつも{成|な}り{立|た}つと{考|かんが}えるのは、よくある{考|かんが}え{違|ちが}いです。'})
fix('s.sats.4', examples=[{'sv': 'Han tog sats och hoppade så långt han kunde.', 'ja': '{彼|かれ}は{助走|じょそう}をつけて、できるだけ{遠|とお}くへ{跳|と}びました。'}])
reading = ('Sant, falskt och logiska ord', [
 'Logik är grunden för bevis i matematiken och för datorer. Ett påstående är något som är antingen sant eller falskt. Med logiska ord kan man koppla ihop påståenden till nya. En konjunktion, ”A och B”, är sann bara om båda delarna är sanna. En disjunktion, ”A eller B”, är sann om minst en av delarna är sann.',
 'En negation vänder på påståendet. Negationen av ”lampan lyser” är ”lampan lyser inte”. För att se hur ett sammansatt påstående fungerar kan man göra en sanningstabell. Med två påståenden får tabellen fyra rader, en för varje kombination av sant och falskt.',
 'En implikation har formen ”om A, så B”, till exempel ”om det regnar, så blir gatan blöt”. Omvändningen är ”om gatan är blöt, så regnar det”. Den gäller inte, eftersom gatan kan vara blöt av andra skäl. Om både en implikation och dess omvändning är sanna har man en ekvivalens.',
 'En sats är ett påstående som har bevisats, till exempel Pythagoras sats. Många satser handlar om ordnade par, som punkter i ett koordinatsystem. Där spelar ordningen roll: (2, 5) och (5, 2) är olika punkter.',
 'Logik används också när datorer söker. Om en dator letar efter ett namn i en lista i bokstavsordning, kan den halvera listan varje gång: är namnet i den första eller den andra halvan? En lista med tusen namn kräver då bara ungefär tio steg.'],
 [ch('q1', 'detail', 'När är en konjunktion sann?', ['När båda delarna är sanna', 'När minst en del är sann', 'När båda delarna är falska', 'Alltid'],
     'En konjunktion, ”A och B”, är sann bara om båda delarna är sanna.', '{連言|れんげん}は、{両方|りょうほう}が{真|しん}のときだけ{真|しん}です。'),
  ch('q2', 'detail', 'Hur många rader har en sanningstabell med två påståenden?', ['Fyra', 'Två', 'Tre', 'Åtta'],
     'Med två påståenden får tabellen fyra rader, en för varje kombination av sant och falskt.', '{命題|めいだい}が2つなら、{真理値表|しんりちひょう}は4{行|ぎょう}です。'),
  tf('q3', 'inference', 'Om gatan är blöt vet man säkert att det regnar.', False,
     'Den gäller inte, eftersom gatan kan vara blöt av andra skäl.', '{道|みち}がぬれている{理由|りゆう}はほかにもあるので、{逆|ぎゃく}は{成|な}り{立|た}ちません。'),
  ch('q4', 'usage', 'Vad kallas ett påstående som har bevisats?', ['En sats', 'En negation', 'En omvändning', 'En disjunktion'],
     'En sats är ett påstående som har bevisats, till exempel Pythagoras sats.', '{証明|しょうめい}された{命題|めいだい}は{定理|ていり}と{呼|よ}ばれます。'),
  tf('q5', 'detail', 'En dator behöver ungefär tio steg för att hitta ett namn i en lista med tusen namn i bokstavsordning.', True,
     'En lista med tusen namn kräver då bara ungefär tio steg.', '{毎回|まいかい}{半分|はんぶん}にすれば、{千人|せんにん}のリストでも{約|やく}10{回|かい}で{見|み}つかります。')])
conv = ('Ni pratar om logik i vardagen och i matematiken.',
 ['Kan du hitta på en implikation om vädret som är sann, men där omvändningen inte är det?', 'När betyder ”eller” i vardagen ”det ena eller det andra, men inte båda”?',
  'Vilken matematisk sats kommer du ihåg från skolan?', 'Hur letar du efter ett ord i en ordbok? Liknar det att halvera en lista?'])
fo(123, 'logiska-operatorer', 'Logiska operatorer', '{論理演算子|ろんりえんざんし}',
   'Lär dig koppla ihop påståenden med logiska ord, avgöra när de är sanna och förklara varför en sann regel inte alltid gäller åt andra hållet.',
   '{論理|ろんり}の{言葉|ことば}で{命題|めいだい}を{結|むす}びつけ、それがいつ{真|しん}になるかを{判断|はんだん}し、{正|ただ}しい{規則|きそく}でも{逆|ぎゃく}が{成|な}り{立|た}つとはかぎらない{理由|りゆう}を{説明|せつめい}できるようになります。',
   'C1', reading, conv, tags=['matematik', 'logik'])
