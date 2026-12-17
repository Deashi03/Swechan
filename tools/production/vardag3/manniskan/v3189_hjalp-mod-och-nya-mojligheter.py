import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v3 import *
fix('s.civilkurage.1', explanation={
    'sv': 'Civilkurage är det mod som en vanlig människa visar när hon säger nej till något fel eller hjälper någon, fast det känns jobbigt eller hon är rädd. Det kan vara att säga något när någon blir illa behandlad, eller att ringa polisen när man ser någon slå en annan människa. Ordet är vanligt i Sverige, och man pratar ofta om hur man kan lära barn att visa civilkurage.',
    'ja': '「civilkurage」は、{気|き}まずかったり{怖|こわ}かったりしても、ふつうの{人|ひと}が{間違|まちが}ったことに「いいえ」と{言|い}ったり、{誰|だれ}かを{助|たす}けたりするときに{見|み}せる{勇気|ゆうき}です。{誰|だれ}かがひどい{扱|あつか}いを{受|う}けているときに{声|こえ}を{上|あ}げたり、{人|ひと}が{人|ひと}を{殴|なぐ}っているのを{見|み}て{警察|けいさつ}に{電話|でんわ}したりすることです。スウェーデンではよく{使|つか}われる{言葉|ことば}で、{子|こ}どもにこの{勇気|ゆうき}をどう{教|おし}えるかがよく{話題|わだい}になります。'})
reading = ('Ett svårt år för Lena', [
 'Förra året förlorade Lena sitt jobb. Hon hade jobbat på samma företag i tolv år. Först trodde hon att hon skulle klara det själv, men hon sov dåligt och ville inte träffa någon.',
 'Till slut sökte hon professionell hjälp. Hon fick träffa en psykolog en gång i veckan. – Det var det bästa jag gjorde, säger hon. Hon läste också en självhjälpsbok om stress, och hon gick en kurs i personlig utveckling.',
 'Lena tröstade sig med att hon hade en bra familj och goda vänner. När hon behövde flytta till en mindre lägenhet gav grannarna henne en handräckning med möblerna. Hennes mamma sa: – När en dörr stängs öppnas en annan.',
 'I våras fick Lena ett nytt jobb på en skola. Skolan arbetar normkritiskt, och lärarna pratar mycket om att alla barn ska kunna vara sig själva. Lena tycker om det.',
 'En dag på bussen såg hon några unga som skrattade åt en äldre man. Ingen sa något. Lena sa ifrån. – Det var civilkurage, sa en kvinna efteråt. Lena log. Hon har fått tillbaka sin framtidstro.',
 ], [
  ch('q1', 'detail', 'Vem träffade Lena en gång i veckan?', ['En psykolog', 'En läkare', 'Sin chef', 'En lärare'],
     'Hon fick träffa en psykolog en gång i veckan.', '{週|しゅう}に1{回|かい}、{心理士|しんりし}と{会|あ}いました。'),
  tf('q2', 'detail', 'Lena flyttade till en större lägenhet.', False,
     'När hon behövde flytta till en mindre lägenhet gav grannarna henne en handräckning med möblerna.', 'もっと{小|ちい}さいアパートに{引|ひ}っ{越|こ}しました。'),
  ch('q3', 'usage', 'Vad betyder mammans ord ”När en dörr stängs öppnas en annan”?', ['Efter något som tar slut kommer ofta en ny möjlighet.', 'Man ska alltid stänga dörren.', 'Det är farligt att byta jobb.', 'Man ska flytta när man förlorar jobbet.'],
     'Hennes mamma sa: – När en dörr stängs öppnas en annan.', '{何|なに}かが{終|お}わると、{新|あたら}しいチャンスがやってくる、という{意味|いみ}のことわざです。'),
  tf('q4', 'inference', 'Lena tycker om hur den nya skolan arbetar.', True,
     'Lena tycker om det.', '{新|あたら}しい{学校|がっこう}のやり{方|かた}が{気|き}に{入|い}っています。'),
  ch('q5', 'inference', 'Varför visade Lena civilkurage på bussen?', ['Hon sa ifrån när ingen annan gjorde det.', 'Hon gav sin plats till en äldre man.', 'Hon ringde till polisen.', 'Hon skrattade med de unga.'],
     'Ingen sa något.', 'ほかの{誰|だれ}も{何|なに}も{言|い}わなかったときに、レーナははっきり「やめて」と{言|い}いました。'),
 ])
conv = ('Ni pratar om att få hjälp och hitta nya vägar efter en svår tid.',
 ['När har du fått en handräckning av någon?', 'Vad tycker du om självhjälpsböcker?', 'Är det lätt eller svårt att söka professionell hjälp? Varför?', 'Finns det ett japanskt ordspråk som liknar ”när en dörr stängs öppnas en annan”?'])
v3(189, 'hjalp-mod-och-nya-mojligheter', 'Hjälp, mod och nya möjligheter', '{助|たす}け、{勇気|ゆうき}、{新|あたら}しいチャンス',
   'Lär dig prata om att söka och ge hjälp under en svår tid, om att visa mod när något är fel och om att tro på framtiden igen.',
   'つらい{時期|じき}に{助|たす}けを{求|もと}めたり{与|あた}えたりすること、{間違|まちが}ったことに{勇気|ゆうき}を{出|だ}すこと、また{将来|しょうらい}に{希望|きぼう}を{持|も}つことについて{話|はな}せるようになります。',
   'B2', reading, conv, tags=['kris', 'hjälp', 'människan'])
