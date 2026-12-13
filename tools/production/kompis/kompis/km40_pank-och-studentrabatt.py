import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from km import *

# moved senses: rewritten so that they pass the vocabulary check of this module
set_sense('s.studielån.1', usageNote={'sv': 'Studielån är den del av studiemedel som man lånar. Studiebidrag behöver man inte betala tillbaka. CSN skickar ett brev om hur mycket man ska betala.', 'ja': 'studielån は studiemedel のうち{借|か}りる{部分|ぶぶん}です。studiebidrag は{返|かえ}す{必要|ひつよう}がありません。いくら{返|かえ}すかは CSN が{手紙|てがみ}で{知|し}らせてくれます。'},
  explanation={'sv': 'Studielån är den största delen av studiemedel. Lånet kostar bara lite extra, och man börjar betala tillbaka först när man har slutat studera. Många svenskar betalar på sitt studielån i 25 år.', 'ja': '{学資|がくし}ローンは{学資援助|がくしえんじょ}の{大部分|だいぶぶん}です。{利子|りし}はわずかで、{勉強|べんきょう}を{終|お}えてから{返済|へんさい}が{始|はじ}まります。{多|おお}くのスウェーデン{人|じん}は25{年|ねん}かけて{学資|がくし}ローンを{返|かえ}します。'})
set_sense('s.studiebidrag.1', defSv='Den del av studiemedel som man inte behöver betala tillbaka.',
  explanation={'sv': 'Studiebidrag är pengar som man får när man studerar och som man får behålla. För vuxna är det en del av studiemedel. Elever på gymnasiet får också ett studiebidrag varje månad, men det är något annat och mycket mindre.', 'ja': '「studiebidrag」は、{勉強|べんきょう}している{間|あいだ}にもらえて、{返|かえ}さなくてよいお{金|かね}です。{大人|おとな}の{場合|ばあい}は{学資援助|がくしえんじょ}（studiemedel）の{一部|いちぶ}です。{高校生|こうこうせい}も{毎月|まいつき}「studiebidrag」をもらいますが、それは{別|べつ}のもので、{金額|きんがく}もずっと{少|すく}ないです。'})
set_sense('s.snål.1', defSv='Om mat på en tallrik: lite. Om personer: som inte vill ge eller betala.', defJa='{料理|りょうり}の{量|りょう}について：{少|すく}ない。{人|ひと}について：{与|あた}えたり{払|はら}ったりしたがらない。',
  explanation={'sv': 'En snål person vill inte ge bort något och betalar inte gärna. Man kan också vara snål med något, till exempel med såsen: då ger man bara lite. Den som är snål sparar ofta, men snål låter mer negativt än att spara.', 'ja': '「snål」な{人|ひと}は、{何|なに}もあげたがらず、お{金|かね}を{払|はら}うのもいやがります。「snål med såsen（ソースをけちる）」のように、{何|なに}かを{少|すこ}ししか{出|だ}さないときにも{使|つか}います。「snål」な{人|ひと}は{節約|せつやく}することが{多|おお}いですが、「spara（{節約|せつやく}する）」よりも{否定的|ひていてき}に{聞|き}こえます。'})

E = [
n('extrajobb', 'ett extrajobbet extrajobb extrajobben', 'A2',
  s('アルバイト', 'Ett jobb som man har några timmar i veckan, vid sidan av studierna eller ett annat jobb.',
    '{勉強|べんきょう}やほかの{仕事|しごと}のかたわら、{週|しゅう}に{何時間|なんじかん}かする{仕事|しごと}。',
    'Hon har ett extrajobb i en affär på helgerna.', '{彼女|かのじょ}は{週末|しゅうまつ}に{店|みせ}でアルバイトをしています。',
    tags=['studier', 'arbete'],
    expl=('Ett extrajobb har man under terminen, ofta på kvällar och helger. Ett sommarjobb har man bara på sommaren, när man inte studerar.',
          '「extrajobb」は{学期中|がっきちゅう}に、たいてい{夜|よる}や{週末|しゅうまつ}にする{仕事|しごと}です。「sommarjobb」は{勉強|べんきょう}のない{夏|なつ}の{間|あいだ}だけの{仕事|しごと}です。')),
  inv='SO'),
a('knaper', 'knapert knapra knapra', 'B2',
  s('（お{金|かね}が）ぎりぎりの、{乏|とぼ}しい', 'Om pengar, mat eller tid: som det finns för lite av.', 'お{金|かね}、{食|た}べ{物|もの}、{時間|じかん}などが{少|すく}なすぎる。',
    'Det är lite knapert med pengar den här månaden.', '{今月|こんげつ}はちょっとお{金|かね}がぎりぎりです。',
    reg='informal', lab='vardagligt', coll=['det är knapert med pengar', 'ha det knapert', 'knapra tider'], tags=['ekonomi', 'vardag'],
    expl=('Knaper hörs mest i formen knapert: det är knapert, vi har det knapert. Den som har det knapert har lite pengar men klarar sig. Den som är pank har inga pengar alls kvar.',
          '「knaper」はおもに「knapert」の{形|かたち}で{使|つか}います：「det är knapert（ぎりぎりだ）」「vi har det knapert（{生活|せいかつ}が{苦|くる}しい）」。「knapert」な{人|ひと}はお{金|かね}が{少|すく}ないながらもなんとかやっています。「pank」な{人|ひと}はお{金|かね}がまったく{残|のこ}っていません。'),
    note=('Vardagligt, men passar också när man pratar med äldre eller på jobbet.', 'くだけた{言葉|ことば}ですが、{年上|としうえ}の{人|ひと}や{職場|しょくば}でも{使|つか}えます。'),
    ex2=('Efter flytten hade vi det knapert ett tag.', '{引|ひ}っ{越|こ}しのあと、しばらく{生活|せいかつ}が{苦|くる}しかったです。')),
  inv='SO'),
]

words = ['s.CSN.1', 's.studielån.1', 's.studiebidrag.1', 's.studentrabatt.1', 's.pank.1', 's.sommarjobb.1', 's.extrajobb.1', 's.snål.1', 's.knaper.1', 's.ha-råd.1']
reading = ('Fem dagar kvar', [
  'Det är den tjugonde, och Jonas är pank igen. CSN betalar ut pengarna först den tjugofemte, och hyran har redan tagit det mesta.',
  '– Det är knapert just nu, säger han till Kenji. Jag har inte ens råd med en pizza. Kenji skrattar. – Du har ju ett extrajobb i en affär? – Bara två kvällar i veckan. Det räcker inte.',
  'Jonas får både studiebidrag och studielån. Bidraget får han behålla, men lånet måste han betala tillbaka när han har slutat plugga. – Därför tar jag bara lite lån och jobbar i stället, säger han.',
  'Kenji är utbytesstudent och får inga pengar från CSN. Han har sparat pengar från ett sommarjobb i Japan och är snål med allt. Han visar alltid sitt studentkort och får studentrabatt på bussen, på bio och i affären. – Fem dagar kvar, säger han. Men jag har råd att bjuda på pizza i kväll.'],
  [ch('q1', 'detail', 'När betalar CSN ut pengarna?', ['Den tjugofemte', 'Den tjugonde', 'Den första', 'Om två veckor'],
      'CSN betalar ut pengarna först den tjugofemte, och hyran har redan tagit det mesta.', 'CSNのお{金|かね}は25{日|にち}に{支払|しはら}われます。'),
   ch('q2', 'usage', 'Vad menar Jonas med att det är knapert?', ['Han har för lite pengar', 'Han har för mycket att göra', 'Han är hungrig', 'Han har inget jobb'],
      'Det är knapert just nu, säger han till Kenji.', 'お{金|かね}が{足|た}りないという{意味|いみ}です。'),
   ch('q3', 'detail', 'Vad måste Jonas betala tillbaka?', ['Lånet', 'Bidraget', 'Hyran', 'Pizzan'],
      'Bidraget får han behålla, men lånet måste han betala tillbaka när han har slutat plugga.', 'ローンは{返|かえ}さなければなりません。'),
   tf('q4', 'inference', 'Kenji får pengar från CSN.', False,
      'Kenji är utbytesstudent och får inga pengar från CSN.', 'ケンジは{交換留学生|こうかんりゅうがくせい}なので、CSNからお{金|かね}をもらえません。'),
   ch('q5', 'usage', 'Varför visar Kenji alltid sitt studentkort?', ['För att betala mindre', 'För att komma in på universitetet', 'För att få pengar från CSN', 'För att få ett extrajobb'],
      'Han visar alltid sitt studentkort och får studentrabatt på bussen, på bio och i affären.', '{学割|がくわり}で{安|やす}くなるからです。')])
conv = ('Ni pratar om pengar och hur man klarar sig som student.',
  ['Hur får studenter i Japan pengar till hyra och mat?', 'Har du haft ett extrajobb eller ett sommarjobb? Vad gjorde du?', 'Var får du studentrabatt, och vad sparar du mest på?', 'Vad gör du när det är knapert i slutet av månaden?'])
kmod('pank-och-studentrabatt', '{金欠|きんけつ}と{学割|がくわり}',
  'Hur man pratar om pengar som student i Sverige: varifrån pengarna kommer, att jobba vid sidan av studierna, att spara och vad man säger när pengarna är slut.',
  'スウェーデンの{学生|がくせい}としてお{金|かね}について{話|はな}せるようになります。お{金|かね}をどこから{得|え}るか、{勉強|べんきょう}しながら{働|はたら}くこと、{節約|せつやく}すること、お{金|かね}がなくなったときの{言|い}い{方|かた}です。',
  'B1', words, reading, conv, E,
  factSources=[('CSN betalar ut studiemedel en gång i månaden, omkring den 25:e.', 'CSN, utbetalningsdagar för studiemedel', 'årligen'),
               ('Utbytesstudenter får i regel inte studiemedel från CSN.', 'CSN, studiemedel för utländska medborgare', 'årligen')])
