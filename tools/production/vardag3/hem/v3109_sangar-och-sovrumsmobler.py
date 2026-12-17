import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v3 import *

reading = ('Gäster till helgen', [
 'På fredag kommer Eriks syster och hennes man på besök. De ska sova två nätter hos familjen. Aiko och Erik har mycket att göra innan dess.',
 'Mia och Leo sover i en våningssäng i sitt rum. Mia sover alltid uppe. Nu ska Leo flytta in till henne, och Mia får sova nere. – Bara i två nätter, säger Aiko.',
 'I Leos rum står en enkelsäng. Den är för liten för två vuxna. Erik hämtar en gammal dubbelsäng från förrådet. Madrassen är lite hård, så han lägger en bäddmadrass ovanpå. – Nu blir den skönare, säger han.',
 'Sedan gör Aiko sängen med rena sängkläder. Först lägger hon lakanet på madrassen. Hon tar fram två täcken och sätter påslakan på dem. Till sist sätter hon örngott på kuddarna.',
 'På fredag kväll visar Mia rummet för sin faster. – Sängen är jättefin, säger fastern. Mia ler: – Det var jag som valde påslakanen!'],
 [ch('q1', 'detail', 'Hur länge ska gästerna stanna?', ['Två nätter', 'En vecka', 'En natt', 'Tre nätter'],
     'De ska sova två nätter hos familjen.', 'お{客|きゃく}さんは2{晩|ばん}{泊|と}まります。'),
  tf('q2', 'detail', 'Mia brukar sova nere i våningssängen.', False,
     'Mia sover alltid uppe.', 'ミアはいつも2{段|だん}ベッドの{上|うえ}で{寝|ね}ています。'),
  ch('q3', 'inference', 'Varför hämtar Erik en dubbelsäng?', ['Enkelsängen är för liten för två vuxna.', 'Leos säng är trasig.', 'Mia vill ha en ny säng.', 'Han vill sälja den.'],
     'Den är för liten för två vuxna.', 'シングルベッドは{大人|おとな}2{人|ふたり}には{小|ちい}さすぎるからです。'),
  ch('q4', 'usage', 'Vad lägger Erik på madrassen för att sängen ska bli skönare?', ['En bäddmadrass', 'Ett påslakan', 'Ett örngott', 'Ett täcke'],
     'Madrassen är lite hård, så han lägger en bäddmadrass ovanpå.', 'マットレスが{少|すこ}し{固|かた}いので、{上|うえ}にトッパーを{敷|し}きます。'),
  tf('q5', 'detail', 'Aiko sätter örngott på kuddarna sist.', True,
     'Till sist sätter hon örngott på kuddarna.', '{最後|さいご}に、アイコは{枕|まくら}に{枕|まくら}カバーをつけます。')])
conv = ('Ni pratar om sängar, sängkläder och om att ha gäster.',
 ['Sover man oftast i säng eller på futon i Japan? Vad föredrar du?', 'Hur ofta byter du sängkläder?', 'Har du sovit i en våningssäng? Uppe eller nere?', 'Var får gäster sova när de besöker dig?'])
v3(109, 'sangar-och-sovrumsmobler', 'Sängar och sovrumsmöbler', 'ベッドと{寝室|しんしつ}の{家具|かぐ}',
   'Lär dig prata om olika sängar och sängkläder, berätta hur man bäddar en säng och ordna sovplatser när det kommer gäster.',
   'いろいろなベッドや{寝具|しんぐ}について{話|はな}し、ベッドの{整|ととの}え{方|かた}を{説明|せつめい}して、お{客|きゃく}さんが{来|く}るときの{寝|ね}る{場所|ばしょ}を{用意|ようい}できるようになります。',
   'A2', reading, conv, tags=['vardag', 'hemmet', 'sovrum'])
