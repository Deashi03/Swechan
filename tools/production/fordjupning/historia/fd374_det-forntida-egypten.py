import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
reading = ('Faraonernas land', [
 'Historikern Herodotos från Grekland kallade Egypten för ”Nilens gåva”. Varje sommar steg floden och lämnade svart och bördig jord efter sig. Omkring 3100 före Kristus blev hela Egypten ett rike med en kung, faraon. Folket trodde att faraon var gudomlig. Präster, ämbetsmän och skrivare hjälpte faraon att styra.',
 'Människorna i Egypten trodde på livet efter döden. Kroppen måste finnas kvar för att själen skulle kunna leva vidare. Därför balsamerade man de döda, och kroppen blev en mumie. I gravkammaren lade man gravgåvor som mat, möbler och smycken.',
 'De tre stora pyramiderna i Giza byggdes för omkring 4500 år sedan. Bredvid dem ligger den stora sfinxen. Forskare tror i dag att pyramiderna byggdes av tusentals arbetare som fick lön, inte av slavar. Nästan alla gravar tömdes av gravplundrare, men år 1922 hittade man Tutankhamons grav med nästan allt kvar.',
 'I Egypten skrev man med hieroglyfer på väggar och på papyrus. Efter romartiden glömde man bort hur man läste dem. År 1799 hittade franska soldater Rosettestenen, där samma text står på tre olika sätt, bland annat på grekiska. Med hjälp av den lyckades Champollion från Frankrike tyda hieroglyferna år 1822.',
 'Egypten var inte alltid självständigt. År 525 före Kristus erövrades landet av Persien. Då var det inte längre en farao som bestämde, utan storkonungen i Persien, som styrde över många länder och folk från Egypten till Indien.',
 ], [
  ch('q1', 'inference', 'Varför kallades Egypten ”Nilens gåva”?', ['Floden gav landet bördig jord', 'Floden skyddade mot fiender', 'Faraon bodde vid floden', 'Pyramiderna låg vid floden'],
     'Varje sommar steg floden och lämnade svart och bördig jord efter sig.', '{毎年|まいとし}{夏|なつ}になると{川|かわ}の{水|みず}が{増|ふ}え、{黒|くろ}くて{肥沃|ひよく}な{土|つち}を{残|のこ}したからです。'),
  ch('q2', 'detail', 'Varför balsamerade man de döda i Egypten?', ['Kroppen skulle finnas kvar för livet efter döden', 'De ville visa kroppen på museer', 'Det var en sjukdom', 'Faraon ville ha fler skrivare'],
     'Kroppen måste finnas kvar för att själen skulle kunna leva vidare.', '{魂|たましい}が{生|い}き{続|つづ}けるためには、{体|からだ}が{残|のこ}っていなければなりませんでした。'),
  tf('q3', 'detail', 'Forskare tror i dag att pyramiderna byggdes av slavar.', False,
     'Forskare tror i dag att pyramiderna byggdes av tusentals arbetare som fick lön, inte av slavar.', '{今|いま}の{研究者|けんきゅうしゃ}は、ピラミッドは{奴隷|どれい}ではなく、{給料|きゅうりょう}をもらった{何千人|なんぜんにん}もの{労働者|ろうどうしゃ}が{建|た}てたと{考|かんが}えています。'),
  ch('q4', 'usage', 'Vad hjälpte Champollion att tyda hieroglyferna?', ['En sten där samma text stod på tre sätt', 'En gravplundrare', 'En mumie', 'En papyrus på franska'],
     'År 1799 hittade franska soldater Rosettestenen, där samma text står på tre olika sätt, bland annat på grekiska.', '1799{年|ねん}にフランスの{兵士|へいし}がロゼッタ・ストーンを{見|み}つけました。そこには{同|おな}じ{文|ぶん}が{三|みっ}つの{書|か}き{方|かた}で{書|か}かれていました。'),
  tf('q5', 'inference', 'Efter år 525 före Kristus bestämde en kung som bodde utanför Egypten över landet.', True,
     'Då var det inte längre en farao som bestämde, utan storkonungen i Persien, som styrde över många länder och folk från Egypten till Indien.', 'それからはファラオではなく、エジプトからインドまでの{多|おお}くの{国|くに}と{民族|みんぞく}を{支配|しはい}したペルシアの{大王|だいおう}が{決|き}めるようになりました。'),
 ])
conv = ('Ni pratar om det forntida Egypten.',
 ['Varför tror du att faraonerna ville ha så stora gravar?', 'Vad tycker du om att mumier visas på museer?', 'Hur skulle det vara att kunna läsa hieroglyfer?', 'Finns det stora gamla gravar i Japan? Vad vet du om dem?'])
fd(374, 'det-forntida-egypten', 'Det forntida Egypten', '{古代|こだい}エジプト',
   'Lär dig om det forntida Egypten: faraonernas makt, tron på ett liv efter döden och hur forskarna till slut kunde läsa hieroglyferna.',
   '{古代|こだい}エジプトについて、ファラオの{権力|けんりょく}、{死後|しご}の{世界|せかい}への{信仰|しんこう}、そして{研究者|けんきゅうしゃ}がついにヒエログリフを{読|よ}めるようになった{経緯|けいい}を{学|まな}びます。',
   'B2', reading, conv, tags=['historia', 'antiken', 'Egypten'])
