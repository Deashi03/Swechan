import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v2 import *

fix('s.installera.1', defSv='Lägga in ett datorprogram eller en app i en dator eller en mobil, så att man kan använda det.',
    defJa='{使|つか}えるように、パソコンやスマホにプログラムやアプリを{入|い}れる。',
    examples=[{'sv': 'Hon installerade ett nytt datorprogram för skolan.', 'ja': '{彼女|かのじょ}は{学校|がっこう}のために{新|あたら}しいプログラムを{入|い}れました。'}],
    frame={'subject': 'Hon', 'complement': 'appen'})
fix('s.systemkrav.1', defSv='Det som en dator måste ha för att ett datorprogram ska fungera, till exempel tillräckligt med minne.',
    explanation={'sv': 'På sidan där man köper ett spel eller ett datorprogram står det till exempel hur mycket minne och plats datorn behöver och vilka andra datorprogram som krävs. Man säger att datorn uppfyller systemkraven. Ofta finns det både minsta krav och krav för att allt ska fungera riktigt bra. Om datorn inte uppfyller dem fungerar spelet dåligt eller inte alls.',
                 'ja': 'ゲームやプログラムの{販売|はんばい}ページには、たとえばパソコンに{必要|ひつよう}なメモリーや{空|あ}き{容量|ようりょう}、ほかに{必要|ひつよう}なプログラムが{書|か}いてあります。「datorn uppfyller systemkraven（パソコンが{動作環境|どうさかんきょう}を{満|み}たす）」と{言|い}います。{最低|さいてい}{条件|じょうけん}と、{快適|かいてき}に{動|うご}くための{条件|じょうけん}の{両方|りょうほう}があることもよくあります。{満|み}たしていないと、ゲームはうまく{動|うご}かないか、まったく{動|うご}きません。'})
fix('s.testversion.1', defSv='Ett datorprogram eller en app som man får prova gratis en kort tid, innan man bestämmer sig för att köpa det.',
    defJa='{買|か}うかどうか{決|き}める{前|まえ}に、{短|みじか}い{間|あいだ}{無料|むりょう}で{試|ため}せるプログラムやアプリ。',
    explanation={'sv': 'En testversion låter en pröva datorprogrammet eller appen innan man betalar. När tiden är slut slutar den fungera, eller så kan man bara använda några av funktionerna.',
                 'ja': '{試用版|しようばん}を{使|つか}うと、お{金|かね}を{払|はら}う{前|まえ}にプログラムやアプリを{試|ため}せます。{期間|きかん}が{終|お}わると{使|つか}えなくなるか、{一部|いちぶ}の{機能|きのう}しか{使|つか}えなくなります。'})
fix('s.avinstallera.1', defSv='Ta bort ett datorprogram eller en app som man har installerat på en dator eller en mobil.',
    defJa='パソコンやスマホに{入|い}れたプログラムやアプリを{取|と}り{除|のぞ}く。')
fix('s.operativsystem.1', defSv='Det viktigaste datorprogrammet i en dator eller en mobil. Det styr allt annat och gör att andra datorprogram och appar kan fungera.',
    defJa='パソコンやスマホでいちばん{大切|たいせつ}なプログラム。ほかのすべてを{管理|かんり}し、ほかのプログラムやアプリが{動|うご}けるようにする。',
    explanation={'sv': 'När man sätter på datorn är det operativsystemet som startar först: det visar skrivbordet och fönstren, håller ordning på filerna och får skärmen, tangentbordet och skrivaren att fungera. Det får nya versioner och uppdateringar ofta, och i vardagen säger många bara systemet. Ett vanligt datorprogram, till exempel en app, gör en enda sak, men operativsystemet styr hela datorn.',
                 'ja': 'パソコンの{電源|でんげん}を{入|い}れると、{最初|さいしょ}に{起動|きどう}するのがOSです。デスクトップやウィンドウを{表示|ひょうじ}し、ファイルを{整理|せいり}し、{画面|がめん}やキーボード、プリンターを{動|うご}かします。{新|あたら}しいバージョンやアップデートがよく{出|で}て、ふだんは{単|たん}に「systemet（システム）」と{言|い}う{人|ひと}も{多|おお}いです。アプリのようなふつうのプログラムは{一|ひと}つのことをしますが、OSはパソコン{全体|ぜんたい}を{管理|かんり}します。'})

reading = ('Ett nytt datorprogram för kursen', [
 'Hiroshi går en kurs i bokföring, och läraren säger att alla behöver ett speciellt datorprogram. Det finns ingen app för mobilen, så Hiroshi måste installera datorprogrammet på sin dator.',
 'Först läser han om systemkraven på företagets sida på nätet. Datorn måste ha det senaste operativsystemet. Hiroshis dator är fem år gammal, så han gör en uppdatering först. Sedan laddar han ner en testversion som är gratis i trettio dagar.',
 'När han installerar datorprogrammet kommer en ruta med villkor. Hiroshi kryssar i rutan för att godkänna villkoren. Datorprogrammet gör också en genväg på skrivbordet. Efteråt måste han starta om datorn.',
 'Den första kvällen skriver Hiroshi in en lång lista med siffror. Sedan raderar han hela listan av misstag. Som tur är kan han ångra det, och listan kommer tillbaka.',
 'Efter en månad slutar testversionen att fungera. Hiroshi kan köpa hela datorprogrammet, men då måste han betala varje månad. Han bestämmer sig för att betala, eftersom kursen är viktig för honom.',
 'Sedan öppnar han appbutiken i mobilen och letar efter appar som han inte använder längre. Han avinstallerar fyra gamla spel. Nu har mobilen mer plats.',
 ], [
  ch('q1', 'detail', 'Varför installerar Hiroshi datorprogrammet på datorn?', ['Det finns ingen app för mobilen.', 'Datorn är helt ny.', 'Läraren har redan betalat.', 'Datorprogrammet finns bara i appbutiken.'],
     'Det finns ingen app för mobilen, så Hiroshi måste installera datorprogrammet på sin dator.', 'スマホ{用|よう}のアプリがないので、パソコンにプログラムをインストールしなければなりません。'),
  ch('q2', 'detail', 'Vad gör Hiroshi innan han laddar ner testversionen?', ['Han gör en uppdatering av datorn.', 'Han köper en ny dator.', 'Han avinstallerar gamla spel.', 'Han betalar för datorprogrammet.'],
     'Hiroshis dator är fem år gammal, så han gör en uppdatering först.', 'パソコンが5{年|ねん}{前|まえ}のものなので、まずアップデートをします。'),
  ch('q3', 'usage', 'Hur får Hiroshi tillbaka listan med siffror?', ['Han ångrar det han gjorde.', 'Han startar om datorn.', 'Han skriver in allt en gång till.', 'Han ringer till företaget.'],
     'Som tur är kan han ångra det, och listan kommer tillbaka.', '{操作|そうさ}を{取|と}り{消|け}すことができたので、リストが{戻|もど}ってきます。'),
  tf('q4', 'detail', 'Testversionen är gratis i trettio dagar.', True,
     'Sedan laddar han ner en testversion som är gratis i trettio dagar.', '{試用版|しようばん}は30{日間|にちかん}{無料|むりょう}です。'),
  tf('q5', 'inference', 'Hiroshi slutar använda datorprogrammet när testversionen slutar fungera.', False,
     'Han bestämmer sig för att betala, eftersom kursen är viktig för honom.', 'コースが{大切|たいせつ}なので、ヒロシはお{金|かね}を{払|はら}って{使|つか}い{続|つづ}けることにします。'),
 ])
conv = ('Ni pratar om appar och datorprogram som ni installerar och tar bort.',
 ['Vilka appar har du installerat den senaste tiden?', 'Brukar du prova en testversion innan du köper något?',
  'Hur ofta gör du uppdateringar på mobilen och datorn?', 'Vilka appar skulle du kunna avinstallera i dag?'])
v2(65, 'installera-program', 'Installera program', 'プログラムのインストール',
   'Lär dig berätta hur du installerar, uppdaterar och tar bort datorprogram och appar och förstå vad som står i rutorna på skärmen.',
   'プログラムやアプリをインストールしたり、アップデートしたり、{削除|さくじょ}したりする{方法|ほうほう}を{話|はな}し、{画面|がめん}に{出|で}る{表示|ひょうじ}がわかるようになります。',
   'B1', reading, conv, tags=['teknik', 'datorer'])
