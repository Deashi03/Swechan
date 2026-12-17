import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v3 import *
reading = ('Två vänner för livet', [
 'Karin och Lisa är jämnåriga. De gick i samma klass i skolan och har mycket gemensamt: båda tycker om att läsa, laga mat och gå långa promenader. Karin har alltid sagt att Lisa är en vän för livet.',
 'Karins vänkrets är inte så stor, men hennes umgängeskrets är större. Hon har en vänskaplig relation med kollegorna och grannarna, men det är Lisa hon ringer när något är svårt.',
 'Förra våren blev de ändå ovänner. Lisa glömde Karins födelsedag, och Karin blev ledsen. När de andra vännerna skulle träffas bjöd Karin inte in Lisa. Lisa kände sig utfryst, och ingen av dem ringde den andra.',
 'Efter tre veckor bestämde Lisa sig för att ta första steget. Hon skickade ett meddelande: ”Jag saknar dig. Kan vi ses och prata?” De träffades på ett kafé och pratade ut i två timmar.',
 '– Jag ville inte frysa ut dig, sa Karin. Jag var bara ledsen. – Och jag borde ha kommit ihåg din dag, sa Lisa. Nu är de vänner igen, och de har lovat varandra att prata direkt nästa gång.',
 ], [
  ch('q1', 'detail', 'Varför blev Karin ledsen?', ['Lisa glömde hennes födelsedag.', 'Lisa flyttade till en annan stad.', 'Lisa sa något dumt om henne.', 'Lisa kom för sent till kaféet.'],
     'Lisa glömde Karins födelsedag, och Karin blev ledsen.', 'リサがカリンの{誕生日|たんじょうび}を{忘|わす}れたからです。'),
  tf('q2', 'detail', 'Karin tog första steget efter bråket.', False,
     'Efter tre veckor bestämde Lisa sig för att ta första steget.', '{先|さき}に{連絡|れんらく}したのはリサです。'),
  ch('q3', 'usage', 'Vad betyder det att Karin och Lisa pratade ut?', ['De pratade om problemet tills de förstod varandra.', 'De pratade mycket högt.', 'De slutade prata med varandra.', 'De pratade om andra vänner.'],
     'De träffades på ett kafé och pratade ut i två timmar.', '「prata ut」は、お{互|たが}いを{理解|りかい}するまで{問題|もんだい}について{話|はな}し{合|あ}うことです。'),
  tf('q4', 'inference', 'Karin har fler bekanta än nära vänner.', True,
     'Karins vänkrets är inte så stor, men hennes umgängeskrets är större.', '{友達|ともだち}の{輪|わ}は{小|ちい}さいですが、{付|つ}き{合|あ}いの{範囲|はんい}はもっと{広|ひろ}いので、{知|し}り{合|あ}いのほうが{多|おお}いと{分|わ}かります。'),
  ch('q5', 'detail', 'Vad har Karin och Lisa lovat varandra?', ['Att prata direkt nästa gång.', 'Att aldrig bli ovänner igen.', 'Att träffas varje vecka.', 'Att inte glömma någon födelsedag.'],
     'Nu är de vänner igen, och de har lovat varandra att prata direkt nästa gång.', '{次|つぎ}はすぐに{話|はな}すと{約束|やくそく}しました。'),
 ])
conv = ('Ni pratar om vänskap och om hur man blir sams efter ett bråk.',
 ['Har du en vän för livet? Hur träffades ni?', 'Är det lätt eller svårt för dig att ta första steget efter ett bråk?', 'Vad är skillnaden mellan en vän och en bekant för dig?', 'Hur gör man när man blir sams i Japan?'])
v3(141, 'vanner-ovanner-och-att-prata-ut', 'Vänner, ovänner och att prata ut', '{友達|ともだち}、{仲|なか}たがい、{話|はな}し{合|あ}い',
   'Lär dig prata om din vänkrets och om vänner som är lika gamla som du, och berätta vad som händer när vänner blir osams och hur man blir sams igen.',
   '{自分|じぶん}の{交友関係|こうゆうかんけい}や{同年代|どうねんだい}の{友達|ともだち}について{話|はな}し、{友達|ともだち}と{仲|なか}たがいしたときに{何|なに}が{起|お}こるか、どうやって{仲直|なかなお}りするかを{説明|せつめい}できるようになります。',
   'B1', reading, conv, tags=['vänskap', 'relationer', 'människan'])
