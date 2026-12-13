import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from vd import *
fix('s.innebandyklubba.1', defSv='En lätt klubba med ett böjt blad av plast längst ner, som man spelar innebandy med.',
    examples=[{'sv': 'Leo fick en ny innebandyklubba när han fyllde år.', 'ja': 'レオは{誕生日|たんじょうび}に{新|あたら}しいフロアボールのスティックをもらいました。'}])
fix('s.sarg.1', examples=[{'sv': 'Bollen slog i sargen och kom tillbaka ut på planen.', 'ja': 'ボールはフェンスに{当|あ}たって、コートに{戻|もど}ってきました。'}])
fix('s.byte.1', defSv='När man går av en buss eller ett tåg och går på ett annat.')
reading = ('En innebandymatch', [
 'Leo är sju år och har börjat spela innebandy i en förening. Varje söndag tränar barnen i en idrottshall. Alla har en innebandyklubba och en matchtröja. Den vita innebandybollen är lätt och har många små hål. Barnen spelar på en liten plan, och ingen räknar resultat.',
 'En lördag går Leo, Aiko och Erik och tittar på föreningens lag för vuxna. Laget spelar på hemmaplan, och läktaren är full. Runt planen står en låg sarg, så bollen kommer tillbaka och spelet kan fortsätta.',
 'Matchen börjar med en tekning på mitten. Domaren lägger bollen på golvet, och en spelare i hemmalaget vinner den. Lagen gör byten hela tiden. Varannan minut springer nya spelare in på planen.',
 'En spelare i det andra laget slår en spelare i hemmalaget på benet med klubban, och domaren ger hemmalaget frislag. Det står 4–4, och det är bara en minut kvar. Det ser ut att sluta oavgjort. Men då skjuter en spelare i hemmalaget ett hårt slagskott, och bollen går in i målet. Hemmalaget vinner med 5–4.',
 'På kvällen tittar Erik på fotboll på tv. Efter första halvlek står det 0–0, och Leo somnar i soffan. Matchen slutar oavgjort, 1–1. – Innebandy är roligare, säger Leo nästa morgon. Där händer det mycket mer.'],
 [ch('q1', 'detail', 'Hur ser en innebandyboll ut?', ['Den är vit och har många små hål', 'Den är tung och svart', 'Den är stor och mjuk', 'Den är gul och har inga hål'],
     'Den vita innebandybollen är lätt och har många små hål.', '{白|しろ}くて{軽|かる}く、{小|ちい}さな{穴|あな}がたくさんあいています。'),
  ch('q2', 'detail', 'Var spelar föreningens lag för vuxna sin match?', ['På hemmaplan', 'I en annan stad', 'Utomhus', 'I skolan'],
     'Laget spelar på hemmaplan, och läktaren är full.', 'ホームで{試合|しあい}をします。'),
  ch('q3', 'usage', 'Hur börjar matchen?', ['Med en tekning på mitten', 'Med ett frislag', 'Med ett byte', 'Med ett slagskott'],
     'Matchen börjar med en tekning på mitten.', 'センターでのフェイスオフで{始|はじ}まります。'),
  tf('q4', 'inference', 'Om hemmalaget inte hade gjort mål i sista minuten, hade matchen kanske slutat oavgjort.', True,
     'Det står 4–4, och det är bara en minut kvar.', '{残|のこ}り1{分|ぷん}で4{対|たい}4だったので、ゴールがなければ{引|ひ}き{分|わ}けになっていたかもしれません。'),
  tf('q5', 'detail', 'Matchen i fotboll på tv slutar med att ett av lagen vinner.', False,
     'Matchen slutar oavgjort, 1–1.', 'サッカーの{試合|しあい}は1{対|たい}1の{引|ひ}き{分|わ}けに{終|お}わります。')])
conv = ('Ni pratar om innebandy, om barnens träning och om att titta på en match.',
 ['Har du sett eller spelat innebandy? Finns det i Japan?', 'Är det bra att man inte räknar resultat i barnens matcher? Varför?',
  'Tycker du att det är tråkigt när en match slutar oavgjort?', 'Spelar ett lag bättre på hemmaplan? Varför tror du att det är så?'])
vd(195, 'innebandy', 'Innebandy', 'フロアボール',
   'Lär dig att prata om innebandy, en mycket vanlig sport i Sverige: vad man spelar med och hur en match börjar, fortsätter och slutar.',
   'スウェーデンでとても{人気|にんき}のあるフロアボールについて、{使|つか}う{道具|どうぐ}や、{試合|しあい}の{始|はじ}まり{方|かた}、{進|すす}み{方|かた}、{終|お}わり{方|かた}を{話|はな}せるようになります。',
   'B1', reading, conv, tags=['sport', 'bollsport', 'innebandy'],
   factSources=[('Spelet börjar och börjar om med tekning, och efter ett fel får det andra laget frislag.', 'Svenska Innebandyförbundet, Spelregler för innebandy (IFF:s regler)', 'årligen')])
