import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from gk import *
fix('s.skalär.1',
    examples=[{'sv': 'Temperaturen är en skalär, eftersom den inte har någon riktning.', 'ja': '{気温|きおん}には{向|む}きがないので、スカラーです。'},
              {'sv': 'Tid och temperatur är två exempel på skalärer.', 'ja': '{時間|じかん}と{温度|おんど}は、スカラーの{二|ふた}つの{例|れい}です。'}],
    explanation={'sv': 'En skalär är ett vanligt tal, till exempel en temperatur, en vikt eller ett pris. Den har ingen riktning. Ordet används mest när man vill visa skillnaden mot en storhet som har en riktning: 20 grader är en skalär, men 20 meter per sekund mot öster är inte det.',
                 'ja': '「skalär」は、{気温|きおん}、{重|おも}さ、{値段|ねだん}のような{普通|ふつう}の{数|かず}です。{向|む}きはありません。{向|む}きをもつ{量|りょう}（ベクトル）との{違|ちが}いを{示|しめ}したいときによく{使|つか}います。20{度|ど}はスカラーですが、「{東|ひがし}へ{秒速|びょうそく}20メートル」はスカラーではありません。'})
fix('s.referenspunkt.1',
    defSv='Ett fast ställe som man mäter avstånd och läge från.',
    defJa='{距離|きょり}や{位置|いち}を{測|はか}るときのもとになる、{動|うご}かない{場所|ばしょ}。',
    examples=[{'sv': 'Vi använder huset vid vägen som referenspunkt.', 'ja': '{道|みち}のそばの{家|いえ}を{基準点|きじゅんてん}にします。'},
              {'sv': 'Om man väljer en annan referenspunkt får man andra tal.', 'ja': '{別|べつ}の{基準点|きじゅんてん}を{選|えら}ぶと、{違|ちが}う{数字|すうじ}になります。'}],
    explanation={'sv': 'En referenspunkt är det ställe som man räknar från när man beskriver var något är eller hur långt det har rört sig. Det kan vara ett hus, ett träd eller en stor sten. Om man byter referenspunkt får man andra tal, men rörelsen är densamma.',
                 'ja': '「referenspunkt」は、{物|もの}がどこにあるか、どれだけ{動|うご}いたかを{説明|せつめい}するときに、{数|かぞ}え{始|はじ}める{場所|ばしょ}です。{家|いえ}や{木|き}、{大|おお}きな{石|いし}などがそうです。{基準点|きじゅんてん}を{変|か}えると{数字|すうじ}は{変|か}わりますが、{動|うご}きそのものは{同|おな}じです。'})
fix('s.rätlinjig.1',
    defSv='Som följer en rak linje och inte byter riktning.',
    defJa='まっすぐな{線|せん}に{沿|そ}って、{向|む}きを{変|か}えずに{進|すす}む。',
    explanation={'sv': 'Rätlinjig betyder att något följer en rak linje. I fysiken talar man om rätlinjig rörelse, alltså en rörelse rakt fram som inte byter riktning. Motsatsen är en rörelse som går runt, till exempel runt en sjö. Bara vid rätlinjig rörelse åt ett håll är sträckan och förflyttningen lika stora.',
                 'ja': '「rätlinjig」は、まっすぐな{線|せん}に{沿|そ}っているという{意味|いみ}です。{物理|ぶつり}では「rätlinjig rörelse（{直線運動|ちょくせんうんどう}）」、つまり{向|む}きを{変|か}えずにまっすぐ{進|すす}む{動|うご}きという{言|い}い{方|かた}をします。{反対|はんたい}は、{湖|みずうみ}の{周|まわ}りを{回|まわ}るような、ぐるりと{回|まわ}る{動|うご}きです。{一方向|いちほうこう}にまっすぐ{進|すす}むときだけ、{道|みち}のりと{変位|へんい}の{大|おお}きさが{同|おな}じになります。'})
fix('s.koordinatsystem.1',
    defSv='Ett system där man visar exakt var något ligger med hjälp av tal.',
    defJa='{数|かず}を{使|つか}って、あるものがどこにあるかを{正確|せいかく}に{示|しめ}すしくみ。',
    examples=[{'sv': 'Med ett koordinatsystem kan man beskriva en plats med två tal.', 'ja': '{座標系|ざひょうけい}を{使|つか}うと、{場所|ばしょ}を2つの{数|かず}で{表|あらわ}すことができます。'},
              {'sv': 'I matten ritar vi linjer i ett koordinatsystem.', 'ja': '{数学|すうがく}では、{座標系|ざひょうけい}に{線|せん}をかきます。'}],
    explanation={'sv': 'Ett koordinatsystem är ett sätt att beskriva en plats med tal, som alla har bestämt tillsammans. På hela jorden mäter man ofta i grader: hur långt norr eller söder och hur långt öster eller väster något ligger. Men det finns också system där man mäter i meter från ett visst ställe, som på många svenska kartor. Två personer måste använda samma koordinatsystem för att förstå varandra.',
                 'ja': '「koordinatsystem」は、みんなで{決|き}めた{方法|ほうほう}で、{場所|ばしょ}を{数|かず}で{表|あらわ}すしくみです。{地球全体|ちきゅうぜんたい}では、{北|きた}か{南|みなみ}へどれだけ、{東|ひがし}か{西|にし}へどれだけかを{度|ど}ではかることがよくあります（{緯度|いど}と{経度|けいど}）。しかし、スウェーデンの{多|おお}くの{地図|ちず}のように、ある{場所|ばしょ}からの{距離|きょり}をメートルで{表|あらわ}す{座標系|ざひょうけい}もあります。{二人|ふたり}が{同|おな}じ{座標系|ざひょうけい}を{使|つか}わないと、{話|はなし}が{通|つう}じません。'})
fix('s.medelhastighet.1', explanation={
    'sv': 'Medelhastigheten är hur fort man har åkt på hela sträckan, räknat på hela tiden. Man räknar sträckan delat med tiden. Ibland åker man fortare och ibland långsammare, men medelhastigheten är ett enda tal.',
    'ja': '「medelhastighet（{平均速度|へいきんそくど}）」は、{全体|ぜんたい}の{時間|じかん}で{考|かんが}えた、{区間|くかん}{全体|ぜんたい}の{速|はや}さです。{距離|きょり}を{時間|じかん}で{割|わ}って{計算|けいさん}します。{速|はや}いときも{遅|おそ}いときもありますが、{平均速度|へいきんそくど}は{一|ひと}つの{数|かず}で{表|あらわ}します。'})
fix('s.momentanhastighet.1',
    examples=[{'sv': 'Just nu är bilens momentanhastighet 70 kilometer i timmen.', 'ja': '{今|いま}、{車|くるま}の{瞬間速度|しゅんかんそくど}は{時速|じそく}70キロです。'},
              {'sv': 'När bussen står vid hållplatsen är momentanhastigheten noll.', 'ja': 'バスが{停留所|ていりゅうじょ}に{止|と}まっているとき、{瞬間速度|しゅんかんそくど}はゼロです。'}],
    explanation={'sv': 'Momentanhastigheten är hastigheten i ett visst ögonblick, till exempel det tal som bilen visar just nu. Medelhastigheten är i stället hela sträckan delat med hela tiden. En buss kan ha medelhastigheten 30 kilometer i timmen fast momentanhastigheten ibland är 60 och ibland noll.',
                 'ja': '「momentanhastighet」は、ある{瞬間|しゅんかん}の{速|はや}さです。{車|くるま}が{今|いま}{示|しめ}している{数字|すうじ}がそれにあたります。{一方|いっぽう}、{平均速度|へいきんそくど}は{全体|ぜんたい}の{道|みち}のりを{全体|ぜんたい}の{時間|じかん}で{割|わ}ったものです。バスの{平均速度|へいきんそくど}が{時速|じそく}30キロでも、{瞬間速度|しゅんかんそくど}は60のときもあれば、ゼロのときもあります。'})
reading = ('Johan cyklar till jobbet', [
 'För att beskriva en rörelse behöver man först en referenspunkt, alltså ett fast ställe som man mäter från. Det kan vara ett hus, ett träd eller en stor sten. Med ett koordinatsystem kan man sedan visa exakt var något är med hjälp av tal.',
 'Johan cyklar till jobbet varje morgon. Han har en hastighetsmätare på cykeln och en stegräknare i telefonen. Hastighetsmätaren visar hans hastighet just nu. Det kallas momentanhastighet. Den är noll när han står still vid huset, och den blir högre när han cyklar fortare.',
 'En lång del av vägen är rätlinjig. Där håller Johan samma hastighet, ungefär 20 kilometer i timmen. Sedan kommer han in i staden. Där måste han ofta stanna, och momentanhastigheten går upp och ner.',
 'När han kommer fram, har han tillryggalagt fem kilometer på 20 minuter. Hans medelhastighet var alltså 15 kilometer i timmen. Medelhastigheten är hela sträckan delat med hela tiden. Den är lägre än 20, eftersom han stannade många gånger.',
 'Sträckan och tiden är skalärer. De är bara tal och har ingen riktning. Stegräknaren visar också bara ett tal: hur många steg Johan har gått, men inte åt vilket håll.'],
 [ch('q1', 'detail', 'Vad visar hastighetsmätaren på Johans cykel?', ['Hans hastighet just nu', 'Hans medelhastighet', 'Hur många steg han går', 'Var han är i ett koordinatsystem'],
     'Hastighetsmätaren visar hans hastighet just nu.', 'スピードメーターは、{今|いま}の{速|はや}さ（{瞬間速度|しゅんかんそくど}）を{示|しめ}します。'),
  tf('q2', 'detail', 'Johans medelhastighet var 20 kilometer i timmen.', False,
     'Hans medelhastighet var alltså 15 kilometer i timmen.', '{平均速度|へいきんそくど}は{時速|じそく}15キロでした。5キロを20{分|ぷん}で{進|すす}んだからです。'),
  ch('q3', 'inference', 'Varför var medelhastigheten lägre än 20 kilometer i timmen?', ['Johan stannade många gånger', 'Vägen var rätlinjig', 'Hastighetsmätaren visade fel', 'Han gick i stället för att cykla'],
     'Den är lägre än 20, eftersom han stannade många gånger.', '{何度|なんど}も{止|と}まったので、{平均速度|へいきんそくど}は{時速|じそく}20キロより{低|ひく}くなりました。'),
  ch('q4', 'usage', 'Vilket ord passar? ”Vi mäter avståndet från det gamla huset. Det är vår …”', ['referenspunkt', 'skalär', 'hastighet', 'stegräknare'],
     'För att beskriva en rörelse behöver man först en referenspunkt, alltså ett fast ställe som man mäter från.', '{動|うご}きを{説明|せつめい}するには、まず{基準点|きじゅんてん}、つまり{測|はか}り{始|はじ}める{動|うご}かない{場所|ばしょ}が{必要|ひつよう}です。'),
  tf('q5', 'inference', 'Johans momentanhastighet var hela tiden 15 kilometer i timmen.', False,
     'Där måste han ofta stanna, och momentanhastigheten går upp och ner.', '{町|まち}の{中|なか}ではよく{止|と}まるので、{瞬間速度|しゅんかんそくど}は{上|あ}がったり{下|さ}がったりします。15キロは{平均|へいきん}です。')])
conv = ('Ni pratar om hur ni tar er till skolan eller jobbet och hur fort det går.',
 ['Hur långt har du till skolan eller jobbet, och hur tar du dig dit?', 'Vad tror du att din medelhastighet är på vägen?',
  'Använder du en stegräknare? Hur många steg går du en vanlig dag?', 'Vad skulle du välja som referenspunkt för att beskriva var du bor?'])
gk(40, 'mata-rorelse-och-hastighet', 'Mäta rörelse och hastighet', '{運動|うんどう}と{速度|そくど}をはかる',
   'Lär dig beskriva en rörelse från en referenspunkt och skilja mellan hastigheten i ett visst ögonblick och medelhastigheten på en hel sträcka.',
   '{基準点|きじゅんてん}から{動|うご}きを{説明|せつめい}し、ある{瞬間|しゅんかん}の{速度|そくど}と{区間|くかん}{全体|ぜんたい}の{平均速度|へいきんそくど}を{区別|くべつ}できるようになります。',
   'B2', reading, conv, tags=['fysik', 'mekanik'])
