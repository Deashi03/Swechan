import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from vd import *
fix('s.kalenderinbjudan.1', defSv='En inbjudan till ett möte som man får i kalendern i mobilen eller datorn, eller i ett mejl, och som man kan tacka ja eller nej till.',
    defJa='スマホやパソコンのカレンダー、またはメールで{届|とど}く{会議|かいぎ}などへの{招待|しょうたい}。{参加|さんか}するかどうかを{返事|へんじ}できる。')
fix('s.lägga-in.2', defSv='Lägga mat i vatten med salt, socker eller annat, så att den håller länge.',
    defJa='{長|なが}くもつように、{食|た}べ{物|もの}を{塩|しお}や{砂糖|さとう}などを{入|い}れた{水|みず}に{漬|つ}ける。')
fix('s.delad-kalender.1', defSv='En kalender i mobilen eller datorn som flera personer kan se och skriva i, till exempel en familj eller kollegor.',
    defJa='{家族|かぞく}や{同僚|どうりょう}など、{複数|ふくすう}の{人|ひと}が{見|み}たり{書|か}き{込|こ}んだりできる、スマホやパソコンのカレンダー。')
reading = ('Familjens kalender', [
 'Aiko och Erik har en delad kalender i mobilen. Där lägger de in allt som familjen ska göra: jobb, möten, fritid och tider hos läkaren. Mias pianolektion på tisdagar är en återkommande tid, så den syns varje vecka.',
 'En måndag får Erik en kalenderinbjudan från skolan där han jobbar. Alla lärare ska gå en kurs på fredag. Det är en heldag, från åtta till fyra.',
 'Men Erik ser ett problem. Kursen krockar med Leos tid hos tandläkaren klockan tio. Han frågar Aiko om hon kan gå med Leo i stället. – Tyvärr, jag är upptagen hela fredagen, säger hon.',
 'Erik ringer tandläkaren. – Har ni någon ledig tid nästa vecka? frågar han. Det finns en tid på onsdag klockan två. Erik tar den och lägger in den i kalendern direkt.',
 'Till sist kan Erik tacka ja till kursen. Han lägger också in en påminnelse dagen före tandläkaren, så att ingen i familjen glömmer tiden.'],
 [ch('q1', 'detail', 'Vad gör Mia varje tisdag?', ['Hon har pianolektion.', 'Hon går till tandläkaren.', 'Hon går en kurs.', 'Hon jobbar.'],
     'Mias pianolektion på tisdagar är en återkommande tid, så den syns varje vecka.', 'ミアの{毎週|まいしゅう}{火曜日|かようび}のピアノのレッスンは{繰|く}り{返|かえ}しの{予定|よてい}なので、{毎週|まいしゅう}カレンダーに{表示|ひょうじ}されます。'),
  ch('q2', 'usage', 'Kursen är en heldag. Vad betyder det?', ['Den håller på nästan hela dagen.', 'Den är bara på morgonen.', 'Den är på kvällen.', 'Den håller på i en vecka.'],
     'Det är en heldag, från åtta till fyra.', '8{時|じ}から4{時|じ}までの{終日|しゅうじつ}の{講座|こうざ}です。'),
  ch('q3', 'inference', 'Varför kan Erik inte gå med Leo till tandläkaren på fredag?', ['Han ska gå en kurs då.', 'Han är sjuk.', 'Tandläkaren har stängt.', 'Leo vill inte gå.'],
     'Kursen krockar med Leos tid hos tandläkaren klockan tio.', '{講座|こうざ}が、レオの10{時|じ}の{歯医者|はいしゃ}の{予約|よやく}と{重|かさ}なっているからです。'),
  tf('q4', 'detail', 'Aiko kan gå med Leo till tandläkaren på fredag.', False,
     '– Tyvärr, jag är upptagen hela fredagen, säger hon.', 'アイコは「あいにく{金曜日|きんようび}は{一日中|いちにちじゅう}{予定|よてい}がある」と{言|い}っています。'),
  tf('q5', 'detail', 'Erik säger nej till kursen.', False,
     'Till sist kan Erik tacka ja till kursen.', 'エリックは{講座|こうざ}への{招待|しょうたい}を{受|う}けます。')])
conv = ('Ni pratar om hur man planerar veckan med en kalender.',
 ['Använder du en kalender i mobilen eller på papper?', 'Har du någon återkommande tid varje vecka?',
  'Vad gör du när två tider krockar?', 'Delar du kalender med någon? Vad är bra och dåligt med det?'])
vd(81, 'familjens-kalender', 'Planera veckan i kalendern', 'カレンダーで{一週間|いっしゅうかん}を{計画|けいかく}する',
   'Lär dig berätta hur man planerar veckan i en kalender, svarar på en inbjudan och flyttar en tid som krockar med något annat.',
   'カレンダーで{一週間|いっしゅうかん}の{予定|よてい}を{立|た}て、{招待|しょうたい}に{返事|へんじ}をし、ほかの{予定|よてい}と{重|かさ}なった{予約|よやく}を{移|うつ}す{方法|ほうほう}を{話|はな}せるようになります。',
   'B1', reading, conv, tags=['samhälle', 'digitalt', 'kalender'])
