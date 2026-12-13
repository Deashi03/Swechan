import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from vd import *
fix('s.vetgirig.1', explanation={
 'sv': 'Vetgirig betyder att man gärna vill veta och lära sig mer, särskilt fakta och hur saker fungerar. En vetgirig person läser mycket och ställer många frågor. Ordet är positivt och används ofta om barn och elever. Det handlar om kunskap, inte om att vilja veta saker om andra människor.',
 'ja': '「vetgirig」は、とくに{事実|じじつ}や{物事|ものごと}のしくみについて、もっと{知|し}りたい・{学|まな}びたいと{思|おも}っていることです。そういう{人|ひと}はよく{本|ほん}を{読|よ}み、たくさん{質問|しつもん}をします。よい{意味|いみ}の{言葉|ことば}で、{子|こ}どもや{生徒|せいと}についてよく{使|つか}います。{知識|ちしき}についての{言葉|ことば}で、ほかの{人|ひと}のことを{知|し}りたがるという{意味|いみ}ではありません。'})
reading = ('Aldrig för gammal', [
 'Karin är över femtio år och nybörjare på piano. Hon har alltid velat spela, men hon har aldrig haft tid. I våras ville hon prova på en lektion. Det var så roligt att hon tar lektioner varje vecka nu. Hennes man Lars går en kurs i japanska på kvällarna.',
 'I början var Karin ovan vid allt. Hon fick lära sig från grunden: hur man sitter och hur händerna ska ligga. Hennes lärare säger att det är svårt att lära sig allt på egen hand.',
 'Karins dotter Elsa är självlärd. Hon lärde sig spela med hjälp av filmer på internet. Elsa är snabblärd och vetgirig, och hon vill alltid veta mer. När hon hittar en ny sång vill hon genast kunna spela den.',
 'Karin lyssnar noga på allt som läraren säger, men det går långsamt. Läraren har haft många vuxna elever. Han ber henne att inte stressa. – Alla behöver tid för att lära sig, säger han.',
 'Karin behövde inte kunna något innan hon började, och det var bra. Nu tycker hon att det är roligt att lära sig nya saker. – Man är aldrig för gammal för att lära sig något nytt, säger hon.'],
 [ch('q1', 'detail', 'Hur lärde sig Elsa att spela?', ['Med hjälp av filmer på internet', 'Hos en lärare', 'På en kurs på kvällarna', 'Av sin mamma'],
     'Hon lärde sig spela med hjälp av filmer på internet.', 'インターネットの{動画|どうが}を{見|み}て{弾|ひ}けるようになりました。'),
  tf('q2', 'detail', 'Karin har spelat piano sedan hon var barn.', False,
     'Karin är över femtio år och nybörjare på piano.', 'カリンは50{歳|さい}を{過|す}ぎていて、ピアノの{初心者|しょしんしゃ}です。'),
  ch('q3', 'usage', 'Vilket ord beskriver en person som har lärt sig något utan lärare?', ['Självlärd', 'Nybörjare', 'Ovan', 'Snabblärd'],
     'Karins dotter Elsa är självlärd.', '{先生|せんせい}なしで{学|まな}んだ{人|ひと}は「självlärd（{独学|どくがく}の）」です。'),
  ch('q4', 'detail', 'Vad säger läraren till Karin?', ['Att alla behöver tid för att lära sig', 'Att hon spelar för högt', 'Att hon ska gå en annan kurs', 'Att hon ska öva på egen hand'],
     '– Alla behöver tid för att lära sig, säger han.', '{先生|せんせい}は「{誰|だれ}でも{学|まな}ぶには{時間|じかん}がかかる」と{言|い}います。'),
  tf('q5', 'inference', 'Karin tycker att vuxna också kan lära sig nya saker.', True,
     '– Man är aldrig för gammal för att lära sig något nytt, säger hon.', '「{新|あたら}しいことを{学|まな}ぶのに{年|とし}を{取|と}りすぎているということはない」と{言|い}っています。')])
conv = ('Ni pratar om att lära sig något nytt som vuxen.',
 ['Vad skulle du vilja lära dig från grunden?', 'Har du lärt dig något på egen hand?', 'Är du snabblärd, eller behöver du mycket tid?', 'Vill du hellre gå en kurs eller ta lektioner? Varför?'])
vd(23, 'borja-lara-sig-nagot', 'Börja lära sig något', '{何|なに}かを{習|なら}い{始|はじ}める',
   'Lär dig berätta hur du lär dig något nytt, på en kurs, med en lärare eller själv, och beskriva hur snabbt det går.',
   '{講座|こうざ}や{先生|せんせい}について、または{自分|じぶん}で{新|あたら}しいことをどう{学|まな}んでいるかを{話|はな}し、どのくらい{早|はや}く{覚|おぼ}えられるかを{説明|せつめい}できるようになります。',
   'B1', reading, conv, tags=['lärande', 'fritid'])
