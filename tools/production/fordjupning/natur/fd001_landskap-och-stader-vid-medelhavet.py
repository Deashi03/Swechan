import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
fix('s.olivlund.1', explanation={
 'sv': 'En olivlund är en odling av olivträd. Olivträden har gröna och lite grå blad och kan bli flera hundra år gamla. Olivlundar är vanliga på sluttningar runt Medelhavet, eftersom olivträd tål värme och torka. Av oliverna gör man bland annat olivolja. En olivlund liknar en liten skog, men träden står ofta i rader.',
 'ja': '「olivlund」は、オリーブの{木|き}を{育|そだ}てている{畑|はたけ}や{林|はやし}のことです。オリーブの{木|き}は{灰色|はいいろ}がかった{緑|みどり}の{葉|は}を{持|も}ち、{数百年|すうひゃくねん}も{生|い}きることがあります。{暑|あつ}さと{乾燥|かんそう}に{強|つよ}いので、{地中海|ちちゅうかい}の{周|まわ}りの{斜面|しゃめん}によく{見|み}られます。{実|み}からはオリーブオイルなどが{作|つく}られます。オリーブ{畑|ばたけ}は{小|ちい}さな{林|はやし}に{似|に}ていますが、{木|き}はたいてい{列|れつ}になって{並|なら}んでいます。'})
fix('s.trängsel.1', explanation={
 'sv': 'Trängsel betyder att det är för många människor eller bilar på samma ställe, så att det blir trångt och svårt att röra sig, till exempel på bussen på morgonen när många ska till jobbet.',
 'ja': '「trängsel」は、{同|おな}じ{場所|ばしょ}に{人|ひと}や{車|くるま}が{多|おお}すぎて、{狭|せま}く{動|うご}きにくいことです。{例|たと}えば、{多|おお}くの{人|ひと}が{仕事|しごと}に{向|む}かう{朝|あさ}のバスです。'},
 usageNote={'sv': 'Man säger ”det är trängsel” eller ”stor trängsel”. Adjektivet trång säger att det finns lite plats, även om det inte är många människor där.',
  'ja': '「det är trängsel（{混|こ}んでいる）」や「stor trängsel（ひどい{混雑|こんざつ}）」のように{言|い}います。{形容詞|けいようし}の trång は、{人|ひと}が{多|おお}くなくても、{場所|ばしょ}が{狭|せま}いことを{表|あらわ}します。'},
 synonyms=[{'senseId': 's.tidsödande.1', 'relation': 'related'}])
reading = ('Runt Medelhavet', [
 'Medelhavet ligger mellan tre världsdelar: Europa, Asien och Afrika. I väster går Gibraltar sund ut till Atlanten. Där är det bara ungefär 14 kilometer mellan Spanien och Marocko. I öster skiljer ett annat sund, Bosporen, Europa från Asien.',
 'Runt Medelhavet är det medelhavsklimat. På sommaren är det varmt och torrt, och på vintern är det milt och regnigt. Därför ser landskapet annorlunda ut än i Sverige. På sluttningarna växer olivlundar och vingårdar, och längs vägarna står höga, smala cypresser.',
 'Där bergen går nära havet finns det lite platt mark. Därför har bönderna länge byggt terrassodlingar i trappsteg på bergssidorna. Låga murar av sten håller kvar jorden när det regnar. Så kan man odla oliver, vindruvor och grönsaker även där marken är brant.',
 'I många byar står vitkalkade hus tätt längs smala gator. Den vita färgen gör att husen inte blir så varma i solen. Vid kusten finns stora hamnstäder som Barcelona, Marseille och Neapel. Där har fartyg kommit och åkt i tusentals år, med handel mellan länderna runt havet.',
 'Venedig är byggt på öar i en lagun. I den gamla staden finns inga bilar, och många som arbetar där bor på fastlandet. Varje morgon kommer tusentals pendlare med tåg, buss och båt. Samtidigt kommer turister, och på sommaren kan det bli stor trängsel på de smala gatorna och broarna. Därför tar staden vissa dagar betalt av turister som bara stannar en dag.'],
 [ch('q1', 'detail', 'Hur långt är det mellan Spanien och Marocko vid Gibraltar sund?', ['Ungefär 14 kilometer', 'Ungefär 140 kilometer', 'Ungefär 4 kilometer', 'Ungefär 40 kilometer'],
     'Där är det bara ungefär 14 kilometer mellan Spanien och Marocko.', 'ジブラルタル{海峡|かいきょう}では、スペインとモロッコの{間|あいだ}は{約|やく}14キロメートルしかありません。'),
  tf('q2', 'inference', 'Utan murarna skulle regnet föra bort jorden från bergssidorna.', True,
     'Låga murar av sten håller kvar jorden när det regnar.', '{低|ひく}い{石垣|いしがき}が、{雨|あめ}のときに{土|つち}が{流|なが}れないようにしています。'),
  ch('q3', 'usage', 'Husen är målade helt vita med kalk. Vilket ord beskriver dem?', ['Vitkalkade', 'Trånga', 'Bruna', 'Höga'],
     'I många byar står vitkalkade hus tätt längs smala gator.', '{石灰|せっかい}で{白|しろ}く{塗|ぬ}った{家|いえ}は「vitkalkade hus（{白壁|しらかべ}の{家|いえ}）」と{言|い}います。'),
  ch('q4', 'inference', 'Varför kan det bli trängsel i Venedig på sommaren?', ['Pendlare och turister kommer till staden samtidigt', 'Det kör för många bilar i den gamla staden', 'Alla som bor där åker hem samtidigt', 'Fartygen stänger gatorna'],
     'Samtidigt kommer turister, och på sommaren kan det bli stor trängsel på de smala gatorna och broarna.', '{通勤者|つうきんしゃ}と{同|おな}じ{時間|じかん}に{観光客|かんこうきゃく}も{来|く}るので、{夏|なつ}は{狭|せま}い{道|みち}や{橋|はし}がとても{混|こ}みます。'),
  tf('q5', 'detail', 'Venedig är byggt på öar i en lagun.', True,
     'Venedig är byggt på öar i en lagun.', 'ベネチアはラグーンの{中|なか}の{島々|しまじま}の{上|うえ}に{作|つく}られた{町|まち}です。')])
conv = ('Ni pratar om landskap och städer vid Medelhavet och jämför med Japan och Sverige.',
 ['Har du varit vid Medelhavet? Vad lade du märke till?', 'Finns det terrassodlingar i Japan? Vad odlar man där?',
  'Hur är det att vara pendlare i en stor stad, tycker du?', 'Vad kan en stad göra när det blir för stor trängsel av turister?'])
fd(1, 'landskap-och-stader-vid-medelhavet', 'Landskap och städer vid Medelhavet', '{地中海|ちちゅうかい}の{風景|ふうけい}と{町|まち}',
   'Lär dig beskriva landskapet, odlingarna och städerna runt Medelhavet och förklara hur klimatet och bergen påverkar hur människor bor och odlar.',
   '{地中海|ちちゅうかい}の{周|まわ}りの{風景|ふうけい}、{畑|はたけ}、{町|まち}について{説明|せつめい}し、{気候|きこう}や{山|やま}が{人々|ひとびと}の{暮|く}らし{方|かた}や{農業|のうぎょう}にどう{影響|えいきょう}するかを{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['geografi', 'medelhavet'])
