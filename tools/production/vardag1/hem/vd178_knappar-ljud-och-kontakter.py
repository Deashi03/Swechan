import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from vd import *
fix('s.sätta-i.1', defSv='Sätta en kontakt i väggen, så att något får el.',
    defJa='{電気|でんき}が{来|く}るように、プラグを{壁|かべ}に{差|さ}し{込|こ}む。')
fix('s.dra-ut-på-tiden.1', explanation={
    'sv': 'Om något drar ut på tiden tar det mycket längre tid än man hade trott, till exempel ett möte eller ett arbete i huset. Det är ett vanligt uttryck när man är lite sur över det.',
    'ja': '「dra ut på tiden」は、{会議|かいぎ}や{家|いえ}の{工事|こうじ}などが{思|おも}ったよりずっと{長|なが}くかかることです。{少|すこ}しいらいらしているときによく{使|つか}います。'})
reading = ('Filmkvällen', [
 'Elin och Jonas har bjudit hem några vänner på film på fredag. Men på fredag eftermiddag skickar Simon ett meddelande: ”Mötet på jobbet drar ut på tiden. Kommer filmkvällen att bli av ändå?” – Ja, vi väntar på dig, svarar Elin.',
 'Klockan åtta är alla där. Jonas vill sätta på tv:n, men ingenting händer. Han trycker på knappen igen och igen. – Kontakten sitter inte i, säger Simon och pekar bakom tv:n. Jonas sätter i den, och nu fungerar det.',
 'Men var är fjärrkontrollen? Alla letar. Till slut hittar Elin den i soffan, under en kudde.',
 'Filmen börjar, och volymen är mycket hög. – Skruva ner lite, säger Elin. Grannarna har ett litet barn som sover. Jonas skruvar ner ljudet.',
 'Mitt i filmen ringer en mobil högt. Alla tittar på Simon. – Förlåt! säger han och ställer den på ljudlöst. – Nu får alla ha mobilen på ljudlöst, säger Jonas och skrattar.'],
 [ch('q1', 'detail', 'Varför är Simon sen?', ['Mötet på jobbet tar längre tid än han trodde.', 'Han har missat bussen.', 'Han är sjuk.', 'Han har glömt filmkvällen.'],
     '”Mötet på jobbet drar ut på tiden.', '{会議|かいぎ}が{長引|ながび}いているので、サイモンは{遅|おく}れます。'),
  tf('q2', 'usage', 'Elin svarar att filmkvällen inte blir av.', False,
     '– Ja, vi väntar på dig, svarar Elin.', 'エリンは「{待|ま}っているよ」と{答|こた}えています。{映画|えいが}の{夜|よる}は{予定|よてい}どおり{行|おこな}われます。'),
  ch('q3', 'detail', 'Varför fungerar inte tv:n först?', ['Kontakten sitter inte i.', 'Fjärrkontrollen är trasig.', 'Volymen är för hög.', 'Det finns ingen el i huset.'],
     '– Kontakten sitter inte i, säger Simon och pekar bakom tv:n.', 'プラグがコンセントに{差|さ}さっていなかったからです。'),
  ch('q4', 'detail', 'Var hittar Elin fjärrkontrollen?', ['I soffan', 'Bakom tv:n', 'I köket', 'I Simons jacka'],
     'Till slut hittar Elin den i soffan, under en kudde.', 'リモコンはソファのクッションの{下|した}にありました。'),
  tf('q5', 'inference', 'Elin vill inte att grannarnas barn ska vakna.', True,
     'Grannarna har ett litet barn som sover.', '{隣|となり}の{家|いえ}の{小|ちい}さな{子|こ}どもが{寝|ね}ているので、エリンは{音|おと}を{小|ちい}さくしてほしいのです。')])
conv = ('Ni pratar om tv, ljud och mobiler hemma, och om planer som inte går som man tänkt.',
 ['Vem hittar alltid fjärrkontrollen hos er?', 'När ställer du mobilen på ljudlöst?',
  'Har du varit med om att något drog ut på tiden så att en plan inte blev av?', 'Hur högt har du volymen när du tittar på film hemma?'])
vd(178, 'satta-pa-och-stanga-av', 'Knappar, ljud och kontakter', 'ボタン・{音|おと}・プラグ',
   'Lär dig prata om att sätta på apparater och ändra ljudet, och säga när en plan tar längre tid eller inte blir av.',
   '{家電|かでん}をつけたり{音|おと}を{調整|ちょうせい}したりすることについて{話|はな}し、{予定|よてい}が{長引|ながび}いたり{中止|ちゅうし}になったりするときに{伝|つた}えられるようになります。',
   'B1', reading, conv, tags=['hem', 'teknik', 'apparater'])
