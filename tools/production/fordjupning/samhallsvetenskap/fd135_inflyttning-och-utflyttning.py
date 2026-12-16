import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
reading = ('Tillbaka till byn', [
 'Sara växte upp i en liten by i Norrland. Nästan alla hennes klasskamrater flyttade hemifrån direkt efter gymnasiet. De flesta flyttade söderut, till Stockholm, Göteborg eller Umeå.',
 'Det är ett vanligt mönster. Utflyttningen från landsbygden är stor, och i många kommuner i Norrland långt från kusten pågår en avfolkning. Där är flyttnettot negativt: fler flyttar ut än in.',
 'Storstadsregionerna har i stället en stor inflyttning. Där finns en större arbetsmarknad och fler utbildningar. Inflyttarna kommer både från andra delar av Sverige och från utlandet. Utan invandringen skulle befolkningen i många kommuner minska ännu snabbare. I dag är ungefär var femte person i Sverige utrikes född.',
 'Migration är alltså en stor del av Sveriges historia, både förr och nu. Saras sambo Kenji är själv invandrare. Hans ursprungsland är Japan, men han har bott i Sverige i femton år.',
 'Sara och Kenji bodde i Stockholm i tio år. Sedan fick de barn och längtade efter natur och lugn. De flyttade till hennes hembygd, och Sara blev återflyttare. Kenji arbetar hemifrån, och Sara pendlar två dagar i veckan till staden.',
 'Kommunen vill gärna locka fler att flytta dit. Den försöker göra byn attraktiv med billiga tomter, en bra skola och snabbt internet. – Förut flyttade alla härifrån, säger Sara. Nu kommer allt fler tillbaka.'],
 [ch('q1', 'detail', 'Vart flyttade de flesta av Saras klasskamrater?', ['Till större städer söderut', 'Till ett annat land', 'Till en annan by i Norrland', 'De stannade i byn'],
     'De flesta flyttade söderut, till Stockholm, Göteborg eller Umeå.', '{南|みなみ}の{大|おお}きな{町|まち}へ{引|ひ}っ{越|こ}しました。'),
  ch('q2', 'usage', 'Vad betyder det att flyttnettot är negativt?', ['Fler flyttar ut än in', 'Fler flyttar in än ut', 'Ingen flyttar alls', 'Bara unga flyttar'],
     'Där är flyttnettot negativt: fler flyttar ut än in.', '{転出|てんしゅつ}が{転入|てんにゅう}より{多|おお}いという{意味|いみ}です。'),
  ch('q3', 'inference', 'Vad skulle hända i många kommuner om ingen invandring fanns?', ['Befolkningen skulle minska snabbare', 'Befolkningen skulle öka snabbare', 'Fler skulle flytta till Norrland', 'Ingenting skulle hända'],
     'Utan invandringen skulle befolkningen i många kommuner minska ännu snabbare.', '{移民|いみん}がいなければ、{人口|じんこう}はもっと{速|はや}く{減|へ}るでしょう。'),
  tf('q4', 'detail', 'Kenji kommer ursprungligen från Japan.', True,
     'Hans ursprungsland är Japan, men han har bott i Sverige i femton år.', 'ケンジの{出身国|しゅっしんこく}は{日本|にほん}です。'),
  tf('q5', 'inference', 'Kommunen vill att färre ska flytta till byn.', False,
     'Kommunen vill gärna locka fler att flytta dit.', '{市|し}はもっと{多|おお}くの{人|ひと}に{来|き}てほしいと{思|おも}っています。')])
conv = ('Ni pratar om att flytta mellan stad och landsbygd och mellan länder.',
 ['Har du flyttat hemifrån? Var bodde du då?', 'Skulle du hellre bo i en storstadsregion eller på landsbygden?',
  'Vad kan en kommun göra för att bli attraktiv för inflyttare?', 'Finns det avfolkning i Japan? Var i så fall?'])
fd(135, 'inflyttning-och-utflyttning', 'Inflyttning och utflyttning', '{転入|てんにゅう}と{転出|てんしゅつ}',
   'Här lär du dig att prata om varför människor flyttar, inom ett land och mellan länder: från landsbygd till stad, tillbaka till hembygden eller till ett nytt land, och vad det betyder för små orter och storstäder.',
   '{人|ひと}がなぜ{国内|こくない}や{国|くに}と{国|くに}の{間|あいだ}で{引|ひ}っ{越|こ}すのかについて{話|はな}せるようになります。{田舎|いなか}から{都会|とかい}へ、{故郷|こきょう}へ{戻|もど}る、{新|あたら}しい{国|くに}へ{移|うつ}るなどの{動|うご}きと、それが{小|ちい}さな{町|まち}や{大都市|だいとし}にとって{何|なに}を{意味|いみ}するかを{学|まな}びます。',
   'B2', reading, conv, tags=['samhälle', 'befolkning', 'flytta'],
   factSources=[('Ungefär var femte person i Sverige är född utomlands.', 'SCB, scb.se', 'årligen')])
