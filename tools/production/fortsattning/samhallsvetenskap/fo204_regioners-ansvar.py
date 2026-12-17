import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fo import *
fix('s.vårdgaranti.1', synonyms=[{'senseId': 's.vårdkö.1', 'relation': 'related'}], examples=[
    {'sv': 'Enligt vårdgarantin ska du få komma till specialistvården inom 90 dagar.', 'ja': '{医療保証|いりょうほしょう}によれば、90{日|にち}{以内|いない}に{専門医|せんもんい}にかかれるはずです。'},
    {'sv': 'Enligt vårdgarantin ska jag få en tid inom tre månader.', 'ja': '{医療保証|いりょうほしょう}によると、3か{月|げつ}{以内|いない}に{予約|よやく}がとれるはずです。'}],
    explanation={'sv': 'Vårdgarantin är en regel i svensk lag som säger hur snabbt man ska få vård. Man ska få kontakt med vårdcentralen samma dag, träffa någon inom några dagar och få komma till specialistvården inom 90 dagar efter en remiss. Om vården inte klarar det kan man få hjälp att hitta vård någon annanstans.',
    'ja': '「vårdgaranti」は、どのくらい{早|はや}く{医療|いりょう}を{受|う}けられるべきかを{定|さだ}めたスウェーデンの{法律|ほうりつ}の{決|き}まりです。{診療所|しんりょうじょ}には{当日|とうじつ}に{連絡|れんらく}がつき、{数日|すうじつ}{以内|いない}に{誰|だれ}かに{会|あ}え、{紹介状|しょうかいじょう}のあと90{日|にち}{以内|いない}に{専門医|せんもんい}にかかれることになっています。それが{守|まも}られないときは、ほかの{場所|ばしょ}で{医療|いりょう}を{受|う}けられるよう{手助|てだす}けしてもらえます。'},
    usageNote={'sv': 'När många väntar på vård talar man om en kö i vården. Vårdgarantin säger hur lång väntan längst får vara.',
    'ja': '{多|おお}くの{人|ひと}が{医療|いりょう}を{待|ま}っているときは「{医療|いりょう}の{行列|ぎょうれつ}（kö）」と{言|い}います。「vårdgaranti」は{待|ま}つ{時間|じかん}の{上限|じょうげん}を{定|さだ}めたものです。'})
fix('s.högkostnadsskydd.1', usageNote={'sv': 'Högkostnadsskyddet sätter ett tak för hur mycket man betalar under ett år. För läkemedel gäller det bara de läkemedel som staten hjälper till att betala.',
    'ja': 'högkostnadsskydd は、1{年|ねん}に{払|はら}う{金額|きんがく}に{上限|じょうげん}を{設|もう}けるものです。{薬|くすり}については、{国|くに}が{費用|ひよう}を{補助|ほじょ}する{薬|くすり}だけが{対象|たいしょう}です。'},
    synonyms=[{'senseId': 's.läkemedelsförmån.1', 'relation': 'related'}])
fix('s.tandvård.1', defSv='Vård av tänderna, till exempel undersökningar och hjälp med hål i tänderna hos tandläkaren.',
    defJa='{歯医者|はいしゃ}での{検査|けんさ}や{虫歯|むしば}の{治療|ちりょう}など、{歯|は}の{医療|いりょう}。')
reading = ('Vad gör regionen?', [
 'Sverige har 21 län, och i varje län finns en region. Före 2019 kallades regionerna landsting. Varje region styrs av ett regionfullmäktige, som väljs i regionvalet samma dag som riksdagsvalet. Regionens viktigaste politiker kallas ofta regionråd.',
 'Regionernas största ansvar är sjukvården. När du blir sjuk går du oftast först till en vårdcentral. Behöver du specialistvård, får du komma till ett sjukhus. Enligt vårdgarantin ska du inte behöva vänta för länge.',
 'När du träffar en läkare betalar du en patientavgift. Men tack vare högkostnadsskyddet behöver du inte betala mer än en viss summa per år. Resten betalas med skatt. Regionen ansvarar också för ambulanserna och för tandvård för barn och unga.',
 'Även kollektivtrafiken är en viktig uppgift för regionerna, ofta tillsammans med kommunerna. Bussar och regionala tåg gör det möjligt att bo i en ort och arbeta i en annan.',
 'Dessutom arbetar regionerna med utveckling och kultur. De vill att det ska finnas jobb, utbildning och teater i hela regionen, inte bara i den största staden.'],
 [ch('q1', 'detail', 'Vad hette regionerna före 2019?', ['Landsting', 'Kommuner', 'Län', 'Nämnder'],
     'Före 2019 kallades regionerna landsting.', '2019{年|ねん}より{前|まえ}は「landsting」と{呼|よ}ばれていました。'),
  ch('q2', 'detail', 'Vad är regionernas största ansvar?', ['Sjukvården', 'Skolor', 'Bygglov', 'Polisen'],
     'Regionernas största ansvar är sjukvården.', '{広域|こういき}{自治体|じちたい}のいちばん{大|おお}きな{責任|せきにん}は{医療|いりょう}です。'),
  ch('q3', 'usage', 'Vad gör högkostnadsskyddet?', ['Det gör att man inte betalar mer än en viss summa per år', 'Det gör att man inte behöver vänta', 'Det gör att vården blir bättre', 'Det gör att man får en egen läkare'],
     'Men tack vare högkostnadsskyddet behöver du inte betala mer än en viss summa per år.', '1{年|ねん}に{払|はら}う{額|がく}に{上限|じょうげん}をつける{制度|せいど}です。'),
  tf('q4', 'detail', 'Regionerna ansvarar för ambulanserna.', True,
     'Regionen ansvarar också för ambulanserna och för tandvård för barn och unga.', '{救急車|きゅうきゅうしゃ}は{広域|こういき}{自治体|じちたい}の{担当|たんとう}です。'),
  tf('q5', 'inference', 'Regionerna vill bara lägga pengar på den största staden.', False,
     'De vill att det ska finnas jobb, utbildning och teater i hela regionen, inte bara i den största staden.', '{広域|こういき}{自治体|じちたい}は、いちばん{大|おお}きな{町|まち}だけでなく{地域|ちいき}{全体|ぜんたい}のことを{考|かんが}えています。')])
conv = ('Ni pratar om vården och om vad regionen ansvarar för.',
 ['Hur ofta går du till vårdcentralen?', 'Vad tycker du om patientavgifterna i Sverige?',
  'Åker du ofta kollektivtrafik mellan olika orter?', 'Vem ansvarar för sjukvården i Japan?'])
fo(204, 'regioners-ansvar', 'Regioners ansvar', '{広域|こういき}{自治体|じちたい}の{責任|せきにん}',
   'Du lär dig vad en region är och vad den ansvarar för, framför allt sjukvården, och hur regionens politiker väljs och styr.',
   'レギオン（{広域自治体|こういきじちたい}）とは{何|なに}か、そして{特|とく}に{医療|いりょう}をはじめ、レギオンが{何|なに}に{責任|せきにん}を{持|も}っているか、レギオンの{政治家|せいじか}がどのように{選|えら}ばれ、{運営|うんえい}しているかを{学|まな}びます。',
   'B2', reading, conv, tags=['politik', 'kommun', 'vård'])
