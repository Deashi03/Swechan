import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
reading = ('Två vägar i det gamla Kina', [
 'För omkring 2 500 år sedan levde Konfucius i Kina. Det var en orolig tid med många krig, och han ville visa hur människor och samhället kunde leva i ordning och fred. Enligt honom börjar ett gott samhälle i familjen. Vördnad för föräldrarna betyder att barnen ska visa respekt för sina föräldrar, lyda dem och ta hand om dem när de blir gamla.',
 'Respekten slutar inte när föräldrarna dör. Förfädersdyrkan, alltså att visa respekt för släktingar som har dött, är fortfarande viktig i många familjer i Kina, Korea och Japan. Man ställer fram mat och tänder rökelse vid ett litet altare i hemmet.',
 'Det viktigaste för Konfucius var medmänsklighet: att vara god mot andra och bry sig om hur de har det. Han lärde också en form av den gyllene regeln: ”Gör inte mot andra det som du inte vill att andra ska göra mot dig.” Senare blev hans texter grunden för statens utbildning. Den som ville bli ämbetsman måste kunna dem mycket väl.',
 'Taoismen gav en annan bild av livet. Den lär att man ska leva i harmoni med naturen och med tao, ”vägen”. Medan Konfucius talade om ordning och regler, talade taoismen om stillhet och enkelhet. Människan ska vara som vatten: mjuk och stilla, men ändå så stark att den med tiden formar berg.',
 'Ett viktigt begrepp i kinesiskt tänkande är yin och yang. Det är ett motsatspar, till exempel mörker och ljus eller kallt och varmt. De två kämpar inte mot varandra utan hör ihop och bildar en helhet. Många tror också att en livsenergi, på kinesiska qi, flyter genom kroppen och naturen. I dag gör människor över hela världen långsam träning för att få den att flyta fritt.',
 ], [
  ch('q1', 'detail', 'Var börjar ett gott samhälle enligt Konfucius?', ['I familjen', 'I armén', 'I templet', 'I skolan'],
     'Enligt honom börjar ett gott samhälle i familjen.', '{孔子|こうし}によれば、よい{社会|しゃかい}は{家族|かぞく}から{始|はじ}まります。', correct=1),
  ch('q2', 'usage', 'Vad betyder förfädersdyrkan enligt texten?', ['Att visa respekt för släktingar som har dött', 'Att lyda kejsaren', 'Att leva i bergen', 'Att göra långsam träning'],
     'Förfädersdyrkan, alltså att visa respekt för släktingar som har dött, är fortfarande viktig i många familjer i Kina, Korea och Japan.', '{亡|な}くなった{親族|しんぞく}を{敬|うやま}うことです。', correct=0),
  tf('q3', 'detail', 'Den som ville bli ämbetsman måste kunna Konfucius texter.', True,
     'Den som ville bli ämbetsman måste kunna dem mycket väl.', '{官僚|かんりょう}になりたい{人|ひと}は、{孔子|こうし}の{書物|しょもつ}をよく{知|し}っていなければなりませんでした。'),
  ch('q4', 'inference', 'Vad skilde taoismen från Konfucius lära?', ['Taoismen talade mer om stillhet och enkelhet', 'Taoismen talade mer om regler', 'Taoismen ville ha fler ämbetsmän', 'Taoismen var emot naturen'],
     'Medan Konfucius talade om ordning och regler, talade taoismen om stillhet och enkelhet.', '{孔子|こうし}が{秩序|ちつじょ}や{規則|きそく}を{説|と}いたのに{対|たい}して、{道教|どうきょう}は{静|しず}けさと{素朴|そぼく}さを{説|と}きました。', correct=2),
  tf('q5', 'inference', 'Enligt tanken om yin och yang kämpar de två motsatserna mot varandra.', False,
     'De två kämpar inte mot varandra utan hör ihop och bildar en helhet.', '{陰|いん}と{陽|よう}は{争|あらそ}うのではなく、{一|ひと}つになって{全体|ぜんたい}をつくります。'),
 ])
conv = ('Ni jämför konfucianism och taoism och pratar om vad de betyder i dag.',
 ['Hur visar man respekt för sina föräldrar i ditt land?', 'Finns det förfädersdyrkan i din familj eller i ditt land?', 'Vilken av de två lärorna tycker du bäst om? Varför?', 'Kan du ge exempel på motsatspar i ditt eget liv?'])
fd(200, 'konfucianism-och-taoism', 'Konfucianism och taoism', '{儒教|じゅきょう}と{道教|どうきょう}',
   'Lär dig att förklara och jämföra två stora läror från det gamla Kina. Du kan beskriva hur Konfucius tänkte om familjen, staten och hur man ska behandla andra, och vad taoismen säger om naturen, motsatser och ett enkelt liv.',
   '{古代|こだい}{中国|ちゅうごく}の{二|ふた}つの{大|おお}きな{教|おし}えを{説明|せつめい}し、{比|くら}べられるようになります。{孔子|こうし}が{家族|かぞく}や{国|くに}、{人|ひと}への{接|せっ}し{方|かた}についてどう{考|かんが}えたか、そして{道教|どうきょう}が{自然|しぜん}や{対立|たいりつ}するもの、シンプルな{生活|せいかつ}について{何|なに}を{教|おし}えているかを{説明|せつめい}できます。',
   'B2', reading, conv, tags=['religion', 'filosofi', 'Kina'])
