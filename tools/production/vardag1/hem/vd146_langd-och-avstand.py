import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from vd import *
fix('s.gångavstånd.1', explanation={
    'sv': 'Gångavstånd betyder att något ligger så nära att man kan gå dit, ofta inom tio eller femton minuter. Man läser det ofta när någon vill sälja en lägenhet: ”Skolan ligger på gångavstånd.”',
    'ja': '「gångavstånd」は、よく10〜15{分|ふん}{以内|いない}で{歩|ある}いて{行|い}けるほど{近|ちか}いという{意味|いみ}です。アパートを{売|う}りに{出|だ}すときによく「{学校|がっこう}は{徒歩圏内|とほけんない}」と{書|か}いてあります。'})
reading = ('Ett mejl från en ny stad', [
 'Hej Naoko! Nu har jag bott här i en månad. Lägenheten ligger bara ett stenkast från sjön. Affären och vårdcentralen ligger på gångavstånd, så jag behöver inte ta bilen så ofta.',
 'Till jobbet är det två mil, alltså tjugo kilometer. Jag tar bussen, och det tar en halvtimme. På morgonen ser jag sjön och skogen genom fönstret.',
 'I söndags gick jag längs med sjön. Det var kallt, och det låg is på vattnet. Min granne hade mätt isens tjocklek: bara fem centimeter. – Man ska vänta tills isen är minst en decimeter, sa han. På håll såg jag några barn som lekte i snön på stranden.',
 'Nu vill jag köpa en ny säng. Först måste jag mäta upp sovrummet. Jag har ritat rummet på ett papper med en linjal, så att jag vet var allt ska stå.',
 'Kom och hälsa på i vår! Då kan vi gå runt hela sjön. Hälsningar, Ingrid'],
 [ch('q1', 'detail', 'Hur långt är det till Ingrids jobb?', ['Två mil', 'Två kilometer', 'Ett stenkast', 'En decimeter'],
     'Till jobbet är det två mil, alltså tjugo kilometer.', '{職場|しょくば}までは2ミール、つまり20キロです。'),
  tf('q2', 'usage', 'Ingrid måste ta bilen till affären.', False,
     'Affären och vårdcentralen ligger på gångavstånd, så jag behöver inte ta bilen så ofta.', 'お{店|みせ}は{歩|ある}いて{行|い}ける{距離|きょり}なので、{車|くるま}はあまり{要|い}りません。'),
  ch('q3', 'detail', 'Hur tjock var isen?', ['Fem centimeter', 'En decimeter', 'En meter', 'Två centimeter'],
     'Min granne hade mätt isens tjocklek: bara fem centimeter.', '{隣|となり}の{人|ひと}が{測|はか}った{氷|こおり}の{厚|あつ}さは、たった5センチでした。'),
  tf('q4', 'inference', 'Grannen tycker att man inte ska gå ut på isen än.', True,
     '– Man ska vänta tills isen är minst en decimeter, sa han.', '{隣|となり}の{人|ひと}は、{氷|こおり}が{少|すく}なくとも10センチになるまで{待|ま}つべきだと{言|い}いました。'),
  ch('q5', 'detail', 'Varför vill Ingrid mäta upp sovrummet?', ['Hon ska köpa en ny säng.', 'Hon ska måla väggarna.', 'Hon ska flytta igen.', 'Hon ska sälja lägenheten.'],
     'Nu vill jag köpa en ny säng.', '{新|あたら}しいベッドを{買|か}いたいので、まず{寝室|しんしつ}の{寸法|すんぽう}を{測|はか}ります。')])
conv = ('Ni pratar om avstånd: hur långt det är till olika ställen där ni bor och hur ni mäter saker hemma.',
 ['Vad ligger på gångavstånd från ditt hem?', 'Hur långt är det till ditt jobb eller din skola?',
  'Hur säger man ”mycket nära” på japanska? Finns det ett uttryck som liknar ”ett stenkast”?', 'Har du mätt upp ett rum hemma? Varför?'])
vd(146, 'langd-och-avstand', 'Längd och avstånd', '{長|なが}さと{距離|きょり}',
   'Lär dig säga hur långt det är till olika ställen, beskriva hur nära något ligger och prata om att mäta saker.',
   'いろいろな{場所|ばしょ}までの{距離|きょり}を{言|い}い、どれくらい{近|ちか}いかを{説明|せつめい}し、{物|もの}を{測|はか}ることについて{話|はな}せるようになります。',
   'B1', reading, conv, tags=['vardag', 'mått', 'avstånd'])
