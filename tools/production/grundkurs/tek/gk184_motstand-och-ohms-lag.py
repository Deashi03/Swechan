import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from gk import *
fix('s.reglage.1', defSv='En liten del som man ställer in en maskin med, ofta en som man skjuter eller vrider.',
    examples=[{'sv': 'Skjut reglaget uppåt för att höja värmen.', 'ja': '{温度|おんど}を{上|あ}げるには、レバーを{上|うえ}にずらしてください。'},
              {'sv': 'Elementet har ett reglage från 1 till 5.', 'ja': 'そのヒーターには、1から5までのつまみがあります。'}],
    explanation={
    'sv': 'Reglage är ett samlingsord för det man ställer in en maskin med: knappar som man skjuter och runda knappar som man vrider, till exempel på ett element, en spis eller en lampa. Också den lilla delen som man flyttar upp och ner på en säkring kallas reglage. En knapp trycker man på, men ett reglage ställer man ofta i olika lägen.',
    'ja': '「reglage」は、{機械|きかい}を{調節|ちょうせつ}するものをまとめて{言|い}う{言葉|ことば}です。ヒーター、コンロ、ランプなどのスライドスイッチや{回|まわ}すつまみがそうです。ブレーカーの{小|ちい}さなレバーも「reglage」と{呼|よ}びます。ボタン（knapp）は{押|お}すものですが、「reglage」はいくつかの{位置|いち}に{合|あ}わせることが{多|おお}いです。'})
fix('s.potentiometer.1', defSv='Ett motstånd med ett reglage, så att man kan ändra resistansen genom att vrida eller skjuta.',
    defJa='つまみやレバーがついていて、{回|まわ}したりずらしたりして{抵抗|ていこう}の{大|おお}きさを{変|か}えられる{抵抗器|ていこうき}。',
    examples=[{'sv': 'Reglaget för volymen på förstärkaren är en potentiometer.', 'ja': 'アンプの{音量|おんりょう}つまみはポテンショメーターです。'},
              {'sv': 'Om det låter konstigt när du vrider på volymen, kan potentiometern vara smutsig.', 'ja': '{音量|おんりょう}を{回|まわ}すと{変|へん}な{音|おと}がするなら、ポテンショメーターが{汚|よご}れているのかもしれません。'}],
    explanation={
    'sv': 'När man vrider på reglaget för volymen eller skjuter på ett reglage på en gammal radio ändrar man ofta en potentiometer: en liten kontakt flyttar sig inuti och gör motståndet större eller mindre. I vardagen säger man sällan potentiometer, utan bara reglage. Ordet används mest av elektriker och av dem som bygger egna elektriska saker. Ett vanligt motstånd har i stället ett fast värde.',
    'ja': '{音量|おんりょう}のつまみを{回|まわ}したり、{古|ふる}いラジオのレバーを{動|うご}かしたりすると、たいていポテンショメーターを{変|か}えています。{中|なか}で{小|ちい}さな{接点|せってん}が{動|うご}き、{抵抗|ていこう}が{大|おお}きくなったり{小|ちい}さくなったりします。ふだんは「potentiometer」とはあまり{言|い}わず、「reglage」と{言|い}います。この{言葉|ことば}は{主|おも}に{電気工事士|でんきこうじし}や、{自分|じぶん}で{電気|でんき}の{機械|きかい}を{作|つく}る{人|ひと}が{使|つか}います。{普通|ふつう}の{抵抗器|ていこうき}（motstånd）は{値|あたい}が{決|き}まっています。'})
fix('s.skruva-upp.2', examples=[{'sv': 'Kan du skruva upp den här flaskan?', 'ja': 'このびんのふたを{開|あ}けてくれる？'}])
fix('s.värmeutveckling.1', defSv='Att det bildas värme, till exempel i en tråd eller ett motstånd när ström går igenom.',
    defJa='{電流|でんりゅう}が{流|なが}れるときに{線|せん}や{抵抗器|ていこうき}などで{熱|ねつ}が{生|う}まれること。',
    examples=[{'sv': 'Ett motstånd ger alltid lite värmeutveckling.', 'ja': '{抵抗器|ていこうき}は{必|かなら}ず{少|すこ}し{発熱|はつねつ}します。'},
              {'sv': 'En modern lampa har mycket mindre värmeutveckling än en gammal lampa.', 'ja': '{最近|さいきん}のランプは{古|ふる}いランプよりずっと{発熱|はつねつ}が{少|すく}ないです。'}],
    explanation={
    'sv': 'I elektriska saker beror värmeutvecklingen ofta på motstånd. I ett element och en brödrost vill man ha den, men i en dator eller en sladd är den en förlust och kan vara farlig. Ordet är formellt och står ofta i bruksanvisningar: Täck inte över maskinen, då kan stark värmeutveckling uppstå. Varmgång betyder i stället att något blir för varmt på grund av ett fel.',
    'ja': '{電気|でんき}の{機械|きかい}では、{発熱|はつねつ}はたいてい{抵抗|ていこう}によって{起|お}こります。ヒーターやトースターでは{発熱|はつねつ}が{必要|ひつよう}ですが、パソコンやコードでは{無駄|むだ}になり、{危険|きけん}なこともあります。かたい{言葉|ことば}で、{説明書|せつめいしょ}によく{出|で}てきます：「{機械|きかい}を{覆|おお}わないでください。{強|つよ}い{発熱|はつねつ}が{起|お}こるおそれがあります」。「varmgång」は、{故障|こしょう}のせいで{熱|あつ}くなりすぎることです。'})
fix('s.glödtråd.1', defSv='Den mycket tunna tråden inne i en gammal sorts lampa, som blir så varm att den lyser.',
    defJa='{古|ふる}いタイプの{電球|でんきゅう}の{中|なか}にあるとても{細|ほそ}い{線|せん}で、{熱|あつ}くなって{光|ひか}る。',
    examples=[{'sv': 'Lampan slutade lysa när glödtråden gick sönder.', 'ja': 'フィラメントが{切|き}れて、{電球|でんきゅう}がつかなくなりました。'},
              {'sv': 'Glödtråden måste klara mycket höga temperaturer.', 'ja': 'フィラメントは、とても{高|たか}い{温度|おんど}に{耐|た}えなければなりません。'}])

reading = ('Att bromsa strömmen', [
 'Resistans mäts i ohm. Ju fler ohm något har, desto mindre ström går igenom vid samma spänning. Sambandet kallas Ohms lag: spänningen är lika med resistansen gånger strömmen. Om spänningen är 10 volt och resistansen är 1 000 ohm, blir strömmen alltså 0,01 ampere.',
 'I till exempel en radio använder man små motstånd för att begränsa strömmen, så att andra delar inte får för mycket. Värdet står sällan i siffror på ett motstånd, eftersom det är så litet. I stället har det färgade ringar. Det är en färgkod där varje färg står för en siffra.',
 'En potentiometer är ett motstånd med ett reglage. När man vrider eller skjuter på reglaget ändras resistansen. Många reglage för ljud fungerar så. När man skruvar upp musiken blir resistansen mindre, och mer ström går till högtalaren.',
 'När ström går genom ett motstånd blir det alltid lite varmt. Den här värmeutvecklingen är ibland en förlust, till exempel i en dator eller en sladd. Men i ett element eller en brödrost är värmen just det man vill ha.',
 'I en gammal sorts lampa finns en mycket tunn tråd av metall, en glödtråd. Den har hög resistans. När strömmen går igenom blir den över 2 000 grader varm och börjar glöda. Det mesta av energin blir ändå värme och inte ljus.'],
 [ch('q1', 'detail', 'Vad säger Ohms lag?', ['Spänningen är lika med resistansen gånger strömmen', 'Strömmen är lika med spänningen gånger resistansen', 'Resistansen är alltid 1 000 ohm', 'Effekten är lika med strömmen'],
     'Sambandet kallas Ohms lag: spänningen är lika med resistansen gånger strömmen.', 'オームの{法則|ほうそく}は「{電圧|でんあつ}＝{抵抗|ていこう}×{電流|でんりゅう}」です。'),
  tf('q2', 'detail', 'På ett litet motstånd står värdet oftast i siffror.', False,
     'Värdet står sällan i siffror på ett motstånd, eftersom det är så litet.', '{抵抗器|ていこうき}は{小|ちい}さいので、{値|あたい}は{数字|すうじ}ではなく{色|いろ}の{帯|おび}で{示|しめ}されます。'),
  ch('q3', 'usage', 'Vilket ord passar? ”Musiken är för tyst. Kan du … den?”', ['skruva upp', 'begränsa', 'glöda', 'mäta'],
     'När man skruvar upp musiken blir resistansen mindre, och mer ström går till högtalaren.', '{音|おと}を{大|おお}きくするときは「skruva upp」と{言|い}います。'),
  tf('q4', 'inference', 'Om man gör resistansen större vid samma spänning blir strömmen mindre.', True,
     'Ju fler ohm något har, desto mindre ström går igenom vid samma spänning.', '{電圧|でんあつ}が{同|おな}じなら、{抵抗|ていこう}が{大|おお}きいほど{電流|でんりゅう}は{小|ちい}さくなります。'),
  ch('q5', 'inference', 'Varför vill man inte ha mycket värmeutveckling i en dator?', ['Värmen är en förlust där', 'Datorn blir snabbare av värme', 'Värmen ger mer ljus', 'Värmen gör strömmen större'],
     'Den här värmeutvecklingen är ibland en förlust, till exempel i en dator eller en sladd.', 'パソコンやコードでは、{発熱|はつねつ}はエネルギーの{無駄|むだ}になります。')])
conv = ('Ni pratar om saker hemma som blir varma eller som man ställer in med ett reglage.',
 ['Vilka saker hemma blir varma när de används? Är värmen bra eller dålig?', 'Vilka reglage använder du varje dag?',
  'Har du sett en lampa glöda? Hur såg den ut?', 'Tycker du om att skruva upp musiken? När och var?'])
gk(184, 'motstand-och-ohms-lag', 'Motstånd och Ohms lag', '{抵抗|ていこう}とオームの{法則|ほうそく}',
   'Lär dig räkna med sambandet mellan spänning, ström och resistans, och förklara varför ström genom ett motstånd ger värme.',
   '{電圧|でんあつ}、{電流|でんりゅう}、{抵抗|ていこう}の{関係|かんけい}を{使|つか}って{計算|けいさん}し、{抵抗|ていこう}に{電流|でんりゅう}が{流|なが}れると{熱|ねつ}が{出|で}る{理由|りゆう}を{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['el', 'fysik', 'elektronik'])
