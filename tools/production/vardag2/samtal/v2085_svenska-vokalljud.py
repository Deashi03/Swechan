import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v2 import *

reading = ('Nio vokaler i stället för fem', [
 'Kenji har bott i Malmö i ett år. Han förstår mycket svenska, men uttalet är svårt. Varje tisdag går han på en kurs där man övar på uttal. Läraren heter Ingrid.',
 '– Svenskan har nio vokaler, och de kan låta på många fler sätt, säger Ingrid. Japanskan har bara fem vokalljud. Därför måste ni lära er att höra skillnad på ljud som låter nästan likadant. Hon säger ord med i, y och u långsamt, och klassen säger dem efter henne.',
 'Kenji tittar på sin mun i telefonen. För att säga y ska han säga i men runda läpparna. Tungan ligger högt, nära gommen, och tungspetsen är bakom de nedre tänderna. Kenji härmar Ingrid. – Bra! Nu låter det som ett riktigt y.',
 'Sedan kommer det svenska u, som i hus. Det ljudet finns inte på japanska, och Kenji tycker att det är svårt att säga. Ingrid säger att han inte ska gapa: munnen ska vara nästan stängd, och läpparna ska vara runda.',
 'Hemma lyssnar Kenji på orden i en app. Han övar på dem och säger dem högt. Uttalet blir lite bättre för varje vecka.',
 ], [
  ch('q1', 'detail', 'Hur många vokalljud har japanskan enligt Ingrid?', ['Fem', 'Nio', 'Tre', 'Sju'],
     'Japanskan har bara fem vokalljud.', '{日本語|にほんご}の{母音|ぼいん}は5つだけです。'),
  ch('q2', 'usage', 'Vad ska Kenji göra med läpparna för att säga y?', ['Runda dem', 'Öppna munnen stort', 'Bita ihop dem', 'Le med dem'],
     'För att säga y ska han säga i men runda läpparna.', 'y を{言|い}うには、i を{言|い}いながら{唇|くちびる}を{丸|まる}めます。'),
  ch('q3', 'detail', 'Var ska tungan ligga när man säger y?', ['Högt, nära gommen', 'Lågt i munnen', 'Utanför munnen', 'Mellan tänderna'],
     'Tungan ligger högt, nära gommen, och tungspetsen är bakom de nedre tänderna.', '{舌|した}は{高|たか}い{位置|いち}、{上|うわ}あごの{近|ちか}くにあります。'),
  tf('q4', 'detail', 'Det svenska u finns också på japanska.', False,
     'Det ljudet finns inte på japanska, och Kenji tycker att det är svårt att säga.', 'その{音|おと}は{日本語|にほんご}にはありません。'),
  tf('q5', 'inference', 'Kenji övar på uttalet även hemma.', True,
     'Han övar på dem och säger dem högt.', 'ケンジは{家|いえ}でも{言葉|ことば}を{声|こえ}に{出|だ}して{練習|れんしゅう}しています。'),
 ])
conv = ('Ni pratar om svenskt uttal och om ljud som är svåra.',
 ['Vilka svenska vokaler är svårast för dig?', 'Hur övar du på uttal?',
  'Brukar du härma svenskar när du lär dig nya ord?', 'Vilka japanska ljud tror du är svåra för svenskar?'])
v2(85, 'svenska-vokalljud-och-munnen', 'Svenska vokalljud', 'スウェーデン{語|ご}の{母音|ぼいん}',
   'Lär dig prata om hur man säger svenska vokaler och förstå när en lärare förklarar vad du ska göra med munnen.',
   'スウェーデン{語|ご}の{母音|ぼいん}の{発音|はつおん}について{話|はな}し、{口|くち}の{動|うご}かし{方|かた}についての{先生|せんせい}の{説明|せつめい}がわかるようになります。',
   'B1', reading, conv, tags=['uttal', 'språk'],
   factSources=[('Svenskan har nio vokalbokstäver: a, e, i, o, u, y, å, ä och ö.', 'Svenska Akademiens ordlista (SAOL), alfabetet', 'aldrig'),
                ('Japanskan har fem vokalljud: a, i, u, e och o.', 'Nationalencyklopedin, uppslagsordet japanska', 'aldrig')])
