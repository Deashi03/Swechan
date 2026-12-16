import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fo import *
fix('s.drivaxel.1', explanation={
    'sv': 'Drivaxeln sitter mellan växellådan och hjulet och snurrar med hjulet. Om den börjar gå sönder hör man ofta ett ljud som klickar när man svänger med fullt rattutslag. Axel är det allmänna ordet för en stång som något snurrar runt; drivaxel är den axel som driver hjulet framåt.',
    'ja': 'ドライブシャフトはギアボックスと{車輪|しゃりん}の{間|あいだ}にあり、{車輪|しゃりん}といっしょに{回|まわ}ります。{壊|こわ}れかけると、ハンドルをいっぱいに{切|き}って{曲|ま}がるときに、カチカチという{音|おと}がすることがよくあります。「axel」は{何|なに}かがその{周|まわ}りを{回|まわ}る{棒|ぼう}を{指|さ}す{一般的|いっぱんてき}な{言葉|ことば}で、「drivaxel」は{車輪|しゃりん}を{動|うご}かす{軸|じく}のことです。'})
fix('s.differential.1', explanation={
    'sv': 'När en bil svänger måste det yttre hjulet åka en längre väg än det inre. Differentialen delar kraften så att hjulen kan snurra olika fort. Utan den skulle däcken slira och bli slitna i varje kurva. Med en differentialspärr kan man låsa hjulen så att de snurrar lika fort, vilket hjälper när ett hjul står på is.',
    'ja': '{車|くるま}が{曲|ま}がるとき、{外側|そとがわ}の{車輪|しゃりん}は{内側|うちがわ}より{長|なが}い{距離|きょり}を{進|すす}まなければなりません。デフは{力|ちから}を{分|わ}けて、{車輪|しゃりん}が{違|ちが}う{速|はや}さで{回|まわ}れるようにします。デフがないと、カーブのたびにタイヤが{滑|すべ}ってすり{減|へ}ってしまいます。「differentialspärr（デフロック）」を{使|つか}うと{車輪|しゃりん}を{同|おな}じ{速|はや}さに{固定|こてい}でき、{片方|かたほう}の{車輪|しゃりん}が{氷|こおり}の{上|うえ}にあるときに{役立|やくだ}ちます。'})
fix('s.bromsskiva.1', examples=[{'sv': 'Bromsskivan var full av rost.', 'ja': 'ブレーキディスクはさびだらけでした。'},
                                {'sv': 'Verkstaden bytte bromsskivorna fram.', 'ja': '{整備工場|せいびこうじょう}は{前|まえ}のブレーキディスクを{交換|こうかん}しました。'}])
fix('s.bromsbelägg.1', explanation={
    'sv': 'Bromsbeläggen gör att bilen stannar: de trycks mot skivan, och friktionen bromsar hjulet. Varje gång man bromsar nöts lite av dem bort. När de är slut börjar det ofta gnissla eller skrapa, och då ska man byta dem direkt. Ordet används nästan alltid i plural. En cykel har en liknande del som trycks mot hjulet.',
    'ja': 'ブレーキパッドが{車|くるま}を{止|と}めます。ディスクに{押|お}しつけられ、その{摩擦|まさつ}で{車輪|しゃりん}にブレーキがかかります。ブレーキをかけるたびに{少|すこ}しずつすり{減|へ}ります。なくなってくるとキーキーやガリガリという{音|おと}がすることが{多|おお}く、そのときはすぐに{交換|こうかん}します。この{言葉|ことば}はほとんどいつも{複数形|ふくすうけい}で{使|つか}います。{自転車|じてんしゃ}にも、{車輪|しゃりん}に{押|お}しつけられる{似|に}た{部品|ぶひん}があります。'})

reading = ('Att driva och att bromsa en bil', [
 'Kraften från motorn går genom växellådan och vidare ut till hjulen genom drivaxlar. I de flesta små bilar driver motorn bara framhjulen. Det kallas framhjulsdrift, och bakhjulen rullar bara med. En bil med fyrhjulsdrift driver alla fyra hjulen och kommer därför fram bättre i snö och lera. Sådana bilar är vanliga i norra Sverige.',
 'När en bil svänger måste det yttre hjulet åka en längre väg än det inre. Därför sitter en differential mellan drivhjulen. Den låter hjulen snurra olika fort, så att bilen kan svänga mjukt utan att däcken slirar.',
 'Lika viktigt som att få bilen att köra är att få den att stanna. När föraren trampar på bromspedalen trycker bromsvätskan genom rör ut till hjulen. Vid varje hjul sitter en bromsskiva av metall som snurrar med hjulet. Runt skivan sitter ett bromsok, som trycker bromsbeläggen mot skivan. Friktionen gör att hjulet bromsas.',
 'Samtidigt tänds bromsljusen bak på bilen, så att den som kör bakom ser att bilen saktar ner. Därför är det farligt om ett bromsljus inte lyser.',
 'Bromsbeläggen nöts ner lite varje gång man bromsar. När de är slut börjar det ofta gnissla, och då ska man byta dem direkt. Bromsvätskan måste också bytas med jämna mellanrum, eftersom den tar upp vatten och blir sämre med tiden.'],
 [ch('q1', 'detail', 'Vilka hjul driver motorn i en bil med framhjulsdrift?', ['Framhjulen', 'Bakhjulen', 'Alla fyra hjulen', 'Bara det yttre hjulet'],
     'I de flesta små bilar driver motorn bara framhjulen.', '{前輪駆動|ぜんりんくどう}では、エンジンは{前|まえ}の{車輪|しゃりん}だけを{動|うご}かします。'),
  tf('q2', 'detail', 'Bromsljusen sitter fram på bilen.', False,
     'Samtidigt tänds bromsljusen bak på bilen, så att den som kör bakom ser att bilen saktar ner.', 'ブレーキランプは{車|くるま}の{後|うし}ろについています。'),
  ch('q3', 'usage', 'Vilket ord passar? ”Bilen kan svänga mjukt tack vare ___.”', ['differentialen', 'bromsljuset', 'bromspedalen', 'bromsvätskan'],
     'Den låter hjulen snurra olika fort, så att bilen kan svänga mjukt utan att däcken slirar.', 'デフが{車輪|しゃりん}を{違|ちが}う{速|はや}さで{回|まわ}れるようにするので、{車|くるま}はなめらかに{曲|ま}がれます。'),
  tf('q4', 'inference', 'En bil med fyrhjulsdrift passar bra där det är mycket snö.', True,
     'En bil med fyrhjulsdrift driver alla fyra hjulen och kommer därför fram bättre i snö och lera.', '{四輪駆動|よんりんくどう}の{車|くるま}は{雪|ゆき}やぬかるみでも{進|すす}みやすいです。'),
  ch('q5', 'detail', 'Vad trycker bromsoket mot bromsskivan?', ['Bromsbeläggen', 'Bromsvätskan', 'Drivaxeln', 'Bromsljuset'],
     'Runt skivan sitter ett bromsok, som trycker bromsbeläggen mot skivan.', 'ブレーキキャリパーは、ブレーキパッドをディスクに{押|お}しつけます。')])
conv = ('Ni pratar om bilar i olika väder och om säkerhet.',
 ['Vilken sorts bil skulle passa bäst där du bor: framhjulsdrift eller fyrhjulsdrift?', 'Har du kört bil på snö eller is? Hur kändes det?',
  'Hur märker man att något är fel med bromsarna?', 'Vad gör du om du ser att bromsljuset inte lyser på bilen framför dig?'])
fo(118, 'drivning-och-bromsar', 'Drivning och bromsar', '{駆動|くどう}とブレーキ',
   'Lär dig förklara hur kraften kommer ut till hjulen, varför en bil kan svänga mjukt och hur bromsarna gör att bilen stannar.',
   '{力|ちから}が{車輪|しゃりん}にどう{伝|つた}わるか、{車|くるま}がなぜなめらかに{曲|ま}がれるか、ブレーキがどう{車|くるま}を{止|と}めるかを{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['teknik', 'fordon'])
