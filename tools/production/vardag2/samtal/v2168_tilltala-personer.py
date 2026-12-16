import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v2 import *

fix('s.tilltala.1', explanation={'sv': 'Att tilltala någon betyder att man vänder sig till personen och pratar med den. Vid första hjälpen ska man först tilltala en person som ligger stilla, till exempel genom att fråga högt hur det går. Om personen inte svarar tar man försiktigt i axlarna. Ordet kan också betyda att något passar ens smak: Musiken tilltalar mig.',
                                 'ja': '「tilltala」は、{誰|だれ}かのほうを{向|む}いて{話|はな}しかけることです。{応急手当|おうきゅうてあて}では、じっと{倒|たお}れている{人|ひと}にまず「{大丈夫|だいじょうぶ}ですか」と{大|おお}きな{声|こえ}で{呼|よ}びかけます。{返事|へんじ}がなければ、{肩|かた}にそっと{触|ふ}れます。「Musiken tilltalar mig（その{音楽|おんがく}が{気|き}に{入|い}っている）」のように、{好|この}みに{合|あ}うという{意味|いみ}もあります。'})

reading = ('Du eller ni?', [
 'Yuki har just börjat jobba på ett kontor i Uppsala. Hur ska man tilltala sin chef? Det är hennes stora fråga. På första mötet säger chefen: – Hej allihop! Yuki vill visa artighet och säger ni till henne. Chefen skrattar: – Här säger vi du till alla. Säg bara Karin!',
 'I Japan använde Yuki alltid efternamn och titel. På hennes förra jobb i Tokyo var hierarkin mycket tydlig. I Sverige använder man förnamn, även till chefen. Karin heter egentligen Anna Karin, men Karin är hennes tilltalsnamn.',
 'En äldre kollega berättar att man förr skulle titulera människor och till exempel säga doktor Berg i stället för du. Det var svårt. I slutet av 1960-talet började nästan alla säga du till varandra.',
 'Herr och fru ser man i dag mest i brev. Bara på en fin fest kan man höra någon säga: – Mina damer och herrar!',
 'Först tycker Yuki att det känns konstigt att säga du till sin chef. Men hon är öppen för det nya. Efter några månader ser hon sitt gamla jobb i ett nytt ljus: kanske var det inte alltid bra med så mycket hierarki.',
 ], [
  ch('q1', 'detail', 'Vad säger Karin när Yuki säger ni till henne?', ['Att alla säger du till varandra på kontoret', 'Att Yuki ska säga herr och fru', 'Att Yuki ska använda hennes titel', 'Att Yuki ska säga Anna Karin'],
     '– Här säger vi du till alla.', 'カリンは、ここではみんな「du（あなた）」で{話|はな}すと{言|い}います。'),
  ch('q2', 'detail', 'Hur var det på Yukis förra jobb i Tokyo?', ['Hierarkin var mycket tydlig.', 'Alla sa du till chefen.', 'Alla använde förnamn.', 'Det fanns ingen chef.'],
     'På hennes förra jobb i Tokyo var hierarkin mycket tydlig.', '{東京|とうきょう}の{前|まえ}の{職場|しょくば}では、{上下関係|じょうげかんけい}がとてもはっきりしていました。'),
  ch('q3', 'usage', 'Vad betyder det att Karin är chefens tilltalsnamn?', ['Det är det förnamn hon använder i vardagen.', 'Det är hennes efternamn.', 'Det är hennes titel.', 'Det är ett namn som bara barn använder.'],
     'Karin heter egentligen Anna Karin, men Karin är hennes tilltalsnamn.', 'カリンは、ふだん{使|つか}っている{呼|よ}び{名|な}です。'),
  tf('q4', 'detail', 'Svenskar säger ofta herr och fru när de pratar med varandra.', False,
     'Herr och fru ser man i dag mest i brev.', '「herr」や「fru」は、{今|いま}はほとんど{手紙|てがみ}の{中|なか}でしか{見|み}ません。'),
  tf('q5', 'inference', 'Yuki har ändrat sin syn på sitt gamla jobb.', True,
     'Efter några månader ser hon sitt gamla jobb i ett nytt ljus: kanske var det inte alltid bra med så mycket hierarki.', '{数|すう}か{月|げつ}{後|ご}、ユキは{前|まえ}の{仕事|しごと}を{違|ちが}った{見方|みかた}で{見|み}るようになりました。'),
 ])
conv = ('Ni pratar om hur man tilltalar andra i Sverige och i Japan.',
 ['Hur tilltalar du din chef eller din lärare?', 'Vad tycker du om att svenskar säger du till nästan alla?',
  'Har du ett tilltalsnamn som är annorlunda än ditt första förnamn?', 'Har du sett något i ditt hemland i ett nytt ljus efter att du kom till Sverige?'])
v2(168, 'tilltala-personer', 'Tilltala personer', '{人|ひと}への{呼|よ}びかけ{方|かた}',
   'Lär dig hur man tilltalar chefer, kollegor och okända i Sverige och prata om skillnader mot Japan.',
   'スウェーデンで{上司|じょうし}や{同僚|どうりょう}、{知|し}らない{人|ひと}にどう{呼|よ}びかけるかを{学|まな}び、{日本|にほん}との{違|ちが}いについて{話|はな}せるようになります。',
   'B2', reading, conv, tags=['artighet', 'samtal', 'tilltal'],
   factSources=[('Du-reformen skedde i slutet av 1960-talet.', 'Nationalencyklopedin, du-reformen', 'aldrig')])
