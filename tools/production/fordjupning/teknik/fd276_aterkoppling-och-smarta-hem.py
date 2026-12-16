import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
reading = ('System som rättar sig själva', [
 'Ett viktigt begrepp i tekniken är återkoppling. Det betyder att resultatet av en förändring påverkar förändringen igen. Återkopplingen kan göra förändringen mindre eller större.',
 'Om återkopplingen gör förändringen mindre blir systemet stabilt. En termostat är ett bra exempel. När rummet blir för varmt minskar värmen, och när det blir för kallt ökar den. Temperaturen håller sig nästan likadan hela tiden. Även kroppen är självreglerande: den svettas när den blir varm och darrar när den blir kall, och på så sätt håller den runt 37 grader.',
 'Ett system kan också reagera för hårt. Den som har duschat i ett gammalt badrum vet hur det kan bli: man vrider på det varma vattnet, det blir för varmt, man vrider tillbaka, och det blir för kallt. Temperaturen pendlar fram och tillbaka. Samma sak kan hända i en dålig reglerkrets.',
 'Om återkopplingen i stället gör förändringen större uppstår en snöbollseffekt. Ett exempel finns i klimatet. När det blir varmare smälter isen i Arktis. Då blir det mindre vit yta som kastar tillbaka solljuset, och jorden blir ännu varmare.',
 'Även i det smarta hemmet finns återkoppling. En robotgräsklippare känner när den kör mot något och svänger. Ett hemlarm märker om en dörr öppnas och kan skicka ett meddelande till mobilen. Ytterdörren kan ha ett kodlås, och med röststyrning kan man tända lampor utan att resa sig. Allt detta ger mer bekvämlighet, men det kräver också att man tänker på säkerheten, eftersom apparaterna är kopplade till internet.'],
 [ch('q1', 'detail', 'Hur håller kroppen sin temperatur?', ['Den svettas när den blir varm och darrar när den blir kall', 'Den pendlar mellan för varmt och för kallt', 'Den använder röststyrning', 'Den får en snöbollseffekt'],
     'Även kroppen är självreglerande: den svettas när den blir varm och darrar när den blir kall, och på så sätt håller den runt 37 grader.', '{人間|にんげん}の{体|からだ}も{自分|じぶん}で{調節|ちょうせつ}しています。{暑|あつ}くなると{汗|あせ}をかき、{寒|さむ}くなると{震|ふる}えて、37{度|ど}くらいを{保|たも}ちます。'),
  tf('q2', 'detail', 'När isen i Arktis smälter blir jorden ännu varmare.', True,
     'Då blir det mindre vit yta som kastar tillbaka solljuset, och jorden blir ännu varmare.', 'そうなると、{太陽|たいよう}の{光|ひかり}をはね{返|かえ}す{白|しろ}い{面|めん}が{減|へ}り、{地球|ちきゅう}はさらに{暖|あたた}かくなります。'),
  ch('q3', 'usage', 'Vad gör temperaturen i en gammal dusch när man vrider för mycket fram och tillbaka?', ['Den pendlar', 'Den blir stabil', 'Den blir självreglerande', 'Den ger bekvämlighet'],
     'Temperaturen pendlar fram och tillbaka.', '{温度|おんど}が{行|い}ったり{来|き}たりします。'),
  ch('q4', 'inference', 'Vilken sorts återkoppling gör ett system stabilt?', ['En som gör förändringen mindre', 'En som gör förändringen större', 'En snöbollseffekt', 'Ingen återkoppling alls'],
     'Om återkopplingen gör förändringen mindre blir systemet stabilt.', 'フィードバックが{変化|へんか}を{小|ちい}さくするなら、システムは{安定|あんてい}します。'),
  tf('q5', 'inference', 'Smarta apparater i hemmet har bara fördelar.', False,
     'Allt detta ger mer bekvämlighet, men det kräver också att man tänker på säkerheten, eftersom apparaterna är kopplade till internet.', 'これらはどれも{便利|べんり}ですが、{機器|きき}がインターネットにつながっているので、{安全|あんぜん}についても{考|かんが}える{必要|ひつよう}があります。')])
conv = ('Ni pratar om system som styr sig själva och om smarta saker i hemmet.',
 ['Vilka smarta saker har du hemma, eller skulle vilja ha?', 'Har du varit med om en snöbollseffekt i livet eller på jobbet?',
  'Är det viktigare med bekvämlighet eller säkerhet för dig?', 'Kan du komma på ett annat exempel på återkoppling i naturen?'])
fd(276, 'aterkoppling-och-smarta-hem', 'Återkoppling och smarta hem', 'フィードバックとスマートホーム',
   'Lär dig förklara hur återkoppling kan göra ett system stabilt eller få en förändring att växa, med exempel från kroppen, klimatet och hemmet.',
   'フィードバックがシステムを{安定|あんてい}させたり、{変化|へんか}を{大|おお}きくしたりするしくみを、{体|からだ}や{気候|きこう}、{家|いえ}の{例|れい}を{使|つか}って{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['teknik', 'styrning'])
