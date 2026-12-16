import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v3 import *
fix('s.nummer.4', explanation={'sv': 'I en musikal kallas varje sång eller dans ett nummer. Ett sångnummer eller dansnummer har en början och ett slut, och publiken klappar ofta händerna efteråt.',
    'ja': 'ミュージカルでは、{一|ひと}つひとつの{歌|うた}や{踊|おど}りを「nummer（ナンバー）」と{呼|よ}びます。{始|はじ}まりと{終|お}わりがあり、{終|お}わると{観客|かんきゃく}がよく{拍手|はくしゅ}します。'})
fix('s.ouvertyr.1', defSv='Ett stycke som musikerna spelar i början, innan föreställningen börjar.',
    defJa='{公演|こうえん}が{始|はじ}まる{前|まえ}に、{最初|さいしょ}に{音楽家|おんがくか}たちが{演奏|えんそう}する{曲|きょく}。')
fix('s.mikroport.1', defSv='En liten trådlös mikrofon som man sätter fast vid huvudet eller ansiktet, så att man har händerna fria.')

reading = ('En kväll på musikal', [
 'Aiko och Erik firar tio år som gifta och har köpt biljetter till en musikal i Stockholm. Musikalen bygger på låtar av en känd svensk popgrupp, och Aiko har lyssnat på dem sedan hon var liten i Japan.',
 'Det blir mörkt i salongen, och musikerna spelar ouvertyren. Aiko känner igen flera melodier. Sedan blir scenen ljus, och den är full av musikalartister i färgglada kläder. De sjunger och dansar samtidigt, och alla har en liten mikroport vid kinden.',
 'Musikalen blandar dialog och sång. Ibland pratar personerna med varandra, och plötsligt börjar de sjunga. ”Sångerna berättar vad personerna känner”, viskar Erik. Låttexterna har en ny svensk översättning, men refrängerna sjunger publiken med i, på engelska.',
 'Aikos favoritnummer är en duett mellan mamman och dottern. Det är tyst i hela salongen. I nästa nummer dansar tjugo personer stepp, och kören står högt upp på en trappa. Ljuset, kostymerna och scenen som snurrar är spektakulära.',
 'Efter pausen kommer den sista scenen och ett medley av de mest kända låtarna. Hela publiken står upp och dansar. På vägen hem säger Erik: ”Librettot var kanske inte så djupt.” ”Nej”, säger Aiko, ”men det var storslaget. Det var som de stora musikalerna i Japan, fast på svenska.”',
 ], [
 ch('q1', 'detail', 'Varför går Aiko och Erik på musikal?', ['De firar tio år som gifta', 'Aiko har fått jobb på teatern', 'Erik ska skriva en recension', 'Deras dotter är med i kören'],
    'Aiko och Erik firar tio år som gifta och har köpt biljetter till en musikal …', '{結婚|けっこん}{十周年|じゅっしゅうねん}のお{祝|いわ}いです。'),
 ch('q2', 'detail', 'Vad spelar musikerna när det blir mörkt i salongen?', ['Ouvertyren', 'Ett medley', 'En duett', 'Refrängen'],
    'Det blir mörkt i salongen, och musikerna spelar ouvertyren.', '{客席|きゃくせき}が{暗|くら}くなると、オーケストラが{序曲|じょきょく}を{演奏|えんそう}します。'),
 ch('q3', 'usage', 'Varför har musikalartisterna mikroport?', ['För att de sjunger och dansar samtidigt och behöver händerna fria', 'För att de inte kan sjunga', 'För att ljuset ska bli bättre', 'För att publiken ska sjunga med'],
    'De sjunger och dansar samtidigt, och alla har en liten mikroport vid kinden.', '{歌|うた}いながら{踊|おど}るので、{手|て}を{使|つか}わないマイクが{必要|ひつよう}です。'),
 tf('q4', 'detail', 'Publiken sjunger med i refrängerna på svenska.', False,
    '… men refrängerna sjunger publiken med i, på engelska.', '{観客|かんきゃく}は{英語|えいご}でサビを{一緒|いっしょ}に{歌|うた}います。'),
 tf('q5', 'inference', 'Aiko tyckte om föreställningen även om librettot inte var så djupt.', True,
    '”Nej”, säger Aiko, ”men det var storslaget.”', '{台本|だいほん}は{深|ふか}くなくても、{壮大|そうだい}で{楽|たの}しかったと{思|おも}っています。'),
 ])
conv = ('Ni pratar om musikaler och om vad som gör en musikal bra.',
 ['Har du sett en musikal? Vilken var din favorit?', 'Vad är viktigast i en musikal: musiken, dansen eller historien?', 'Vilket nummer i en musikal minns du bäst?', 'Vad vet du om Takarazuka eller andra japanska musikaler?'])
v3(170, 'musikalens-delar', 'Musikalens delar', 'ミュージカルの{構成|こうせい}',
   'Hur en musikal är uppbyggd och hur man talar om den: vad som händer innan föreställningen börjar, hur tal, sång och dans byter av varandra, vilka sorters nummer som finns, och hur man beskriver en föreställning som man tyckte var stor och överväldigande.',
   'ミュージカルの{構成|こうせい}とその{話|はな}し{方|かた}を{学|まな}びます：{公演|こうえん}が{始|はじ}まる{前|まえ}に{何|なに}があるか、せりふと{歌|うた}と{踊|おど}りがどう{入|い}れ{替|か}わるか、どんな{種類|しゅるい}のナンバーがあるか、{大|おお}きく{圧倒的|あっとうてき}だと{感|かん}じた{公演|こうえん}をどう{表|あらわ}すか。',
   'B1', reading, conv, tags=['musikal', 'kultur', 'fritid'])
