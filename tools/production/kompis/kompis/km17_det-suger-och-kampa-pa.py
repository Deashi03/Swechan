import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from km import *
from ka_util import vplan

INF = 'informal'
set_sense('s.kämpa-på.1', examples=[{'sv': 'Det är tungt, men vi kämpar på.', 'ja': '{大変|たいへん}だけど、がんばり{続|つづ}けているよ。'},
                                     {'sv': 'Kämpa på, du klarar det!', 'ja': 'がんばって、きみならできるよ！'}])
set_sense('s.sur.3', defSv='På dåligt humör och lite arg.', examples=[{'sv': 'Varför är du så sur i dag?', 'ja': '{今日|きょう}はどうしてそんなに{機嫌|きげん}が{悪|わる}いの？'},
                               {'sv': 'Hon är sur på mig för att jag glömde att ringa.', 'ja': '{電話|でんわ}するのを{忘|わす}れたから、{彼女|かのじょ}は{私|わたし}に{怒|おこ}っている。'}],
  explanation={'sv': 'Sur är man när man är på dåligt humör en längre stund och kanske inte vill prata. Man är sur på någon. Arg är starkare och kommer ofta snabbt. Sur om mat betyder något annat: smak som citron.',
               'ja': '「sur」は、しばらく{機嫌|きげん}が{悪|わる}く、あまり{話|はな}したくないような{状態|じょうたい}です。「sur på någon（{誰|だれ}かに{対|たい}して）」と{言|い}います。「arg」のほうが{強|つよ}く、{急|きゅう}に{怒|おこ}る{感|かん}じです。{食|た}べ{物|もの}について「sur」と{言|い}うと「すっぱい」という{別|べつ}の{意味|いみ}になります。'})
set_sense('s.hopplös.2', defSv='Mycket dålig på något, eller svår att ha att göra med.', labelSv='vardagligt', register=INF,
  examples=[{'sv': 'Jag är hopplös på att komma ihåg namn.', 'ja': '{私|わたし}は{名前|なまえ}を{覚|おぼ}えるのが{本当|ほんとう}に{苦手|にがて}だ。'},
            {'sv': 'Du är hopplös! Du har glömt nycklarna igen.', 'ja': 'しょうがないなあ！また{鍵|かぎ}を{忘|わす}れたの？'}],
  explanation={'sv': 'Hopplös på något är man när man är mycket dålig på det: Jag är hopplös på matte. Säger man Du är hopplös! till en kompis är det ofta snällt och lite på skämt. Om ett läge betyder hopplös i stället att det inte kan bli bra.',
               'ja': '「hopplös på något」は、{何|なに}かがとても{苦手|にがて}だという{意味|いみ}です（Jag är hopplös på matte.＝{数学|すうがく}がまるでだめ）。{友|とも}だちに「Du är hopplös!」と{言|い}うときは、たいてい{優|やさ}しく、{少|すこ}し{冗談|じょうだん}っぽい{感|かん}じです。{状況|じょうきょう}について{言|い}うと「{望|のぞ}みがない」という{意味|いみ}になります。'},
  usageNote={'sv': 'Vardagligt, ofta på skämt bland vänner.', 'ja': 'くだけた{言|い}い{方|かた}で、{友|とも}だちの{間|あいだ}ではよく{冗談|じょうだん}として{使|つか}います。'})

set_sense('s.pinsam.1', defSv='Som gör att man skäms och inte vet var man ska titta.')
set_sense('s.sur.1', defSv='Som smakar som citron.', examples=[{'sv': 'Gröna äpplen är ofta sura.', 'ja': '{青|あお}いりんごはたいていすっぱい。'}])
set_sense('s.sur.2', defSv='I kemi: om en vätska som är som citron och inte som tvål.')
set_sense('s.sur.4', defSv='Om väder eller mark: blöt och kall.', examples=[{'sv': 'Det var ett surt och kallt väder hela helgen.', 'ja': '{週末|しゅうまつ}はずっと{湿|しめ}っぽくて{寒|さむ}い{天気|てんき}だった。'}])
set_sense('s.frustrerad.1', explanation={'sv': 'Frustrerad är man när något inte går som man vill och man inte kan göra något åt det. Man blir både lite arg och trött. Irriterad är man på något litet; frustrerad är ofta starkare.',
  'ja': '「frustrerad」は、{思|おも}いどおりにいかず、どうすることもできないときの{気持|きも}ちです。{少|すこ}し{怒|おこ}っていて、{疲|つか}れてもいます。「irriterad」は{小|ちい}さなことにいらいらすることで、「frustrerad」のほうがたいてい{強|つよ}い{気持|きも}ちです。'})

E = [
a('irriterande', 'indecl', 'B1',
  s('いらいらする、{腹|はら}{立|だ}たしい', 'Som gör en lite arg, ofta för att det händer igen och igen.', '{何度|なんど}も{起|お}こるなどして、{人|ひと}を{少|すこ}し{怒|おこ}らせるような。', 'Det är så irriterande när bussen är sen.', 'バスが{遅|おく}れると、{本当|ほんとう}にいらいらする。',
    ex2=('Han har ett irriterande skratt.', '{彼|かれ}の{笑|わら}い{方|かた}はいらいらする。'),
    expl=('Irriterande säger man om något som gör en lite arg, till exempel ett ljud som inte slutar eller en person som alltid kommer sent. Ordet passar överallt, både med vänner och på jobbet. Det finns också ett mer vardagligt ord med nästan samma betydelse.',
          '「irriterande」は、{止|と}まらない{音|おと}や、いつも{遅|おく}れて{来|く}る{人|ひと}など、{人|ひと}を{少|すこ}し{怒|おこ}らせるものについて{言|い}います。{友|とも}だちとも{職場|しょくば}でも{使|つか}えます。ほぼ{同|おな}じ{意味|いみ}で、もっとくだけた{言葉|ことば}に「störig」があります。')),
  inv=('SO', None, 'Presens particip av irritera, lexikaliserat som adjektiv.')),
a('störig', 'störigt störiga störiga störigare störigast', 'B1',
  s('うっとうしい、うるさい', 'Som stör en och gör en irriterad, till exempel en person eller ett ljud.', '{邪魔|じゃま}になって、いらいらさせる。{人|ひと}や{音|おと}などについて{言|い}う。', 'Musiken är jättestörig.', 'その{音楽|おんがく}、すごくうるさい。', lab='vardagligt', reg=INF,
    note=('Vardagligt, med vänner och familj.', '{友|とも}だちや{家族|かぞく}との{会話|かいわ}で{使|つか}う、くだけた{言|い}い{方|かた}です。'),
    ex2=('Sluta, du är så störig!', 'やめてよ、ほんとうっとうしい！'),
    expl=('Störig kommer från störa och används om sådant som tar ens lugn: ett högt ljud, en kompis som inte slutar fråga. Det är vardagligt och kan låta hårt om en person. Irriterande betyder nästan samma sak men passar också på jobbet.',
          '「störig」は「störa（{邪魔|じゃま}する）」から{来|き}た{言葉|ことば}で、{大|おお}きな{音|おと}や、{質問|しつもん}をやめない{友|とも}だちなど、{落|お}ち{着|つ}きを{奪|うば}うものについて{言|い}います。くだけた{言|い}い{方|かた}で、{人|ひと}に{使|つか}うときつく{聞|き}こえることがあります。「irriterande」はほぼ{同|おな}じ{意味|いみ}で、{職場|しょくば}でも{使|つか}えます。')),
  inv=('SO', None, 'Vard. adjektiv av störa.')),
v('deppa', '1 deppar deppade deppat deppa', 'B1',
  s('{落|お}ち{込|こ}む', 'Vara ledsen och utan energi en tid.', 'しばらくの{間|あいだ}、{悲|かな}しくて{元気|げんき}がない。', 'Han deppar för att han inte kom med i laget.', 'チームに{入|はい}れなかったので、{彼|かれ}は{落|お}ち{込|こ}んでいる。', lab='vardagligt', reg=INF,
    note=('Vardagligt; används inte om allvarlig sjukdom.', 'くだけた{言|い}い{方|かた}で、{重|おも}い{病気|びょうき}については{使|つか}いません。'),
    ex2=('Sluta deppa nu, vi går ut!', 'もう{落|お}ち{込|こ}むのはやめて、{出|で}かけよう！'),
    expl=('Deppa betyder att vara ledsen en stund, ofta för något som gick dåligt. Det är vardagligt och lite lätt i tonen, så man kan säga Sluta deppa! till en kompis. Sur betyder att man är på dåligt humör och lite arg, inte ledsen.',
          '「deppa」は、うまくいかなかったことなどで、しばらく{落|お}ち{込|こ}むことです。くだけた{軽|かる}い{言|い}い{方|かた}なので、{友|とも}だちに「Sluta deppa!（{落|お}ち{込|こ}まないで）」と{言|い}えます。「sur」は{悲|かな}しいのではなく、{機嫌|きげん}が{悪|わる}くて{少|すこ}し{怒|おこ}っていることです。')),
  inv=('SO', None, 'Vard., av depression.')),
x('det suger', 'phrase', 'B1',
  s('{最悪|さいあく}、ついてない', 'Det är riktigt dåligt eller tråkigt.', 'すごく{悪|わる}い、ついていない。', '– Bussen gick innan jag kom. – Det suger!', '「バスに{乗|の}り{遅|おく}れちゃった」「{最悪|さいあく}だね！」', lab='slang', reg=INF,
    note=('Slang. Säg det till vänner, inte till lärare eller på jobbet.', 'スラングです。{友|とも}だちには{言|い}えますが、{先生|せんせい}や{職場|しょくば}では{使|つか}いません。'),
    ex2=('Det suger att det regnar igen.', 'また{雨|あめ}なんて{最悪|さいあく}。'),
    expl=('Det suger kommer från engelskan och säger att något är riktigt dåligt. Man säger det ofta när en kompis berättar om något som gick dåligt. Det är slang och kan låta lite grovt; vad synd eller vad tråkigt är snällare och passar överallt.',
          '「det suger」は{英語|えいご}から{来|き}た{言|い}い{方|かた}で、{何|なに}かがとても{悪|わる}いことを{表|あらわ}します。{友|とも}だちがついていない{話|はなし}をしたときによく{言|い}います。スラングで{少|すこ}し{乱暴|らんぼう}に{聞|き}こえるので、「vad synd」や「vad tråkigt」のほうが{優|やさ}しく、どこでも{使|つか}えます。')),
  inv='SO'),
v('gnälla', '2 gnäller gnällde gnällt gnäll', 'B1',
  s('{文句|もんく}を{言|い}う、ぐちを{言|い}う', 'Klaga på något länge, så att andra blir trötta på det.', '{何|なに}かについて、しつこく{長|なが}い{間|あいだ}{不満|ふまん}を{言|い}う。', 'Sluta gnälla, maten är god!', '{文句|もんく}を{言|い}わないで、おいしいよ！', lab='vardagligt', reg=INF,
    ex2=('Han gnäller alltid över vädret.', '{彼|かれ}はいつも{天気|てんき}のぐちを{言|い}っている。'),
    expl=('Gnälla betyder att klaga mycket, ofta om små saker, så att andra blir trötta på att lyssna. Det är negativt: den som gnäller tycker man är jobbig. Klaga är neutralt och kan vara helt rätt, till exempel i en affär.',
          '「gnälla」は、{小|ちい}さなことについてたくさん{文句|もんく}を{言|い}い、{周|まわ}りの{人|ひと}が{聞|き}き{飽|あ}きてしまうことです。{否定的|ひていてき}な{言葉|ことば}で、gnällする{人|ひと}は「{面倒|めんどう}な{人|ひと}」と{思|おも}われます。「klaga」は{中立的|ちゅうりつてき}で、お{店|みせ}などで{正当|せいとう}に{苦情|くじょう}を{言|い}うときにも{使|つか}います。')),
  inv='SO'),
]
words = ['s.kämpa-på.1', 's.pinsam.1', 's.sur.3', 's.irriterande.1', 's.störig.1', 's.deppa.1', 's.det-suger.1', 's.gnälla.1', 's.hopplös.2', 's.frustrerad.1']
reading = ('En dålig vecka', [
 'Kenji har en dålig vecka. Han har en stor uppgift i skolan, och den går inte alls bra. Han är frustrerad och lite sur på alla.',
 'Grannen spelar hög musik varje kväll. – Det är så störigt! säger han till Karin. Jag kan inte tänka. – Ja, det är verkligen irriterande, säger Karin.',
 'På onsdagen tappar Kenji sin telefon på bussen, och sedan säger han hej till en person som han tror är hans lärare. Men det är någon annan. Det var pinsamt. – Jag är hopplös, säger han. – Det suger, säger Karin. Men du är inte hopplös.',
 '– Sluta deppa nu, säger hon. Det är okej att gnälla lite, men sedan måste vi kämpa på. Ska vi plugga tillsammans i kväll? – Ja, gärna, säger Kenji.',
 'På kvällen arbetar de hemma hos Karin, där ingen spelar hög musik. Uppgiften går mycket bättre.'],
 [ch('q1', 'detail', 'Varför kan Kenji inte tänka på kvällarna?', ['Grannen spelar hög musik', 'Karin pratar hela tiden', 'Han är hungrig', 'Hans telefon ringer'],
     'Grannen spelar hög musik varje kväll.', '{毎晩|まいばん}、{隣|となり}の{人|ひと}が{大|おお}きな{音|おと}で{音楽|おんがく}をかけています。'),
  ch('q2', 'usage', 'Vad menar Karin med ”det suger”?', ['Att det Kenji berättar är riktigt dåligt', 'Att det är roligt', 'Att hon är arg på Kenji', 'Att hon är hungrig'],
     '– Det suger, säger Karin.', '「det suger」は「{最悪|さいあく}だね」という{意味|いみ}で、{同情|どうじょう}を{表|あらわ}しています。'),
  tf('q3', 'inference', 'Karin vill hjälpa Kenji.', True,
     'Ska vi plugga tillsammans i kväll?', 'カリンは{一緒|いっしょ}に{勉強|べんきょう}しようと{誘|さそ}っています。'),
  ch('q4', 'usage', 'Vad vill Karin när hon säger ”sluta deppa”?', ['Att Kenji ska sluta vara ledsen', 'Att Kenji ska sluta prata', 'Att Kenji ska gå hem', 'Att Kenji ska sluta spela musik'],
     '– Sluta deppa nu, säger hon.', '「deppa」は「{落|お}ち{込|こ}む」という{意味|いみ}です。'),
  ch('q5', 'detail', 'Var arbetar de på kvällen?', ['Hemma hos Karin', 'Hemma hos Kenji', 'Hos grannen', 'På bussen'],
     'På kvällen arbetar de hemma hos Karin, där ingen spelar hög musik.', '{二人|ふたり}はカリンの{家|いえ}で{勉強|べんきょう}します。')])
conv = ('En kompis har haft en dålig dag och berättar om den för dig.',
 ['Visa att du förstår, med det suger eller vad synd.', 'Berätta om något som är störigt eller irriterande för dig.', 'Säg något som får din kompis att inte ge upp.', 'Hur säger man ”kämpa på!” på japanska?'])
vplan(text=['s.det-suger.1'], anim=['s.deppa.1', 's.gnälla.1'], symbol=['s.sur.3', 's.irriterande.1', 's.störig.1', 's.hopplös.2'])
kmod('det-suger-och-kampa-pa', '{最悪|さいあく}だね、がんばって',
     'Lär dig prata om det som går dåligt eller stör dig, och stötta en kompis som har det tungt.',
     'うまくいかないことやいらいらすることについて{話|はな}し、つらい{思|おも}いをしている{友|とも}だちを{励|はげ}ます{言|い}い{方|かた}を{学|まな}びます。',
     'B1', words, reading, conv, E)
