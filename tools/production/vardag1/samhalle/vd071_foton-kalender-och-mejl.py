import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from vd import *
fix('s.självutlösare.1', defSv='En funktion på en mobil som tar bilden några sekunder efter att man har tryckt, så att man själv hinner komma med på bilden.',
    defJa='ボタンを{押|お}してから{数秒後|すうびょうご}に{写真|しゃしん}が{撮|と}れる、スマホなどの{機能|きのう}。{自分|じぶん}も{写真|しゃしん}に{入|はい}ることができる。')
fix('s.panoramabild.1', defSv='Ett foto som är mycket brett och visar mycket av det som finns runt en, till exempel ett helt berg eller en hel strand.',
    defJa='{山|やま}{全体|ぜんたい}や{浜辺|はまべ}{全体|ぜんたい}など、まわりの{広|ひろ}い{範囲|はんい}を{写|うつ}した、とても{横長|よこなが}の{写真|しゃしん}。',
    examples=[{'sv': 'Från berget tog jag en panoramabild av hela staden.', 'ja': '{山|やま}の{上|うえ}から、{町|まち}{全体|ぜんたい}のパノラマ{写真|しゃしん}を{撮|と}りました。'}])
fix('s.motljus.1', defSv='Ljus som kommer bakifrån det man tar en bild av, rakt mot den som tar bilden, så att personer och saker blir mörka på bilden.',
    defJa='{撮|と}るものの{後|うし}ろから、{撮|と}る{人|ひと}に{向|む}かって{来|く}る{光|ひかり}。{人|ひと}や{物|もの}が{写真|しゃしん}で{暗|くら}く{写|うつ}ってしまう。')
fix('s.filter.1', examples=[{'sv': 'Vattnet går genom ett filter innan man dricker det.', 'ja': '{水|みず}は{飲|の}む{前|まえ}にフィルターを{通|とお}ります。'}])
fix('s.arrangör.1', defSv='Den som ordnar ett möte eller en fest och skickar ut inbjudan.',
    defJa='{会議|かいぎ}やパーティーを{企画|きかく}して、{招待|しょうたい}を{送|おく}る{人|ひと}。')
fix('s.signatur.1', defSv='Namn, jobb och telefonnummer som står längst ner i ett mejl och som kommer med automatiskt.',
    defJa='メールのいちばん{下|した}に{自動的|じどうてき}に{入|はい}る、{名前|なまえ}、{仕事|しごと}、{電話番号|でんわばんごう}など。')
fix('s.signatur.2', defSv='Ens namn som man skriver för hand, till exempel på ett viktigt papper.',
    defJa='{大事|だいじ}な{書類|しょるい}などに、{手|て}で{書|か}く{自分|じぶん}の{名前|なまえ}。',
    examples=[{'sv': 'Papperet gäller inte utan din signatur.', 'ja': 'その{書類|しょるい}はあなたのサインがないと{有効|ゆうこう}になりません。'}])
reading = ('Fotopromenad vecka 34', [
 'Johan får ett mejl från Karin i fotoföreningen.',
 '”Hej alla deltagare! Nu är det snart dags för vår fotopromenad. Vi ses lördag vecka 34 klockan tio vid kyrkan. Ta med mobilen och bra skor.',
 'Vi går upp på berget bakom staden. Därifrån kan man ta en fin panoramabild av hela sjön. Tänk på solen: står någon i motljus, blir ansiktet mörkt på bilden. Ställ dig så att solen är bakom dig. Uppe på berget tar vi en bild på hela gruppen. Jag ställer mobilen på en sten och använder självutlösaren, så att jag också kommer med.',
 'Efteråt visar vi bilderna för varandra på ett kafé. Använd gärna ett filter, men visa också bilden utan.',
 'Kan du inte den dagen? Svara på inbjudan i kalendern och föreslå en ny tid. Jag är arrangör, så jag ser alla svar. Vi ses! Karin”',
 'Johan vill fråga om mer, så han svarar på mejlet. Han får genast ett frånvaromeddelande: Karin har semester till vecka 33. Vilket veckonummer har vi nu? Johan tittar i kalendern. Det är vecka 32, så hon kommer tillbaka före promenaden. Men längst ner i mejlet står hennes signatur med telefonnummer, så han ringer henne i stället.'],
 [ch('q1', 'detail', 'Vilken vecka är fotopromenaden?', ['Vecka 34', 'Vecka 33', 'Vecka 32', 'Vecka 43'],
     'Vi ses lördag vecka 34 klockan tio vid kyrkan.', '34{週目|しゅうめ}の{土曜日|どようび}、10{時|じ}に{教会|きょうかい}の{前|まえ}で{会|あ}います。'),
  ch('q2', 'usage', 'Varför ska man ställa sig så att solen är bakom en?', ['Annars blir ansiktet mörkt på bilden.', 'Annars blir det för varmt.', 'Annars ser man inte sjön.', 'Annars fungerar inte mobilen.'],
     'Tänk på solen: står någon i motljus, blir ansiktet mörkt på bilden.', '{逆光|ぎゃっこう}になると、{写真|しゃしん}で{顔|かお}が{暗|くら}くなってしまうからです。'),
  ch('q3', 'detail', 'Hur kommer Karin med på bilden av gruppen?', ['Hon använder självutlösaren.', 'Johan tar bilden.', 'Hon tar en panoramabild.', 'Hon ber en man vid sjön.'],
     'Jag ställer mobilen på en sten och använder självutlösaren, så att jag också kommer med.', 'カリンはスマホを{石|いし}の{上|うえ}に{置|お}いて、セルフタイマーを{使|つか}います。'),
  tf('q4', 'usage', 'Den som inte kan komma ska svara i kalendern och ge en annan dag.', True,
     'Svara på inbjudan i kalendern och föreslå en ny tid.', '{来|こ}られない{人|ひと}は、カレンダーの{招待|しょうたい}に{返事|へんじ}をして、{別|べつ}の{日時|にちじ}を{提案|ていあん}します。'),
  tf('q5', 'inference', 'Karin är borta när Johan skickar sitt mejl.', True,
     'Han får genast ett frånvaromeddelande: Karin har semester till vecka 33.', 'すぐに{不在|ふざい}{通知|つうち}が{届|とど}いたので、カリンは{休暇中|きゅうかちゅう}だと{分|わ}かります。')])
conv = ('Ni pratar om att ta bilder med mobilen och om att planera saker med kalender och mejl.',
 ['Vad tar du helst bilder av med mobilen?', 'Använder du filter på dina bilder? Varför eller varför inte?',
  'Brukar du skriva ett frånvaromeddelande när du har semester?', 'Använder man veckonummer i Japan? När är det bra att ha dem?'])
vd(71, 'foton-kalender-och-mejl', 'Foton, kalender och mejl', '{写真|しゃしん}、カレンダー、メール',
   'Lär dig förstå ett mejl om en träff, ge tips om att ta bra bilder med mobilen och svara på en inbjudan i kalendern.',
   '{集|あつ}まりについてのメールを{理解|りかい}し、スマホでいい{写真|しゃしん}を{撮|と}るこつを{伝|つた}え、カレンダーの{招待|しょうたい}に{返事|へんじ}できるようになります。',
   'B1', reading, conv, tags=['samhälle', 'digitalt', 'foto', 'mejl'])
