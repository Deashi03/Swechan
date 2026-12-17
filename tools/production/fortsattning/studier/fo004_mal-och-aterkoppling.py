import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fo import *
reading = ('Mål och återkoppling', [
 'I skolan och på universitetet har varje kurs ett mål. Målet säger vad studenterna ska kunna när kursen är slut, till exempel att skriva en egen rapport. Ett stort mål kan kännas svårt att uppnå. Därför delar många lärare upp det i flera delmål. Ett delmål kan vara att först skriva en bra början och sedan en kort del om hur man har arbetat.',
 'Varje delmål tränar en färdighet. En färdighet är något som man blir bättre på genom att öva, som att läsa snabbt eller att ställa bra frågor. Det man vet är alltså inte samma sak som det man kan göra.',
 'För att lära sig behöver eleverna återkoppling. Bra återkoppling börjar ofta med elevens styrkor, alltså det som eleven redan gör bra. Sedan nämner läraren ett eller två förbättringsområden. Om läraren bara ger beröm, vet eleven inte vad nästa steg är. Ett kort ”Bra jobbat!” gör en glad, men det säger inte så mycket om hur man kan bli bättre.',
 'Ibland förstår en elev inte uppgiften alls. Då kan läraren förenkla den, till exempel med enklare ord eller ett tydligt exempel. Läraren kan också ge en ledtråd i stället för hela svaret. På så sätt får eleven själv tänka och hitta lösningen.',
 'Många forskare menar att återkoppling hjälper mest när den visar vägen framåt. Den som vet både vart den ska och vad den behöver träna på har lättare att nå sina mål.'],
 [ch('q1', 'detail', 'Varför delar många lärare upp ett stort mål i delmål?', ['Eftersom ett stort mål kan kännas svårt att uppnå', 'Eftersom kursen ska bli längre', 'Eftersom eleverna ska få högre betyg', 'Eftersom läraren inte vill ge återkoppling'],
     'Ett stort mål kan kännas svårt att uppnå.', '{大|おお}きな{目標|もくひょう}は{達成|たっせい}するのが{難|むずか}しく{感|かん}じられることがあるので、{中間目標|ちゅうかんもくひょう}に{分|わ}けます。'),
  tf('q2', 'detail', 'Bra återkoppling börjar ofta med elevens förbättringsområden.', False,
     'Bra återkoppling börjar ofta med elevens styrkor, alltså det som eleven redan gör bra.', 'よいフィードバックは、{改善点|かいぜんてん}ではなく、{生徒|せいと}の{強|つよ}み、つまりすでにうまくできていることから{始|はじ}まることが{多|おお}いです。'),
  ch('q3', 'usage', 'Vilket ord passar? Att läsa snabbt är en … som man får genom att öva.', ['färdighet', 'ledtråd', 'beröm', 'mål'],
     'En färdighet är något som man blir bättre på genom att öva, som att läsa snabbt eller att ställa bra frågor.', '{速|はや}く{読|よ}むことは、{練習|れんしゅう}して{身|み}につける{技能|ぎのう}（färdighet）です。'),
  tf('q4', 'inference', 'Ett kort ”Bra jobbat!” räcker för att eleven ska veta hur hon kan bli bättre.', False,
     'Ett kort ”Bra jobbat!” gör en glad, men det säger inte så mycket om hur man kan bli bättre.', '「よくやった！」と{言|い}われるとうれしいですが、どうすればもっとよくなるかはあまりわかりません。'),
  ch('q5', 'inference', 'Varför ger läraren en ledtråd i stället för hela svaret?', ['För att eleven själv ska tänka', 'För att läraren inte vet svaret', 'För att uppgiften ska bli svårare', 'För att lektionen ska gå fortare'],
     'På så sätt får eleven själv tänka och hitta lösningen.', 'ヒントだけを{与|あた}えると、{生徒|せいと}は{自分|じぶん}で{考|かんが}えて{答|こた}えを{見|み}つけることができます。')])
conv = ('Ni pratar om mål och om hur det är att få återkoppling.',
 ['Vilket mål har du med din svenska, och vilka delmål kan du ha på vägen?', 'Vilka är dina styrkor och dina förbättringsområden när du lär dig ett språk?',
  'Hur ger lärare återkoppling i Japan? Är det annorlunda än i Sverige?', 'Tycker du om att få beröm inför andra, eller hellre ensam?'])
fo(4, 'mal-och-aterkoppling', 'Mål och återkoppling', '{目標|もくひょう}とフィードバック',
   'Lär dig förstå hur man delar upp ett mål i steg och hur en lärare ger återkoppling som hjälper dig att bli bättre.',
   '{目標|もくひょう}を{段階|だんかい}に{分|わ}ける{方法|ほうほう}と、{上達|じょうたつ}を{助|たす}ける{先生|せんせい}のフィードバックの{与|あた}え{方|かた}を{理解|りかい}できるようになります。',
   'B2', reading, conv, tags=['studier', 'återkoppling'])
