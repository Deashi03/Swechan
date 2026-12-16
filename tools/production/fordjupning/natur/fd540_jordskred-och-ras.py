import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
reading = ('Marken som börjar glida', [
 'Längs Göta älv, mellan Vänern och Göteborg, finns det mycket lera. Leran bildades i havet efter istiden, när dalen låg under vatten. Den är ofta randig, med tunna ljusa och mörka lager. Varje par av lager visar ett år.',
 'En del av leran är kvicklera. Från början fanns det salt i den, och saltet höll ihop de små lerkornen. Under tusentals år har regnvatten tagit bort saltet. Kvar blev en lera som kan bli flytande nästan på en gång när den rörs eller får för mycket tyngd på sig. Kvicklera sträcker sig under stora delar av älvdalen.',
 'Risken för jordskred blir störst när marken är vattenmättad, alltså så full av vatten att den inte kan ta upp mer. Då kan ett helt stycke mark börja glida, med hus, vägar och åkermark ovanpå. Tusentals ton jord kan försvinna på några minuter. I Tuve i Göteborg kom ett sådant jordskred en novemberkväll 1977. Flera hus förstördes, och nio människor omkom.',
 'Räddningsarbetet efter ett jordskred pågår ofta i mörkret, och då har räddningspersonalen pannlampor och stora strålkastare. Men det bästa är att jordskredet aldrig händer.',
 'Därför är markanvändningen viktig. Kommunerna får inte bygga nya hus där marken är osäker, och man får inte lägga stora mängder jord och sten nära älven. Ett jordskred i Göta älv kan också bli ett problem för dricksvattnet. Göteborg tar sitt vatten från älven, och om det kommer mycket lera i vattnet blir det mycket svårare att rena det.'],
 [ch('q1', 'detail', 'Vad visar varje par av lager i den randiga leran?', ['Ett år', 'En dag', 'Hundra år', 'Ett jordskred'],
     'Varje par av lager visar ett år.', '{一組|ひとくみ}の{層|そう}が{一年|いちねん}を{表|あらわ}します。'),
  ch('q2', 'usage', 'Varför kan kvicklera plötsligt bli flytande?', ['Saltet som höll ihop lerkornen är borta', 'Den innehåller för mycket sand', 'Den är frusen', 'Den har för många stenar'],
     'Från början fanns det salt i den, och saltet höll ihop de små lerkornen.', 'もともと{粘土|ねんど}には{塩|しお}があり、それが{小|ちい}さな{粒|つぶ}をつなぎとめていましたが、{雨水|あまみず}がその{塩|しお}を{洗|あら}い{流|なが}しました。'),
  tf('q3', 'detail', 'Risken för jordskred är störst när marken är torr.', False,
     'Risken för jordskred blir störst när marken är vattenmättad, alltså så full av vatten att den inte kan ta upp mer.', '{地|じ}すべりの{危険|きけん}がいちばん{高|たか}いのは、{地面|じめん}がこれ{以上|いじょう}{水|みず}を{吸|す}えないほど{水|みず}を{含|ふく}んでいるときです。'),
  tf('q4', 'detail', 'Nio människor omkom i jordskredet i Tuve.', True,
     'Flera hus förstördes, och nio människor omkom.', '{何軒|なんけん}もの{家|いえ}がこわれ、9{人|にん}が{亡|な}くなりました。'),
  ch('q5', 'inference', 'Varför kan ett jordskred i Göta älv bli ett problem för Göteborg?', ['Staden tar sitt dricksvatten från älven', 'Staden ligger på ett berg', 'Alla åkrar ligger i staden', 'Det finns inga vägar dit'],
     'Göteborg tar sitt vatten från älven, och om det kommer mycket lera i vattnet blir det mycket svårare att rena det.', 'ヨーテボリは{川|かわ}から{水|みず}をとっているので、{水|みず}に{粘土|ねんど}がたくさん{入|はい}ると、{浄化|じょうか}がずっと{難|むずか}しくなります。')])
conv = ('Ni pratar om jordskred och om hur man kan bo säkert.',
 ['Finns det risk för jordskred där du bor, i Sverige eller i Japan?', 'Vem ska betala när ett jordskred förstör hus: ägaren, kommunen eller staten?',
  'Skulle du köpa ett hus nära en älv med mycket lera? Varför eller varför inte?', 'Vad borde man göra med marken som ligger i ett riskområde?'])
fd(540, 'jordskred-och-ras', 'Jordskred och ras', '{地|じ}すべりと{崩落|ほうらく}',
   'Lär dig förklara varför jordskred händer i lerområden, vad kvicklera är och hur samhället kan minska risken genom att planera hur marken används.',
   '{粘土|ねんど}の{多|おお}い{地域|ちいき}で{地|じ}すべりが{起|お}こる{理由|りゆう}やクイッククレイとは{何|なに}かを{説明|せつめい}し、{土地|とち}の{使|つか}い{方|かた}を{計画|けいかく}することで{社会|しゃかい}がどう{危険|きけん}を{減|へ}らせるかを{説明|せつめい}できるようになります。',
   'C1', reading, conv, tags=['geologi', 'naturkatastrofer'],
   factSources=[('Skredet i Tuve i Göteborg 1977 förstörde flera hus, och nio människor omkom.', 'Statens geotekniska institut (SGI), Tuveskredet 1977', 'aldrig')])
