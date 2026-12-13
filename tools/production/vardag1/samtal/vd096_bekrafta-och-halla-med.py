import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from vd import *
fix('s.mm.1', usageNote={'sv': 'Många svenskar säger också ett kort ja när de drar in luft. Det betyder samma sak som mm.',
                         'ja': '{多|おお}くのスウェーデン{人|じん}は、{息|いき}を{吸|す}いながら{短|みじか}く「ja」と{言|い}うこともあります。mmと{同|おな}じ{意味|いみ}です。'})
fix('s.absolut.2', examples=[{'sv': 'Du får absolut inte röka här.', 'ja': 'ここでは{絶対|ぜったい}にたばこを{吸|す}ってはいけません。'}])
reading = ('Erik ringer sin mamma', [
 'Erik pratar i telefon med sin mamma. Hon pratar mycket, och Erik säger mest mm. Aiko sitter bredvid och hör allt.',
 '– Ni kommer på söndag, eller hur? frågar mamma. – Ja, det stämmer, säger Erik. Vid tolv. – Och Mia fyller nio i maj? – Helt rätt!',
 'Sedan berättar mamma att grannens hund har varit sjuk. – Jaha, säger Erik. Är den bättre nu? – Ja, nu mår den bra igen, svarar mamma.',
 '– Kan ni ta med en kaka? frågar hon. – Visst! säger Erik. – Och Leo får väl spela på min dator? – Absolut, han blir jätteglad. Sedan säger mamma att Erik borde klippa sig. Erik byter ämne direkt: – Hur är vädret hos dig?',
 'När samtalet är slut skrattar Aiko. – Din mamma har rätt, du borde klippa dig, säger hon. – Okej, jag håller med, säger Erik. Men säg inte det till henne! – Just det, vi måste ju köpa en kaka också, säger Aiko.'],
 [ch('q1', 'detail', 'När ska familjen hälsa på Eriks mamma?', ['På söndag', 'På lördag', 'I maj', 'I kväll'],
     '– Ni kommer på söndag, eller hur? frågar mamma.', 'お{母|かあ}さんは「{日曜日|にちようび}に{来|く}るのよね？」と{聞|き}きます。'),
  ch('q2', 'usage', 'Varför säger Erik mest ”mm” i telefonen?', ['Han visar att han lyssnar', 'Han är arg', 'Han har inte förstått', 'Han vill sluta prata'],
     'Hon pratar mycket, och Erik säger mest mm.', 'お{母|かあ}さんがたくさん{話|はな}すので、エリックは{聞|き}いていることを{示|しめ}すために「mm（うん）」と{言|い}います。'),
  tf('q3', 'usage', 'När Erik säger ”Helt rätt!” stämmer det som mamma säger.', True,
     '– Och Mia fyller nio i maj? – Helt rätt!', 'ミアは5{月|がつ}に9{歳|さい}になります。お{母|かあ}さんの{言|い}うことは{合|あ}っています。'),
  ch('q4', 'inference', 'Varför byter Erik ämne?', ['Han vill inte prata om sitt hår', 'Han vill veta hur hunden mår', 'Han måste gå', 'Han hörde inte vad mamma sa'],
     'Erik byter ämne direkt: – Hur är vädret hos dig?', '{髪|かみ}を{切|き}るべきだと{言|い}われて、エリックはすぐに{話題|わだい}を{変|か}えます。'),
  tf('q5', 'inference', 'Aiko tycker också att Erik borde klippa sig.', True,
     '– Din mamma har rätt, du borde klippa dig, säger hon.', 'アイコは「お{母|かあ}さんの{言|い}うとおり、{髪|かみ}を{切|き}ったほうがいいよ」と{言|い}います。')])
conv = ('Du pratar i telefon med en släkting eller en vän som berättar mycket.',
 ['Vilka små ord säger man på japanska när någon pratar?', 'När säger du visst, och när säger du absolut?',
  'Hur byter du ämne när du inte vill prata om något?', 'Är det lätt eller svårt för dig att säga att någon har rätt?'])
vd(96, 'bekrafta-och-halla-med', 'Bekräfta och hålla med', '{確認|かくにん}と{同意|どうい}',
   'Lär dig visa att du lyssnar, säga att något stämmer, hålla med och svara ja på olika sätt.',
   '{聞|き}いていることを{示|しめ}し、{何|なに}かが{合|あ}っていると{言|い}い、{賛成|さんせい}し、いろいろな{言|い}い{方|かた}で「はい」と{答|こた}えられるようになります。',
   'A2', reading, conv, tags=['samtal', 'kommunikation', 'hålla med'])
