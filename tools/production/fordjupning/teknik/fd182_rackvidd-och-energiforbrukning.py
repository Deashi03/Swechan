import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
fix('s.tåg.1', defSv='Flera vagnar som sitter ihop och kör efter varandra på spår.')
reading = ('Hur långt kommer en elbil?', [
 'Räckvidden är hur långt en elbil kan köra på en laddning. Tillverkaren anger ett värde, men i verkligheten beror räckvidden på bilens energiförbrukning, och den ändras med väder, väg och förare.',
 'Hastigheten spelar stor roll. På motorvägen måste bilen hela tiden ta sig fram genom luften, och då går det åt mycket energi. I stadstrafik kör bilen långsammare och kan få tillbaka energi när den bromsar. Därför drar en elbil ofta mindre el i staden än på motorvägen, tvärtom mot en bil med bensin. En takbox på taket gör också att luften tar emot mer, och räckvidden kan bli kortare.',
 'Kylan är elbilens största fiende. Ett kallt batteri ger mindre energi, och värmen i bilen tar också el. Ett bra råd är att förvärma bilen medan den fortfarande laddar. Då kommer värmen från elnätet och inte från batteriet.',
 'Föraren kan själv göra mycket. En lugn och jämn körstil sparar energi, eftersom man inte behöver bromsa och öka farten hela tiden. Många bilar har också ett sparsamt körläge, där bilen ökar farten långsammare och värmen är lite lägre.',
 'Många som funderar på att köpa elbil har räckviddsångest. De är oroliga för att batteriet ska ta slut långt från närmaste laddare. Här hjälper en ruttplanerare. Den räknar med väder, hastighet och laddnivå och föreslår var man ska göra sina laddstopp. Ofta blir de ungefär lika långa som en vanlig paus för mat och kaffe.',
 'För den som reser långt ensam är tåget ändå ofta det mest sparsamma valet. Ett tåg kan ta hundratals människor och har mycket låg energiförbrukning per person.'],
 [ch('q1', 'detail', 'Var drar en elbil ofta mest el?', ['På motorvägen', 'I stadstrafik', 'I ett laddstopp', 'I garaget'],
     'Därför drar en elbil ofta mindre el i staden än på motorvägen, tvärtom mot en bil med bensin.', 'そのため、{電気自動車|でんきじどうしゃ}は{高速道路|こうそくどうろ}より{町|まち}の{中|なか}のほうが{電気|でんき}を{使|つか}わないことが{多|おお}く、ガソリン{車|しゃ}とは{逆|ぎゃく}です。'),
  tf('q2', 'detail', 'En takbox kan göra räckvidden kortare.', True,
     'En takbox på taket gör också att luften tar emot mer, och räckvidden kan bli kortare.', '{屋根|やね}にルーフボックスを{付|つ}けると、{空気|くうき}の{抵抗|ていこう}が{大|おお}きくなり、{航続距離|こうぞくきょり}が{短|みじか}くなることがあります。'),
  ch('q3', 'usage', 'När är det bäst att förvärma bilen?', ['Medan den fortfarande laddar', 'När batteriet är nästan tomt', 'Efter ett långt laddstopp', 'När man kör på motorvägen'],
     'Ett bra råd är att förvärma bilen medan den fortfarande laddar.', 'まだ{充電|じゅうでん}している{間|あいだ}に{車|くるま}を{温|あたた}めておくのがよい{方法|ほうほう}です。'),
  ch('q4', 'inference', 'Vad kan minska räckviddsångesten?', ['En ruttplanerare som visar var man ska ladda', 'En takbox på taket', 'Att köra fortare på motorvägen', 'Att stänga av körläget'],
     'Den räknar med väder, hastighet och laddnivå och föreslår var man ska göra sina laddstopp.', 'ルートプランナーは{天気|てんき}や{速度|そくど}、{電池残量|でんちざんりょう}をもとに{計算|けいさん}し、どこで{充電|じゅうでん}のために{止|と}まればよいかを{提案|ていあん}します。'),
  tf('q5', 'inference', 'Laddstoppen på en lång resa brukar ta flera timmar.', False,
     'Ofta blir de ungefär lika långa som en vanlig paus för mat och kaffe.', 'たいていは、{食事|しょくじ}やコーヒーのための{普通|ふつう}の{休憩|きゅうけい}と{同|おな}じくらいの{長|なが}さです。')])
conv = ('Ni pratar om hur man reser långt med elbil, bil eller tåg.',
 ['Har du kört eller åkt elbil på vintern? Hur gick det?', 'Vad gör du för att spara energi när du reser?',
  'Skulle du känna räckviddsångest på en lång resa? Varför?', 'När väljer du tåget i stället för bilen?'])
fd(182, 'rackvidd-och-energiforbrukning', 'Räckvidd och energiförbrukning', '{航続距離|こうぞくきょり}とエネルギー{消費|しょうひ}',
   'Lär dig förklara vad som påverkar hur långt en elbil kan köra och hur man planerar en lång resa med laddstopp.',
   '{電気自動車|でんきじどうしゃ}が{走|はし}れる{距離|きょり}に{何|なに}が{影響|えいきょう}するか、そして{充電|じゅうでん}を{入|い}れた{長|なが}い{旅|たび}をどう{計画|けいかく}するかを{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['teknik', 'elbil'])
