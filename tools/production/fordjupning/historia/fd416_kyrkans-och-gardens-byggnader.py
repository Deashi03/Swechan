import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
reading = ('Byggnader i en gammal by', [
 'I en svensk by förr låg kyrkan ofta mitt i byn, och runt omkring låg gårdarna. Både kyrkan och gårdarna hade flera byggnader med olika uppgifter.',
 'Många kyrkor på landet byggdes av sten under medeltiden. Bredvid kyrkan står ofta en klockstapel av trä, där kyrkklockorna hänger. Den byggdes när kyrkan inte hade något kyrktorn, eller när tornet var för svagt för de tunga klockorna. Man går in i kyrkan genom vapenhuset. Där lämnade männen förr sina vapen, eftersom man inte fick ha vapen inne i kyrkan. Sedan kommer man in i långhuset, där människorna sitter.',
 'I städerna finns större kyrkor. En katedral är samma sak som en domkyrka, den viktigaste kyrkan i ett område där en biskop leder kyrkan. Uppsala domkyrka är den största kyrkan i Norden, och dess två tornspiror syns långt utanför staden.',
 'På gården runt omkring fanns också många hus. Korna och de andra djuren bodde i ladugården. Ute på ängen stod en lada, där man förvarade hö till vintern. I norra Sverige hade många gårdar också ett härbre, ett litet hus av timmer där man förvarade mat och fina kläder.',
 'Härbret stod ofta på stolpar eller stora stenar, så att luften kunde gå under huset och så att möss inte kom in. Det påminner om de gamla förrådshusen i Japan, som också står på höga stolpar.',
 ], [
  ch('q1', 'detail', 'Var hänger kyrkklockorna i många kyrkor på landet?', ['I en klockstapel av trä', 'I vapenhuset', 'I långhuset', 'I ladugården'],
     'Bredvid kyrkan står ofta en klockstapel av trä, där kyrkklockorna hänger.', '{教会|きょうかい}のそばには、よく{木|き}の{鐘楼|しょうろう}が{立|た}っていて、そこに{鐘|かね}が{吊|つ}るされています。'),
  ch('q2', 'inference', 'Varför heter rummet vid ingången vapenhus?', ['Männen lämnade sina vapen där', 'Man tillverkade vapen där', 'Soldater bodde där', 'Där fanns bilder av vapen'],
     'Där lämnade männen förr sina vapen, eftersom man inte fick ha vapen inne i kyrkan.', '{教会|きょうかい}の{中|なか}には{武器|ぶき}を{持|も}ち{込|こ}めなかったので、{男|おとこ}たちは{昔|むかし}そこに{武器|ぶき}を{置|お}いていきました。'),
  tf('q3', 'usage', 'En katedral och en domkyrka är samma sak.', True,
     'En katedral är samma sak som en domkyrka, den viktigaste kyrkan i ett område där en biskop leder kyrkan.', 'カテドラルは「domkyrka」と{同|おな}じで、{司教|しきょう}が{教会|きょうかい}を{導|みちび}く{地域|ちいき}でいちばん{大切|たいせつ}な{教会|きょうかい}です。'),
  ch('q4', 'detail', 'Vad förvarade man i ladan?', ['Hö till vintern', 'Kor och andra djur', 'Mat och fina kläder', 'Kyrkklockor'],
     'Ute på ängen stod en lada, där man förvarade hö till vintern.', '{牧草地|ぼくそうち}には{干|ほ}し{草小屋|くさごや}があり、そこに{冬|ふゆ}のための{干|ほ}し{草|くさ}をしまっていました。'),
  tf('q5', 'inference', 'Härbret stod på stolpar för att det skulle bli lättare att gå in.', False,
     'Härbret stod ofta på stolpar eller stora stenar, så att luften kunde gå under huset och så att möss inte kom in.', '{倉|くら}は、{下|した}を{風|かぜ}が{通|とお}り、ネズミが{入|はい}らないように、よく{柱|はしら}や{大|おお}きな{石|いし}の{上|うえ}に{建|た}てられていました。'),
 ])
conv = ('Ni pratar om gamla kyrkor och gårdar.',
 ['Har du varit i en gammal kyrka i Sverige? Vad lade du märke till?', 'Vilka delar av en kyrka finns i ett japanskt tempel, och vilka saknas?', 'Varför tror du att kyrkan ofta låg mitt i byn?', 'Hur förvarade man mat förr, innan det fanns kylskåp?'])
fd(416, 'kyrkans-och-gardens-byggnader', 'Kyrkans och gårdens byggnader', '{教会|きょうかい}と{農場|のうじょう}の{建物|たてもの}',
   'Lär dig vad de olika delarna av en kyrka heter och vilka hus som fanns på en gammal gård. Du kan också förklara varför byggnaderna såg ut som de gjorde.',
   '{教会|きょうかい}のさまざまな{部分|ぶぶん}の{呼|よ}び{方|かた}と、{昔|むかし}の{農場|のうじょう}にどんな{建物|たてもの}があったかを{学|まな}びます。また、それぞれの{建物|たてもの}がなぜそのような{形|かたち}をしていたのかを{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['historia', 'byggnader'])
