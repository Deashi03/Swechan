import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v4 import *
fix('s.radavstånd.1', explanation={'sv': 'Radavståndet är den vita ytan mellan två rader. Om raderna står för tätt hoppar ögat lätt till fel rad; om det är för mycket luft mellan dem hänger texten inte ihop. I ett ordbehandlingsprogram väljer man ofta radavstånd 1,0, 1,15 eller 1,5. Radavstånd gäller bara avståndet mellan raderna – den tomma ytan runt hela texten på sidan kallas marginal.',
  'ja': '「radavstånd」は、{行|ぎょう}と{行|ぎょう}の{間|あいだ}の{白|しろ}い{部分|ぶぶん}です。{行|ぎょう}がつまりすぎていると{目|め}が{違|ちが}う{行|ぎょう}に{移|うつ}りやすく、{間|あいだ}が{空|あ}きすぎていると{文章|ぶんしょう}のまとまりがなくなります。ワープロソフトでは、よく1.0、1.15、1.5などの{行間|ぎょうかん}を{選|えら}びます。「radavstånd」は{行|ぎょう}の{間|あいだ}だけのことで、ページの{文章|ぶんしょう}のまわりの{空|あ}いた{部分|ぶぶん}は「marginal（{余白|よはく}）」といいます。'})

reading = ('Föreningen får ett nytt utseende', [
 'Kenjis förening, som lagar japansk mat tillsammans i Uppsala, ska byta namn och logga. Styrelsen kallar det en omprofilering. Kenji ska göra den nya affischen, så han går en kurs i typografi på ett studieförbund.',
 'Kursledaren Karin visar två typsnitt. Det ena har seriffer, små streck i ändarna på bokstäverna. – Seriffer är vanliga i böcker, säger hon. På en affisch som man ser på långt håll fungerar ett rakt typsnitt ofta bättre. Kenji sätter namnen på rätterna i kursiv och ökar radavståndet lite, så att texten blir lättare att läsa.',
 'Föreningen säljer matlådor på torget en gång i månaden. Nu får lådorna en ny förpackningsdesign med det nya namnet. Som profilprodukter beställer styrelsen förkläden och tygpåsar med föreningens namn på.',
 'Nästa kurskväll handlar om informationsdesign. – Det betyder att man ordnar information så att människor snabbt förstår den, säger Karin. Kenji tänker på lokalen där föreningen lagar mat. Den ligger i en stor källare, och nya medlemmar går ofta vilse. Han gör bättre vägvisning med pilar och enkla bilder.',
 'Karin visar också en utrymningsplan. – Här är det extra viktigt att allt är tydligt. Man ska se var man är och var närmaste utgång finns på några sekunder. Kenji kontrollerar att det sitter en sådan karta vid köket i källaren, och det gör det.',
 ],
 [
  ch('q1', 'usage', 'Vad betyder det att föreningen gör en omprofilering?', ['Den får ett nytt namn och en ny logga', 'Den flyttar till en ny lokal', 'Den får många nya medlemmar', 'Den börjar laga annan mat'],
     'Kenjis förening, som lagar japansk mat tillsammans i Uppsala, ska byta namn och logga.', '{会|かい}の{名前|なまえ}とロゴを{変|か}えるので、イメージの{刷新|さっしん}（リブランディング）です。'),
  ch('q2', 'detail', 'Vad är seriffer?', ['Små streck i ändarna på bokstäverna', 'Stora bokstäver i en rubrik', 'Bokstäver som lutar', 'Mycket luft mellan raderna'],
     'Det ena har seriffer, små streck i ändarna på bokstäverna.', 'セリフとは、{文字|もじ}の{端|はし}にある{小|ちい}さな{線|せん}のことです。'),
  tf('q3', 'detail', 'Föreningen beställer förkläden med sitt namn på.', True,
     'Som profilprodukter beställer styrelsen förkläden och tygpåsar med föreningens namn på.', '{会|かい}の{名前|なまえ}{入|い}りのエプロンとエコバッグをノベルティとして{注文|ちゅうもん}します。'),
  ch('q4', 'inference', 'Varför gör Kenji bättre vägvisning i källaren?', ['Nya medlemmar hittar inte rätt', 'Det är för mörkt där', 'Karin har bett honom om det', 'Köket ska flytta'],
     'Den ligger i en stor källare, och nya medlemmar går ofta vilse.', '{新|あたら}しい{会員|かいいん}がよく{道|みち}に{迷|まよ}うので、{案内表示|あんないひょうじ}をわかりやすくしています。'),
  tf('q5', 'inference', 'Karin tycker att en utrymningsplan ska gå snabbt att förstå.', True,
     'Man ska se var man är och var närmaste utgång finns på några sekunder.', '{数秒|すうびょう}で{自分|じぶん}の{場所|ばしょ}といちばん{近|ちか}い{出口|でぐち}がわかるべきだと{言|い}っています。'),
 ])
conv = ('Ni pratar om hur text och skyltar ser ut i vardagen.',
 ['Vilket typsnitt tycker du om, och varför?', 'Vilken förpackning i affären tycker du är snyggast?', 'Har du någon gång gått vilse för att skyltarna var dåliga?', 'Vet du var utrymningsplanen sitter där du bor eller arbetar?'])
fs = [{'text': 'Typsnitt med seriffer är vanliga i tryckta böcker, typsnitt utan seriffer på skärmar och skyltar.', 'source': 'Nationalencyklopedin, uppslagsordet typografi', 'checked': '2026-11-27', 'recheck': 'aldrig'}]
v4(210, 'typografi', 'Typografi och informationsdesign', 'タイポグラフィと{情報|じょうほう}デザイン',
   'Lär dig tala om hur text, förpackningar och skyltar ser ut och varför det är viktigt att information är lätt att förstå.',
   '{文字|もじ}やパッケージ、{案内表示|あんないひょうじ}の{見|み}た{目|め}について{話|はな}し、{情報|じょうほう}がわかりやすいことがなぜ{大切|たいせつ}かを{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['design', 'konst', 'kultur'], factSources=fs)
