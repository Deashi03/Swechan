import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
reading = ('Värme, temperatur och el i hemmet', [
 'I vardagen säger vi att något har mycket värme när det är varmt. I fysiken betyder ordet något mer exakt. Värme är den energi som går från något varmt till något kallare. När du håller en kopp te går värmen från koppen till dina händer. Temperaturen säger däremot hur varmt något är.',
 'I Sverige mäter vi temperatur med celsiusskalan. Där fryser vatten vid 0 grader och kokar vid 100 grader. Inom naturvetenskap använder man ofta kelvin i stället. Ett steg på en kelvin är lika stort som en grad Celsius, men skalan börjar vid absoluta nollpunkten, ungefär minus 273 grader Celsius. Kallare än så kan det inte bli, eftersom partiklarna då nästan inte rör sig alls.',
 'Även kroppen har en temperatur. Normal kroppstemperatur är ungefär 37 grader. Om man känner sig sjuk kan man mäta den med en febertermometer. Termometern behöver ligga en stund, så att den får samma temperatur som kroppen. Visar den över 38 grader har man feber.',
 'El kan också ge värme, och ibland är det ett problem. En strömkrets är en stängd väg där strömmen går runt, till exempel från ett vägguttag genom en lampa och tillbaka. Ju mer ström som går genom en sladd, desto varmare blir den.',
 'Många har ett grenuttag bakom datorn, med skärm, lampa och laddare i samma sladd. Det går bra med apparater som drar lite ström. Men om man kopplar in en vattenkokare, en brödrost och ett element samtidigt kan det bli överbelastning. Sladden blir varm, och då ökar brandrisken. Därför ska man inte heller koppla ihop flera grenuttag med varandra.'],
 [ch('q1', 'detail', 'Vad är värme i fysiken, enligt texten?', ['Energi som går från något varmt till något kallare', 'Hur varmt något är', 'En skala för temperatur', 'Ström som går genom en sladd'],
     'Värme är den energi som går från något varmt till något kallare.', '{熱|ねつ}とは、{温|あたた}かいものから{冷|つめ}たいものへ{移|うつ}るエネルギーです。'),
  tf('q2', 'detail', 'Ett steg på en kelvin är större än en grad Celsius.', False,
     'Ett steg på en kelvin är lika stort som en grad Celsius, men skalan börjar vid absoluta nollpunkten, ungefär minus 273 grader Celsius.', '1ケルビンの{大|おお}きさは{摂氏|せっし}1{度|ど}と{同|おな}じです。{違|ちが}うのは{目盛|めも}りの{始|はじ}まる{場所|ばしょ}だけです。'),
  ch('q3', 'usage', 'Vilket ord passar? ”Jag tror att jag har feber. Var är …?”', ['febertermometern', 'grenuttaget', 'strömkretsen', 'celsiusskalan'],
     'Om man känner sig sjuk kan man mäta den med en febertermometer.', '{熱|ねつ}があるかどうかは{体温計|たいおんけい}で{測|はか}ります。'),
  tf('q4', 'inference', 'I ett grenuttag med många apparater är en lampa mindre farlig än en vattenkokare.', True,
     'Det går bra med apparater som drar lite ström.', '{電気|でんき}をあまり{使|つか}わない{機器|きき}なら{問題|もんだい}ありませんが、ケトルのような{機器|きき}は{過負荷|かふか}の{原因|げんいん}になります。'),
  ch('q5', 'inference', 'Varför ökar brandrisken vid överbelastning?', ['Sladden blir varm', 'Strömkretsen bryts', 'Temperaturen i rummet sjunker', 'Lampan slocknar'],
     'Sladden blir varm, och då ökar brandrisken.', 'コードが{熱|あつ}くなるので、{火災|かさい}の{危険|きけん}が{高|たか}まります。')])
conv = ('Ni pratar om temperatur, feber och el i hemmet.',
 ['Vilken temperatur tycker du är bäst inomhus på vintern?', 'Hur mäter man feber i Japan, och hur gör man i Sverige?',
  'Hur många apparater har du i grenuttaget vid din dator?', 'Vad gör du för att minska brandrisken hemma?'])
fd(157, 'temperatur-och-varme', 'Temperatur och värme', '{温度|おんど}と{熱|ねつ}',
   'Lär dig förklara skillnaden mellan värme och temperatur, jämföra två temperaturskalor, tala om feber och förstå varför för mycket el i samma sladd är farligt.',
   '{熱|ねつ}と{温度|おんど}の{違|ちが}いを{説明|せつめい}し、{二|ふた}つの{温度|おんど}の{目盛|めも}りを{比|くら}べ、{熱|ねつ}について{話|はな}し、{一|ひと}つのコードに{電気|でんき}を{流|なが}しすぎると{危|あぶ}ない{理由|りゆう}を{理解|りかい}できるようになります。',
   'B2', reading, conv, tags=['fysik', 'värme'])
