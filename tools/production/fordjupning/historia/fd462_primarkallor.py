import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
reading = ('Spår och berättelser från det förflutna', [
 'Den som forskar i historia kan inte resa tillbaka i tiden. Hon måste i stället bygga sin bild av det förflutna på källor, alltså allt som har kommit till oss från den tid hon undersöker. Källor från själva tiden kallas primärkällor.',
 'Man brukar dela in källorna i två grupper. En kvarleva är något som finns kvar från en äldre tid, till exempel ett verktyg, en byggnad eller ett kvitto. Den berättar inte om något, men den visar hur något var. En berättande källa är i stället en text där någon berättar om något som har hänt, till exempel en krönika eller ett brev. Samma sak kan vara båda: ett brev är en kvarleva av ett samtal, men det berättar också om händelser.',
 'Vid en berättande källa frågar man först vem upphovsmannen är, alltså den som skrev den. Var hon själv med, eller hade hon bara hört andra tala om det? Man kan ofta lita mer på en förstahandsuppgift än på det som har gått genom många led. En brevväxling mellan två personer kan visa hur de tänkte just då, utan att de visste hur det skulle gå.',
 'Från 1800-talet finns också fotografier. Men även en bild kan vara ordnad: fotografen bestämde vad som skulle vara med. Många gamla tidningar och kyrkböcker kan man i dag läsa på mikrofilm, små bilder av sidorna som man förstorar i en särskild apparat, eller som skannade bilder på en dator.',
 'Vanliga människor skrev sällan om sina liv. Därför arbetar forskare också med muntlig historia. De intervjuar äldre personer och låter dem berätta sin livsberättelse. Berättaren minns kanske inte alla år rätt, men hon kan berätta hur det kändes att leva då, något som inga papper visar.'],
 [ch('q1', 'usage', 'Vad är en kvarleva, enligt texten?', ['Något som finns kvar från en äldre tid', 'En text som berättar om en händelse', 'En intervju med en äldre person', 'En bild på mikrofilm'],
     'En kvarleva är något som finns kvar från en äldre tid, till exempel ett verktyg, en byggnad eller ett kvitto.', '「kvarleva」とは、{道具|どうぐ}や{建物|たてもの}、{領収書|りょうしゅうしょ}など、{昔|むかし}から{残|のこ}っているもののことです。'),
  tf('q2', 'inference', 'Ett brev kan vara både en kvarleva och en berättande källa.', True,
     'Samma sak kan vara båda: ett brev är en kvarleva av ett samtal, men det berättar också om händelser.', '{同|おな}じものが{両方|りょうほう}になることがあります。{手紙|てがみ}はやり{取|と}りの{遺物|いぶつ}ですが、{出来事|できごと}についても{語|かた}っています。'),
  ch('q3', 'detail', 'Vad frågar man först vid en berättande källa?', ['Vem upphovsmannen är', 'Hur gammal källan är', 'Var källan ligger i dag', 'Hur lång texten är'],
     'Vid en berättande källa frågar man först vem upphovsmannen är, alltså den som skrev den.', '{叙述史料|じょじゅつしりょう}では、まず{作成者|さくせいしゃ}、つまりそれを{書|か}いた{人|ひと}が{誰|だれ}かを{問|と}います。'),
  tf('q4', 'detail', 'Ett fotografi visar alltid allt precis som det var.', False,
     'Men även en bild kan vara ordnad: fotografen bestämde vad som skulle vara med.', '{写真|しゃしん}も{作|つく}られたものであることがあります。{何|なに}を{写|うつ}すかは{写真家|しゃしんか}が{決|き}めたからです。'),
  ch('q5', 'inference', 'Vad kan muntlig historia ge som inga papper visar?', ['Hur det kändes att leva då', 'Exakta årtal', 'Namnen på alla kungar', 'Bilder av gamla tidningar'],
     'Berättaren minns kanske inte alla år rätt, men hon kan berätta hur det kändes att leva då, något som inga papper visar.', '{語|かた}り{手|て}は{年|とし}を{正確|せいかく}に{覚|おぼ}えていないかもしれませんが、{当時|とうじ}の{暮|く}らしがどんな{気持|きも}ちだったかを{話|はな}せます。それはどんな{書類|しょるい}にも{表|あらわ}れないことです。')])
conv = ('Ni pratar om källor till historien och om era egna familjers berättelser.',
 ['Vilken sorts källa tycker du är mest intressant att läsa? Varför?', 'Har du sparat brev eller fotografier från din familj?',
  'Vad skulle du vilja fråga en äldre person om hennes eller hans liv?', 'Varför kan det vara svårt att lita på en enda källa?'])
fd(462, 'primarkallor', 'Primärkällor', '{一次史料|いちじしりょう}',
   'Lär dig förklara vilka sorters källor historiker använder och hur man prövar om en källa är att lita på. Du kan också beskriva vad muntlig historia kan berätta som skrivna källor inte gör.',
   '{歴史家|れきしか}がどんな{種類|しゅるい}の{史料|しりょう}を{使|つか}い、{史料|しりょう}が{信頼|しんらい}できるかをどう{確|たし}かめるかを{説明|せつめい}できるようになります。また、オーラルヒストリーが{書|か}かれた{史料|しりょう}にはないことを{伝|つた}えられる{点|てん}も{説明|せつめい}できます。',
   'C1', reading, conv, tags=['historia', 'källor', 'metod'])
