import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
reading = ('Ett bygge steg för steg', [
 'Ett stort bygge görs i flera etapper, och varje etapp måste vara klar innan nästa kan börja. Platschefen gör en tidsplan som visar när varje del ska vara färdig. Redan innan byggstarten måste det finnas en arbetsmiljöplan. Den visar vilka risker som finns på bygget och hur man ska arbeta säkert.',
 'Det första som händer på bygget är markarbeten. Man tar bort träd och stenar, gräver för grunden och för rören och lägger grus så att marken blir stabil. Sedan gör man grunden. När den är klar börjar stomresningen: en kran lyfter upp väggar och bjälklag av trä eller betong, och huset växer snabbt på höjden.',
 'Under stomresningen är fallande föremål en stor risk. En skruv eller ett verktyg som faller från en hög våning kan skada någon allvarligt. Därför bär alla hjälm, och ingen får gå under kranen när den lyfter något.',
 'Ett viktigt mål i tidsplanen är tätt hus. Då har huset tak, väggar och fönster, så att regn och snö inte kommer in. När taket är på plats har man ofta en taklagsfest. Det är en gammal svensk tradition där den som har beställt huset bjuder alla som arbetar där på mat.',
 'Efter tätt hus kan arbetet fortsätta inne, även när det är kallt ute. Nu kommer installationerna: el, vatten, avlopp och värme. Sist kommer golv, kakel och färg. Takhöjden i nya lägenheter är ofta ungefär två och en halv meter, men i gamla hus kan den vara mycket högre.'],
 [ch('q1', 'detail', 'Vad måste finnas innan byggstarten?', ['En arbetsmiljöplan', 'En taklagsfest', 'Tätt hus', 'Alla installationer'],
     'Redan innan byggstarten måste det finnas en arbetsmiljöplan.', '{着工|ちゃっこう}の{前|まえ}に、{労働安全衛生計画|ろうどうあんぜんえいせいけいかく}ができていなければなりません。'),
  tf('q2', 'detail', 'Markarbetena kommer efter stomresningen.', False,
     'Det första som händer på bygget är markarbeten.', '{土工事|どこうじ}は{工事|こうじ}でいちばん{最初|さいしょ}に{行|おこな}われます。'),
  ch('q3', 'usage', 'Vad betyder det att man har tätt hus?', ['Huset har tak, väggar och fönster', 'Alla installationer är klara', 'Grunden är gjord', 'Huset har fått golv och kakel'],
     'Då har huset tak, väggar och fönster, så att regn och snö inte kommer in.', '「tätt hus」は、{屋根|やね}と{壁|かべ}と{窓|まど}がついて、{雨|あめ}や{雪|ゆき}が{入|はい}らなくなった{状態|じょうたい}です。'),
  tf('q4', 'inference', 'Elektrikerna gör sitt arbete innan huset har fått tak.', False,
     'Nu kommer installationerna: el, vatten, avlopp och värme.', '{電気|でんき}などの{設備工事|せつびこうじ}は、{家|いえ}に{雨|あめ}が{入|はい}らなくなってから{行|おこな}われます。'),
  ch('q5', 'inference', 'Varför får ingen gå under kranen när den lyfter något?', ['Något kan falla ner', 'Kranen kan köra iväg', 'Det är för kallt där', 'Där görs installationer'],
     'En skruv eller ett verktyg som faller från en hög våning kan skada någon allvarligt.', '{高|たか}い{階|かい}からねじや{道具|どうぐ}が{落|お}ちると、{人|ひと}に{大|おお}けがをさせることがあるからです。')])
conv = ('Ni pratar om hur ett hus byggs och om traditioner på bygget.',
 ['Har du följt ett bygge nära där du bor? Vad såg du?', 'Finns det en fest som liknar taklagsfest i Japan?',
  'Vilken etapp i ett bygge tror du är svårast?', 'Vilken takhöjd tycker du om i ett hem?'])
fd(102, 'arbetsmoment-och-etapper', 'Arbetsmoment och etapper', '{作業工程|さぎょうこうてい}と{段階|だんかい}',
   'Lär dig beskriva i vilken ordning ett hus byggs, vilka mål som finns i tidsplanen och hur man skyddar sig mot risker under arbetet.',
   '{家|いえ}がどの{順番|じゅんばん}で{建|た}てられるか、{工程表|こうていひょう}にどんな{目標|もくひょう}があるか、そして{作業中|さぎょうちゅう}の{危険|きけん}からどう{身|み}を{守|まも}るかを{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['byggteknik', 'byggprocess'])
