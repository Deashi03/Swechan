import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
reading = ('Natten vid muren', [
 'När en hög mur omsluter en stad finns det bara två vägar in: genom porten eller över muren. Ett vanligt sätt att ta en stad var därför att storma muren på natten, när det var mörkt och tyst. Soldaterna bar fram långa stormstegar och lade dem på marken nära muren. Några hade änterhakar och linor; varje hake satt på ett starkt rep.',
 'När allt var klart reste de stegarna mot muren. En soldat kastade upp en änterhake så att den hakade fast i kanten högst upp. Sedan började männen klänga uppför stegarna och linorna, så snabbt och tyst de kunde.',
 'Det var svårt att få fotfäste på den våta muren. Den förste som försökte var nästan uppe vid murkrönet. Men en försvarare fick syn på honom. Han ropade, och snart var hela muren full av män.',
 'Försvararna hivade upp stora stenar och stötte bort stegarna. En soldat tappade taget och störtade ner. Anfallet hade upptäckts för tidigt, och försvararna lyckades stoppa det.',
 'Vid porten försökte en annan grupp forcera porten med en tung stock. Men porten höll. När det började ljusna drog sig angriparna tillbaka. Ett sådant anfall var farligt och misslyckades ofta. Därför valde många angripare i stället att vänta och svälta ut staden.',
 ], [
  ch('q1', 'detail', 'Vad bar soldaterna fram och lade nära muren?', ['Långa stormstegar', 'Stora stenar', 'Tunga vagnar', 'Små båtar'],
     'Soldaterna bar fram långa stormstegar och lade dem på marken nära muren.', '{兵士|へいし}たちは{長|なが}い{攻城|こうじょう}ばしごを{運|はこ}んで、{壁|かべ}の{近|ちか}くの{地面|じめん}に{置|お}きました。'),
  ch('q2', 'usage', 'Vad gjorde änterhaken när soldaten kastade upp den?', ['Den hakade fast i kanten', 'Den slog sönder porten', 'Den föll i vattnet', 'Den tände en eld'],
     'En soldat kastade upp en änterhake så att den hakade fast i kanten högst upp.', '{兵士|へいし}がかぎ{縄|なわ}を{投|な}げ{上|あ}げると、いちばん{上|うえ}の{縁|へり}に{引|ひ}っかかりました。'),
  tf('q3', 'detail', 'Det var lätt att få fotfäste på muren.', False,
     'Det var svårt att få fotfäste på den våta muren.', 'ぬれた{壁|かべ}では、{足場|あしば}を{得|え}るのが{難|むずか}しかったのです。'),
  tf('q4', 'inference', 'Anfallet misslyckades eftersom försvararna upptäckte det för tidigt.', True,
     'Anfallet hade upptäckts för tidigt, och försvararna lyckades stoppa det.', '{攻撃|こうげき}は{早|はや}すぎる{段階|だんかい}で{見|み}つかり、{守|まも}る{側|がわ}はそれを{止|と}めることができました。'),
  ch('q5', 'inference', 'Varför valde många angripare att vänta i stället för att storma?', ['Ett anfall var farligt och misslyckades ofta', 'De hade inga stegar', 'De ville inte ha staden', 'Porten var alltid öppen'],
     'Ett sådant anfall var farligt och misslyckades ofta.', 'そのような{攻撃|こうげき}は{危険|きけん}で、よく{失敗|しっぱい}しました。'),
 ])
conv = ('Ni pratar om hur man försökte ta sig in i en stad med murar.',
 ['Hur tror du att det kändes att klänga uppför en stege i mörkret?', 'Vad var det bästa sättet att försvara en mur, tycker du?', 'Varför tror du att man anföll på natten?', 'Har du sett en film med en sådan scen? Vad hände?'])
fd(362, 'stormstegar-och-anterhakar', 'Stormstegar och änterhakar', '{攻城|こうじょう}ばしごとかぎ{縄|なわ}',
   'Lär dig hur soldater försökte ta sig upp på en mur med stegar och rep, och hur försvararna stoppade dem.',
   '{兵士|へいし}たちがはしごや{縄|なわ}で{城壁|じょうへき}を{登|のぼ}ろうとしたこと、そして{守|まも}る{側|がわ}がそれをどのように{防|ふせ}いだかを{学|まな}びます。',
   'B2', reading, conv, tags=['historia', 'krig', 'belägring'])
