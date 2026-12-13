import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from gk import *
fix('s.lumen.1', explanation={
    'sv': 'Förr valde man lampa efter watt, men watt visar bara hur mycket el lampan använder. När man köper LED-lampor ska man i stället titta på lumen: ju fler lumen, desto mer ljus. På lådan står både lumen och watt. Ordet används nästan alltid med en siffra framför.',
    'ja': '{昔|むかし}はワット{数|すう}で{電球|でんきゅう}を{選|えら}んでいましたが、ワットは{電球|でんきゅう}が{使|つか}う{電気|でんき}の{量|りょう}を{示|しめ}すだけです。LED{電球|でんきゅう}を{買|か}うときは、ルーメンを{見|み}ます。ルーメンが{多|おお}いほど{明|あか}るくなります。{箱|はこ}にはルーメンとワットの{両方|りょうほう}が{書|か}いてあります。この{言葉|ことば}はほとんどいつも{前|まえ}に{数字|すうじ}をつけて{使|つか}います。'})
fix('s.dimbar.1', defSv='Om en lampa är dimbar, kan man göra ljuset svagare och starkare med ett reglage.',
    defJa='ランプの{明|あか}るさを、つまみなどで{弱|よわ}くしたり{強|つよ}くしたりできる。',
    examples=[{'sv': 'Köp en dimbar LED-lampa om du har ett reglage för ljuset.', 'ja': '{明|あか}るさを{変|か}えるつまみがあるなら、{調光|ちょうこう}できるLED{電球|でんきゅう}を{買|か}ってください。'},
              {'sv': 'Lampan i sovrummet är inte dimbar, så den flimrar.', 'ja': '{寝室|しんしつ}の{電球|でんきゅう}は{調光|ちょうこう}{対応|たいおう}ではないので、ちらつきます。'}],
    explanation={
    'sv': 'Alla LED-lampor går inte att dimma. Om man sätter en vanlig LED-lampa i en lampa med ett sådant reglage, kan den flimra, surra eller gå sönder. Därför står det på lådan om lampan är dimbar. Gamla glödlampor gick alltid att dimma.',
    'ja': 'すべてのLED{電球|でんきゅう}が{調光|ちょうこう}できるわけではありません。{普通|ふつう}のLED{電球|でんきゅう}を{調光|ちょうこう}つまみ{付|つ}きの{照明|しょうめい}に{付|つ}けると、ちらついたり、ジーという{音|おと}がしたり、{壊|こわ}れたりすることがあります。そのため、{箱|はこ}には{調光|ちょうこう}できるかどうかが{書|か}いてあります。{昔|むかし}の{白熱電球|はくねつでんきゅう}はいつも{調光|ちょうこう}できました。'})
fix('s.varmvit.1', defSv='Om ljus är varmvitt, är det lite gult och mjukt, som från en glödlampa eller ett levande ljus.',
    explanation={
    'sv': 'Varmvitt ljus är lite gult och känns mysigt, och det är vanligt i svenska hem. Kallvitt ljus är lite blått och vanligt på kontor och i badrum. På lådan står ofta ett tal för ljusets färg: ju lägre tal, desto varmare ljus.',
    'ja': '{電球色|でんきゅういろ}の{光|ひかり}は{黄色|きいろ}っぽく、くつろいだ{感|かん}じがして、スウェーデンの{家|いえ}でよく{使|つか}われます。{昼白色|ちゅうはくしょく}や{昼光色|ちゅうこうしょく}のような{青白|あおじろ}い{光|ひかり}（kallvitt）は、オフィスや{浴室|よくしつ}によく{使|つか}われます。{箱|はこ}には{光|ひかり}の{色|いろ}を{表|あらわ}す{数字|すうじ}が{書|か}かれていることが{多|おお}く、{数字|すうじ}が{低|ひく}いほど{暖|あたた}かい{色|いろ}になります。'})
fix('s.transistor.1', defSv='En liten del av halvledare som kan förstärka en signal eller fungera som en brytare utan delar som rör sig.',
    defJa='{半導体|はんどうたい}でできた{小|ちい}さな{部品|ぶひん}。{信号|しんごう}を{増幅|ぞうふく}したり、{動|うご}く{部分|ぶぶん}のないスイッチとして{働|はたら}いたりする。',
    examples=[{'sv': 'En modern dator innehåller mer än tusen miljoner transistorer.', 'ja': '{最新|さいしん}のコンピューターには、10{億|おく}を{超|こ}えるトランジスタが{入|はい}っています。'},
              {'sv': 'För varje år får det plats fler transistorer i en dator.', 'ja': '{年|とし}を{追|お}うごとに、コンピューターにより{多|おお}くのトランジスタが{入|はい}るようになっています。'}],
    explanation={
    'sv': 'En transistor har tre ben. En liten ström på det ena benet styr en mycket större ström genom de två andra. Därför kan den förstärka ljudet i en radio eller slå av och på strömmen väldigt många gånger i sekunden i en dator. En diod släpper bara igenom ström åt ett håll, men en transistor kan man styra.',
    'ja': 'トランジスタには{足|あし}が{三本|さんぼん}あります。{一本|いっぽん}の{足|あし}に{流|なが}れる{小|ちい}さな{電流|でんりゅう}が、{残|のこ}りの{二本|にほん}を{通|とお}るずっと{大|おお}きな{電流|でんりゅう}を{制御|せいぎょ}します。そのため、ラジオの{音|おと}を{増幅|ぞうふく}したり、コンピューターの{中|なか}で{一秒|いちびょう}に{非常|ひじょう}に{多|おお}くの{回数|かいすう}、{電流|でんりゅう}を{入|い}れたり{切|き}ったりできます。ダイオードは{電流|でんりゅう}を{一方向|いちほうこう}に{通|とお}すだけですが、トランジスタは{制御|せいぎょ}することができます。'})
fix('s.elektronik.1', defSv='Teknik med små delar som styr elektrisk ström, och saker som bygger på den, till exempel mobiler och datorer.')
fix('s.strömbrytare.1', defSv='En knapp på väggen som man sätter på och stänger av lampan med.')
fix('s.mikrochip.1', defSv='En liten platta av kisel med väldigt många transistorer och andra små delar.')

reading = ('Lampor med elektronik', [
 'Karin ska köpa nya lampor till sin lägenhet. Förr valde man lampa efter watt, men watt visar bara hur mycket el lampan använder. Nu tittar Karin i stället på lumen, som visar hur mycket ljus lampan ger. I vardagsrummet vill hon ha varmvitt ljus, som är lite gult och mjukt. Där har hon också ett reglage för ljuset, så hon måste köpa en lampa som är dimbar.',
 'Hon köper också en ljusslinga till fönstret. Den har ett läge där de små lamporna blinkar. Både ljusslingan och den dimbara lampan innehåller elektronik. Inne i dem sitter ett litet mikrochip som styr strömmen.',
 'Ett mikrochip är en liten platta av kisel med väldigt många transistorer. En transistor är en liten del av halvledare. En liten ström till transistorn styr en större ström genom den. På så sätt fungerar den som en strömbrytare, men utan delar som rör sig. Den kan därför slå av och på strömmen mycket snabbare än ett relä, som klickar.',
 'I en dator finns en processor, den del som räknar och styr allt som datorn gör. En modern processor har mer än tusen miljoner transistorer. Ljusslingan behöver bara några få. Men tanken är densamma: små strömmar styr stora.'],
 [ch('q1', 'detail', 'Vad visar lumen?', ['Hur mycket ljus en lampa ger', 'Hur mycket el en lampa använder', 'Hur varmt ljuset är', 'Hur länge lampan håller'],
     'Nu tittar Karin i stället på lumen, som visar hur mycket ljus lampan ger.', 'ルーメンは、ランプがどれだけ{明|あか}るいかを{表|あらわ}します。'),
  tf('q2', 'detail', 'En transistor har delar som rör sig.', False,
     'På så sätt fungerar den som en strömbrytare, men utan delar som rör sig.', 'トランジスタはスイッチのように{働|はたら}きますが、{動|うご}く{部分|ぶぶん}はありません。'),
  ch('q3', 'usage', 'Vilket ord passar? ”Lamporna i ljusslingan … hela tiden: de går på och av.”', ['blinkar', 'glöder', 'brummar', 'klickar'],
     'Den har ett läge där de små lamporna blinkar.', 'ライトがついたり{消|き}えたりするのは「blinka（{点滅|てんめつ}する）」です。'),
  tf('q4', 'inference', 'Karin behöver en dimbar lampa eftersom hon har ett reglage för ljuset i vardagsrummet.', True,
     'Där har hon också ett reglage för ljuset, så hon måste köpa en lampa som är dimbar.', '{明|あか}るさを{変|か}えるつまみがあるので、{調光|ちょうこう}できる{電球|でんきゅう}が{必要|ひつよう}です。'),
  ch('q5', 'inference', 'Vad har ljusslingan och processorn gemensamt?', ['Båda har transistorer som styr strömmen', 'Båda har lika många transistorer', 'Båda ger varmvitt ljus', 'Båda har ett relä som klickar'],
     'Men tanken är densamma: små strömmar styr stora.', 'どちらも、トランジスタで{小|ちい}さな{電流|でんりゅう}が{大|おお}きな{電流|でんりゅう}を{制御|せいぎょ}するしくみを{使|つか}っています。')])
conv = ('Ni pratar om ljus hemma och om elektronik.',
 ['Tycker du bäst om varmvitt eller kallvitt ljus? Var?', 'Har du ljusslingor hemma? När sätter du upp dem?',
  'Vilka saker hemma tror du har ett mikrochip inuti?', 'Vad tittar du på när du köper en ny lampa?'])
gk(215, 'ljus-och-elektronik', 'Ljus och elektronik', '{明|あ}かりとエレクトロニクス',
   'Lär dig välja och beskriva lampor och förklara hur små delar av halvledare styr strömmen i allt från en ljusslinga till en dator.',
   'ランプを{選|えら}んで{説明|せつめい}し、{飾|かざ}りのライトからコンピューターまで、{半導体|はんどうたい}の{小|ちい}さな{部品|ぶひん}がどのように{電流|でんりゅう}を{制御|せいぎょ}しているかを{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['el', 'elektronik', 'teknik'])
