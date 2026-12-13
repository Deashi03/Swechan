import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from vd import *
fix('s.frieri.1', examples=[
    {'sv': 'Frieriet skedde på en strand en kväll i juli.', 'ja': 'プロポーズは7{月|がつ}のある{夕方|ゆうがた}、{浜辺|はまべ}で{行|おこな}われました。'},
    {'sv': 'Hon tackade ja till frieriet.', 'ja': '{彼女|かのじょ}はプロポーズを{受|う}け{入|い}れた。'}])
reading = ('Ett mejl med stora nyheter', [
 'Hej Yuki! Jag har stora nyheter. Du vet att Omar och jag träffades på en kurs för två år sedan. Det fanns en gnista mellan oss redan första dagen.',
 'Först var vi särbor. Han bodde i Göteborg och jag i Stockholm, så vi sågs bara på helgerna. Vi flyttade ihop förra året, i en liten lägenhet i Solna. Vi delade på hyran, och det blev mycket billigare för oss båda.',
 'I våras köpte vi en egen lägenhet. Då skrev vi ett samboavtal. En vän sa att det är bra att ha om man går isär. Det kändes lite tråkigt att tänka på det, men nu är det gjort.',
 'Och nu det stora: i lördags friade Omar! Vi gick en promenad vid vattnet, och plötsligt satte han sig på ett knä med en ring i handen. Frieriet var så fint att jag började gråta. Men jag sa ja direkt.',
 'Jag har alltid tyckt att man inte ska förlova sig för tidigt, men nu kändes det rätt. Så nu är jag förlovad! Vi vill gifta oss nästa sommar, och jag hoppas att du kan komma. Vi hörs! Elin'],
 [ch('q1', 'detail', 'Var bodde Omar när de var särbor?', ['I Göteborg', 'I Stockholm', 'I Solna', 'I Uppsala'],
     'Han bodde i Göteborg och jag i Stockholm, så vi sågs bara på helgerna.', 'オマルはヨーテボリ、エリンはストックホルムに{住|す}んでいました。'),
  tf('q2', 'inference', 'Det blev dyrare för Elin när hon och Omar flyttade ihop.', False,
     'Vi delade på hyran, och det blev mycket billigare för oss båda.', '{家賃|やちん}を{分|わ}け{合|あ}ったので、{二人|ふたり}とも{安|やす}くなりました。'),
  ch('q3', 'usage', 'Varför skrev de ett samboavtal?', ['Det är bra att ha om man går isär', 'Banken ville det', 'De skulle gifta sig', 'De ville dela på hyran'],
     'En vän sa att det är bra att ha om man går isär.', '{友達|ともだち}が、{別|わか}れたときのためにあるとよいと{言|い}ったからです。'),
  tf('q4', 'detail', 'Elin behövde tänka länge innan hon svarade på frieriet.', False,
     'Men jag sa ja direkt.', 'エリンはすぐにイエスと{答|こた}えました。'),
  ch('q5', 'detail', 'När vill Elin och Omar gifta sig?', ['Nästa sommar', 'I lördags', 'I våras', 'Om två år'],
     'Vi vill gifta oss nästa sommar, och jag hoppas att du kan komma.', '{二人|ふたり}は{来年|らいねん}の{夏|なつ}に{結婚|けっこん}したいと{思|おも}っています。')])
conv = ('Ni pratar om att bo ihop och gifta sig.',
 ['Är det vanligt att bo ihop innan man gifter sig i Japan? Och i Sverige?', 'Vad tycker du om att vara särbo?',
  'Hur tycker du att ett bra frieri ska vara?', 'Är det bra att skriva ett samboavtal? Varför eller varför inte?'])
vd(179, 'fran-sarbo-till-forlovad', 'Från särbo till förlovad', '{別々|べつべつ}に{住|す}む{恋人|こいびと}から{婚約|こんやく}へ',
   'Lär dig berätta om ett förhållande som blir allt fastare, från att bo på olika ställen till att flytta ihop och förlova sig.',
   '{別々|べつべつ}に{住|す}む{関係|かんけい}から、いっしょに{住|す}み、{婚約|こんやく}するまでの{恋愛|れんあい}の{流|なが}れを{話|はな}せるようになります。',
   'B1', reading, conv, tags=['relationer', 'kärlek', 'boende'])
