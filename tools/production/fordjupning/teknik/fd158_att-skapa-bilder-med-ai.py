import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
fix('s.fotorealistisk.1', defSv='Som ser ut som ett riktigt foto, fast den är ritad, målad eller gjord av en dator.')
reading = ('Bilder från en text', [
 'En bildgenerator är ett program med AI som skapar bilder utifrån en text. Man skriver en prompt, till exempel ”en röd stuga vid en sjö på vintern”, och efter några sekunder får man en bild som inte fanns förut. Många tjänster har en gratisversion, men där får man ofta bara göra några bilder om dagen.',
 'Hur bra bilden blir beror mycket på prompten. En kort prompt ger ofta en bild som är okej men inte riktigt rätt. Därför lönar det sig att ge bakgrundsinformation, till exempel vad bilden ska användas till och vem som ska titta på den. Man kan också beskriva vilken stil man vill ha.',
 'En bild kan vara tecknad, som i en serie eller en barnbok, eller fotorealistisk, så att den ser ut som ett riktigt foto. Om man vill ha en enkel bild till en affisch passar ofta en tecknad stil bäst. En fotorealistisk bild kan däremot vara svår att skilja från ett riktigt foto, och därför bör man skriva att den är gjord med AI.',
 'Den första bilden blir sällan perfekt. Om den är helt fel kan man omformulera prompten och försöka igen med andra ord. Om den nästan är bra kan man i stället finjustera den, till exempel genom att ändra en färg eller be om mer ljus.',
 'Bildgeneratorerna har lärt sig av miljontals bilder som människor har gjort. Många konstnärer är oroliga för att AI kopierar deras stil utan att de får betalt. Därför diskuteras det nu vem som äger en bild som är gjord med AI, och vilka bilder företagen får använda för att träna sina program.'],
 [ch('q1', 'detail', 'Vad är ofta en begränsning i en gratisversion?', ['Man får bara göra några bilder om dagen', 'Man får bara göra tecknade bilder', 'Man måste skriva prompten på engelska', 'Man får inte ändra prompten'],
     'Många tjänster har en gratisversion, men där får man ofta bara göra några bilder om dagen.', '{無料版|むりょうばん}では、{一日|いちにち}に{数枚|すうまい}しか{画像|がぞう}を{作|つく}れないことがよくあります。'),
  tf('q2', 'detail', 'En bildgenerator letar upp en färdig bild på nätet.', False,
     'Man skriver en prompt, till exempel ”en röd stuga vid en sjö på vintern”, och efter några sekunder får man en bild som inte fanns förut.', '{画像生成|がぞうせいせい}AIは、それまでになかった{新|あたら}しい{画像|がぞう}を{作|つく}ります。'),
  ch('q3', 'usage', 'Bilden är nästan bra, men färgen är lite fel. Vad gör man?', ['Finjusterar prompten', 'Köper en gratisversion', 'Ber en konstnär om hjälp', 'Slutar använda AI'],
     'Om den nästan är bra kan man i stället finjustera den, till exempel genom att ändra en färg eller be om mer ljus.', 'ほとんどよい{場合|ばあい}は、{色|いろ}を{変|か}えるなどして{微調整|びちょうせい}します。'),
  ch('q4', 'inference', 'Varför bör man skriva att en fotorealistisk bild är gjord med AI?', ['För att den kan vara svår att skilja från ett riktigt foto', 'För att den alltid är tecknad', 'För att gratisversionen kräver det', 'För att den är mycket dyr'],
     'En fotorealistisk bild kan däremot vara svår att skilja från ett riktigt foto, och därför bör man skriva att den är gjord med AI.', '{写真|しゃしん}のようにリアルな{画像|がぞう}は{本物|ほんもの}の{写真|しゃしん}と{区別|くべつ}しにくいので、AIで{作|つく}ったと{書|か}くべきです。'),
  tf('q5', 'inference', 'Alla är överens om vem som äger en bild som är gjord med AI.', False,
     'Därför diskuteras det nu vem som äger en bild som är gjord med AI, och vilka bilder företagen får använda för att träna sina program.', 'AIで{作|つく}った{画像|がぞう}が{誰|だれ}のものかは、いま{議論|ぎろん}されています。')])
conv = ('Ni pratar om att skapa bilder med AI.',
 ['Har du provat en bildgenerator? Vad bad du om?', 'Tycker du att bilder gjorda med AI ska märkas? Varför?',
  'Vad tycker du om att AI lär sig av bilder som konstnärer har gjort?', 'Vilken stil på bilder tycker du bäst om?'])
fd(158, 'att-skapa-bilder-med-ai', 'Att skapa bilder med AI', 'AIで{画像|がぞう}を{作|つく}る',
   'Lär dig förklara hur man gör bilder med en bildgenerator, hur man förbättrar en prompt och vilka frågor bilder gjorda med AI väcker.',
   '{画像生成|がぞうせいせい}AIでの{画像|がぞう}の{作|つく}り{方|かた}、プロンプトのよくし{方|かた}、AIで{作|つく}った{画像|がぞう}をめぐる{問題|もんだい}を{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['digitalt'])
