import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v3 import *
reading = ('En kväll med orkestern', [
 'Naoko kommer från Osaka och spelar fiol. I våras provspelade hon för en stor orkester i Göteborg. Hon spelade bakom en skärm, så att de som lyssnade bara hörde musiken. Nu har hon en plats i orkestern.',
 'Den här veckan gästspelar en japansk dirigent i Göteborg. På den första repetitionen kliver han upp på podiet och lyfter taktpinnen. Han dirigerar utan partitur, för han kan all musik utantill. Musikerna har sina stämmor på notställen framför sig.',
 'Programmet börjar med ett nytt stycke av en ung svensk kompositör. Ingen orkester har spelat det förut, och det är svårt. Naoko har en lång paus och måste räkna takterna noga. Dirigenten tittar på henne och ger insatsen med en liten nick.',
 'Före konserten reser sig konsertmästaren och spelar en ton, och hela orkestern stämmer efter den. Efter konserten skakar dirigenten hand med konsertmästaren, och publiken klappar händerna länge.',
 'På söndagarna spelar Naoko också i en liten grupp med fyra vänner. De har ingen dirigent. I höst ska de spela under en opera i Stockholm. Då sitter de lågt, framför och under scenen. – Där ser publiken oss inte, säger Naoko och skrattar. Men vi hör dem.'],
 [ch('q1', 'detail', 'Hur provspelade Naoko för orkestern?', ['Bakom en skärm', 'Hemma via datorn', 'Med hela orkestern', 'Utan fiol'],
     'Hon spelade bakom en skärm, så att de som lyssnade bara hörde musiken.', 'ついたての{後|うし}ろで{演奏|えんそう}したので、{審査|しんさ}する{人|ひと}たちは{音楽|おんがく}だけを{聞|き}きました。'),
  ch('q2', 'detail', 'Varför behöver dirigenten inget partitur?', ['Han kan musiken utantill', 'Han har glömt det hemma', 'Orkestern har inga noter', 'Stycket är mycket kort'],
     'Han dirigerar utan partitur, för han kan all musik utantill.', '{音楽|おんがく}をすべて{暗記|あんき}しているからです。'),
  ch('q3', 'usage', 'Vad gör dirigenten när han ger Naoko insatsen?', ['Han visar när hon ska börja spela', 'Han ber henne att sluta', 'Han ger henne en ny fiol', 'Han byter stycke'],
     'Dirigenten tittar på henne och ger insatsen med en liten nick.', '{小|ちい}さくうなずいて、{弾|ひ}き{始|はじ}めるタイミングを{示|しめ}します。'),
  tf('q4', 'detail', 'Konsertmästaren spelar en ton som orkestern stämmer efter.', True,
     'Före konserten reser sig konsertmästaren och spelar en ton, och hela orkestern stämmer efter den.', 'オーケストラは、コンサートマスターの{音|おと}に{合|あ}わせてチューニングします。'),
  tf('q5', 'inference', 'Publiken kommer att se Naoko och hennes vänner under operan.', False,
     '– Där ser publiken oss inte, säger Naoko och skrattar.', 'ナオコたちはステージの{前|まえ}の{低|ひく}い{場所|ばしょ}に{座|すわ}るので、{観客|かんきゃく}には{見|み}えません。')])
conv = ('Ni pratar om orkestrar och om att spela tillsammans.',
 ['Har du lyssnat på en orkester live? Hur var det?', 'Vad tror du är svårast för en dirigent?',
  'Skulle du hellre spela i en stor orkester eller i en liten grupp?', 'Finns det kända japanska dirigenter eller orkestrar som du tycker om?'])
v3(209, 'dirigent-och-orkester', 'Dirigent och orkester', '{指揮者|しきしゃ}とオーケストラ',
   'Lär dig prata om att spela i en orkester under en dirigent: vem som leder och hur, vad musikerna har framför sig och vad det innebär att provspela och gästspela.',
   'オーケストラで{指揮者|しきしゃ}のもとで{演奏|えんそう}することについて、{誰|だれ}がどのように{率|ひき}いるか、{演奏者|えんそうしゃ}の{前|まえ}に{何|なに}があるか、オーディションや{客演|きゃくえん}とはどういうことかを{話|はな}せるようになります。',
   'B1', reading, conv, tags=['musik', 'kultur', 'fritid'])
