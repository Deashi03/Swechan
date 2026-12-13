import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from gk import *
fix('s.fabriksinställning.1', defSv='De inställningar som en maskin eller en mobil har när den är ny.',
    defJa='{機械|きかい}やスマホが{新品|しんぴん}のときの{設定|せってい}。',
    examples=[{'sv': 'Prova att ställa tillbaka routern till fabriksinställningarna.', 'ja': 'ルーターを{工場出荷時|こうじょうしゅっかじ}の{設定|せってい}に{戻|もど}してみてください。'},
              {'sv': 'När jag ställde tillbaka mobilen till fabriksinställningarna var alla mina appar borta.', 'ja': 'スマホを{初期設定|しょきせってい}に{戻|もど}したら、アプリがすべて{消|き}えていました。'}],
    explanation={
    'sv': 'Om routern har fungerat dåligt länge kan kundtjänst be dig trycka på en liten knapp i ett hål med en nål: då går den tillbaka till fabriksinställningarna. Allt du har ändrat försvinner, till exempel ett eget lösenord eller ett eget namn på nätverket. Att starta om är något annat; då stängs routern bara av och sätts på igen, och inställningarna finns kvar.',
    'ja': 'ルーターの{調子|ちょうし}が{長|なが}く{悪|わる}いと、カスタマーサービスから、{小|ちい}さな{穴|あな}の{中|なか}のボタンを{針|はり}などで{押|お}すように{言|い}われることがあります。そうすると{工場出荷時|こうじょうしゅっかじ}の{設定|せってい}に{戻|もど}ります。{自分|じぶん}で{設定|せってい}したパスワードやネットワーク{名|めい}など、{変更|へんこう}したものはすべて{消|き}えます。「starta om（{再起動|さいきどう}する）」は{別|べつ}のことで、ルーターの{電源|でんげん}を{切|き}ってまた{入|い}れるだけなので、{設定|せってい}は{残|のこ}ります。'})
fix('s.tekniker.2', defSv='En person som är mycket duktig på tekniken i en sport, till exempel i fotboll.',
    examples=[{'sv': 'Han är en duktig tekniker med bollen.', 'ja': '{彼|かれ}はボールさばきのうまいテクニシャンです。'}])
fix('s.standardlösenord.1', defSv='Det lösenord som en router eller en annan maskin har när man köper den.',
    defJa='ルーターなどの{機械|きかい}を{買|か}ったときに、はじめから{設定|せってい}されているパスワード。',
    examples=[{'sv': 'Byt routerns standardlösenord direkt.', 'ja': 'ルーターの{初期|しょき}パスワードはすぐに{変|か}えてください。'},
              {'sv': 'Många behåller standardlösenordet på sin kamera.', 'ja': 'カメラの{初期|しょき}パスワードをそのまま{使|つか}っている{人|ひと}がたくさんいます。'}],
    explanation={
    'sv': 'Under en ny router sitter ofta en lapp med nätverkets namn och ett standardlösenord från fabriken. Vissa standardlösenord är lätta att gissa eller finns listade på nätet, och därför ska man byta till ett eget lösenord direkt. Ett eget lösenord väljer man själv; ett standardlösenord har routern redan när den kommer.',
    'ja': '{新|あたら}しいルーターの{底|そこ}には、ネットワーク{名|めい}と{工場|こうじょう}で{設定|せってい}された{初期|しょき}パスワードを{書|か}いたシールがよく{貼|は}ってあります。{推測|すいそく}しやすいものや、ネットで{一覧|いちらん}になっているものもあるので、すぐに{自分|じぶん}のパスワードに{変|か}えるべきです。{自分|じぶん}のパスワードは{自分|じぶん}で{選|えら}ぶもので、{初期|しょき}パスワードはルーターに{最初|さいしょ}からついているものです。'})
fix('s.obehörig.1', examples=[
    {'sv': 'Obehöriga får inte gå in i rummet.', 'ja': '{関係者以外|かんけいしゃいがい}はその{部屋|へや}に{入|はい}れません。'},
    {'sv': 'Uppgifterna får inte hamna hos obehöriga.', 'ja': 'その{情報|じょうほう}が{権限|けんげん}のない{人|ひと}の{手|て}に{渡|わた}ってはいけません。'}],
    explanation={
    'sv': 'Obehörig används ofta på skyltar vid dörrar där bara de som arbetar där får gå in. När man arbetar med hemliga uppgifter betyder det att uppgifterna inte får komma till obehöriga, alltså till personer som inte behöver dem i sitt arbete. Ordet utan o- betyder att man har rätt att göra något.',
    'ja': '「obehörig」は、「{関係者以外立|かんけいしゃいがいた}ち{入|い}り{禁止|きんし}」のドアの{表示|ひょうじ}でよく{使|つか}います。{秘密|ひみつ}の{情報|じょうほう}を{扱|あつか}う{仕事|しごと}では、{仕事|しごと}で{情報|じょうほう}を{必要|ひつよう}としない{人|ひと}、つまり{権限|けんげん}のない{人|ひと}に{情報|じょうほう}が{渡|わた}ってはならない、という{意味|いみ}で{使|つか}います。「o-」のない{形|かたち}は、{何|なに}かをする{権利|けんり}がある、という{意味|いみ}です。'})
fix('s.hackare.1', explanation={
    'sv': 'En hackare är en person som är mycket bra på datorer och kan ta sig in i system som hon eller han inte får vara i. Vissa hackare gör skada eller tar pengar och information. Andra arbetar i stället åt företag och letar efter fel, så att hålen kan lagas innan någon annan hittar dem.',
    'ja': '「hackare」は、コンピューターがとても{得意|とくい}で、{入|はい}ってはいけないシステムに{入|はい}り{込|こ}める{人|ひと}です。{害|がい}を{与|あた}えたり、お{金|かね}や{情報|じょうほう}を{奪|うば}ったりする{人|ひと}もいます。{一方|いっぽう}で、{企業|きぎょう}のために{弱点|じゃくてん}を{探|さが}し、ほかの{人|ひと}に{見|み}つけられる{前|まえ}に{直|なお}せるようにする{人|ひと}もいます。'})
fix('s.dataintrång.1', explanation={
    'sv': 'Dataintrång betyder att någon utan lov går in i en dator, ett nätverk eller ett konto som tillhör någon annan. Det är ett brott enligt lag, även om man inte förstör något utan bara tittar. Många dataintrång börjar med att någon får tag på ett lösenord till ett konto.',
    'ja': '「dataintrång」は、{許可|きょか}なく{他人|たにん}のコンピューター、ネットワーク、アカウントに{入|はい}ることです。{何|なに}も{壊|こわ}さずに{見|み}るだけでも、{法律|ほうりつ}で{罰|ばっ}せられる{犯罪|はんざい}です。{多|おお}くの{不正|ふせい}アクセスは、{誰|だれ}かがパスワードを{手|て}に{入|い}れることから{始|はじ}まります。'})
fix('s.brandvägg.1', examples=[{'sv': 'Brandväggen stoppade den farliga trafiken.', 'ja': 'ファイアウォールが{危険|きけん}な{通信|つうしん}を{止|と}めました。'}],
    explanation={
    'sv': 'En brandvägg är ett skydd som sitter mellan din dator och internet. Den släpper igenom det som är tryggt och stoppar det som ser farligt ut, ungefär som en person som står vid en dörr och kontrollerar vem som får gå in. Ordet kommer från en riktig vägg som ska stoppa en brand.',
    'ja': '「brandvägg」は、コンピューターとインターネットの{間|あいだ}にある{防御|ぼうぎょ}です。{安全|あんぜん}なものは{通|とお}し、{危険|きけん}そうなものは{止|と}めます。ドアの{前|まえ}に{立|た}って、{誰|だれ}が{入|はい}ってよいかを{確|たし}かめる{人|ひと}のようなものです。{言葉|ことば}は、{火事|かじ}が{広|ひろ}がるのを{防|ふせ}ぐ{本物|ほんもの}の{壁|かべ}から{来|き}ています。'})

reading = ('Teknikern kommer hem', [
 'Alis internet har varit långsamt i flera veckor. Han ringer kundtjänst och får ett ärendenummer, så att han kan följa sitt ärende. Två dagar senare kommer en tekniker hem till honom.',
 'Teknikern ställer tillbaka routern till fabriksinställningarna. Sedan frågar hon om Ali har bytt lösenordet. Det har han inte. Han använder fortfarande standardlösenordet som står på lappen under routern. – Det är farligt, säger teknikern. Sådana lösenord kan vara lätta att gissa, och då kan obehöriga komma in i ditt nätverk.',
 'En hackare som kommer in i nätverket kan se allt som ligger på det. Det gäller också Alis övervakningskamera vid dörren. Att ta sig in i någon annans dator eller nätverk utan lov kallas dataintrång, och det är ett brott. Kameran har också ett eget standardlösenord, och Ali byter det samma kväll.',
 'Teknikern visar också att routern har en brandvägg. Den stoppar trafik från internet som ser farlig ut. Ali ska se till att den alltid är på.',
 'Till sist gör de ett gästnätverk. När Alis kompisar kommer på besök kan de använda internet, men de kommer inte åt hans dator eller kameran.'],
 [ch('q1', 'detail', 'Vad får Ali när han ringer kundtjänst?', ['Ett ärendenummer', 'Ett nytt lösenord', 'En ny router', 'En övervakningskamera'],
     'Han ringer kundtjänst och får ett ärendenummer, så att han kan följa sitt ärende.', 'カスタマーサービスに{電話|でんわ}すると、{問|と}い{合|あ}わせ{番号|ばんごう}がもらえます。'),
  tf('q2', 'detail', 'Ali har bytt routerns lösenord.', False,
     'Han använder fortfarande standardlösenordet som står på lappen under routern.', 'アリはまだ、ルーターの{下|した}のシールに{書|か}かれた{初期|しょき}パスワードを{使|つか}っています。'),
  ch('q3', 'usage', 'Vilket ord passar? ”Mina gäster får använda … så att de inte kommer åt min dator.”', ['gästnätverket', 'brandväggen', 'ärendenumret', 'standardlösenordet'],
     'När Alis kompisar kommer på besök kan de använda internet, men de kommer inte åt hans dator eller kameran.', 'ゲストネットワークを{使|つか}えば、{友達|ともだち}はインターネットは{使|つか}えますが、アリのパソコンには{入|はい}れません。'),
  tf('q4', 'inference', 'En hackare som kommer in i nätverket kan kanske se bilder från Alis kamera.', True,
     'Det gäller också Alis övervakningskamera vid dörren.', 'ネットワークに{入|はい}ったハッカーは、{監視|かんし}カメラの{映像|えいぞう}も{見|み}られるかもしれません。'),
  ch('q5', 'inference', 'Varför är det farligt att behålla ett standardlösenord?', ['Det kan vara lätt att gissa', 'Det gör internet långsamt', 'Det stänger av brandväggen', 'Det tar bort gästnätverket'],
     'Sådana lösenord kan vara lätta att gissa, och då kan obehöriga komma in i ditt nätverk.', '{初期|しょき}パスワードは{推測|すいそく}されやすく、{権限|けんげん}のない{人|ひと}がネットワークに{入|はい}れてしまうおそれがあります。')])
conv = ('Ni pratar om internet och säkerhet hemma.',
 ['Har du bytt lösenordet till din router? Varför eller varför inte?', 'Har du ett gästnätverk hemma? Vem använder det?',
  'Vad tycker du om övervakningskameror i hem och i affärer?', 'Har du ringt kundtjänst om ett problem med internet? Hur gick det?'])
gk(222, 'hemnatverkets-sakerhet', 'Hemnätverkets säkerhet', '{家庭|かてい}のネットワークの{安全|あんぜん}',
   'Lär dig förklara hur man skyddar nätverket hemma mot obehöriga och vad man gör när man får hjälp av kundtjänst.',
   '{家|いえ}のネットワークを{権限|けんげん}のない{人|ひと}からどう{守|まも}るか、そしてカスタマーサービスに{助|たす}けてもらうときにどうするかを{説明|せつめい}できるようになります。',
   'B1', reading, conv, tags=['nätverk', 'säkerhet', 'teknik'])
