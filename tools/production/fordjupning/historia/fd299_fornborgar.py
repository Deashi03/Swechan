import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
fix('s.fornborg.1', defSv='En mycket gammal borg från tiden före medeltiden, ofta bara en låg mur av sten eller jord på en höjd.',
    explanation={'sv': 'En fornborg är en mycket gammal borg från järnåldern, alltså från tiden före medeltiden. Oftast finns bara en låg mur av sten kvar, byggd runt toppen av en hög backe eller ett berg. Man tror att människor flydde dit med sina djur när det var fara. I Sverige finns många fornborgar.',
    'ja': '「fornborg」は{鉄器時代|てっきじだい}、つまり{中世|ちゅうせい}より{前|まえ}の、とても{古|ふる}い{城|しろ}です。たいてい{高|たか}い{丘|おか}や{山|やま}の{頂上|ちょうじょう}のまわりに{築|きず}かれた{低|ひく}い{石|いし}の{壁|かべ}だけが{残|のこ}っています。{危険|きけん}なとき、{人々|ひとびと}は{動物|どうぶつ}とともにそこへ{逃|に}げたと{考|かんが}えられています。スウェーデンには{多|おお}くの{古代|こだい}の{砦|とりで}があります。'})
fix('s.befästning.1', explanation={'sv': 'En befästning är allt som byggs för att göra en plats lättare att försvara: murar, torn, vallar och portar. En stad eller en borg kunde ha starka befästningar. En befästning gör alltså en plats starkare mot anfall.',
    'ja': '「befästning」は、ある{場所|ばしょ}を{守|まも}りやすくするために{作|つく}られるもの、つまり{壁|かべ}、{塔|とう}、{土手|どて}、{門|もん}などすべてを{指|さ}します。{町|まち}や{城|しろ}は{強|つよ}い{防御施設|ぼうぎょしせつ}を{持|も}つことがありました。つまり{防御施設|ぼうぎょしせつ}は、{攻撃|こうげき}に{対|たい}してその{場所|ばしょ}を{強|つよ}くするものです。'})
reading = ('Borgar från järnåldern', [
 'Långt innan de första medeltida borgarna byggdes fanns det borgar i Sverige. De kallas fornborgar och är från järnåldern. I hela landet finns mer än tusen sådana platser. De flesta ligger på krönet av ett berg eller en hög backe, där det var svårt för en fiende att komma upp.',
 'I dag ser man oftast bara en låg stenvall som går runt toppen av berget. När borgen användes var vallen mycket högre, och ibland stod det en vägg av trä ovanpå. Vallen byggdes bara där man kunde ta sig upp. Där berget var brant behövdes ingen befästning.',
 'Många fornborgar byggdes eller användes under folkvandringstiden, åren omkring 400 till 550. Då flyttade många folk i Europa, och det var en orolig tid även i Norden. På Öland finns flera ringborgar från den tiden. De är helt runda och har en hög mur av sten runt om. Inne i ringen stod husen i rader.',
 'Varför byggde man fornborgarna? De flesta forskare tror att de var en tillflykt. När fienden kom flydde människorna i bygden dit med sina djur och det de ägde. Andra fornborgar kan ha varit platser där man samlades till fester eller handel.',
 'En sak hade nästan alla fornborgar gemensamt: man kunde se långt från dem. Från krönet kunde man överblicka vägar, sjöar och vatten, och därför såg man fienden i tid. I dag är många fornborgar fina platser för en promenad med utsikt.',
 ], [
  ch('q1', 'detail', 'Var ligger de flesta fornborgar?', ['På krönet av ett berg eller en hög backe', 'Vid havet', 'Mitt i en stad', 'Under marken'],
     'De flesta ligger på krönet av ett berg eller en hög backe, där det var svårt för en fiende att komma upp.', 'ほとんどは、{敵|てき}が{登|のぼ}りにくい{山|やま}や{高|たか}い{丘|おか}の{頂上|ちょうじょう}にあります。'),
  tf('q2', 'detail', 'Man byggde vallen runt hela berget, även där det var brant.', False,
     'Vallen byggdes bara där man kunde ta sig upp.', '{塁|るい}は、{登|のぼ}ることのできる{場所|ばしょ}にだけ{築|きず}かれました。'),
  ch('q3', 'usage', 'Hur ser en ringborg ut?', ['Den är helt rund och har en hög mur runt om', 'Den har ett högt torn i mitten', 'Den är byggd av trä', 'Den ligger under vatten'],
     'De är helt runda och har en hög mur av sten runt om.', '{環状|かんじょう}の{城|しろ}は{完全|かんぜん}に{丸|まる}く、まわりを{高|たか}い{石|いし}の{壁|かべ}が{囲|かこ}んでいます。'),
  ch('q4', 'inference', 'Vad tror de flesta forskare att fornborgarna användes till?', ['En plats dit människorna flydde när fienden kom', 'Ett hem för kungen', 'En kyrka', 'En plats för att odla mat'],
     'De flesta forskare tror att de var en tillflykt.', 'ほとんどの{研究者|けんきゅうしゃ}は、それが{避難場所|ひなんばしょ}だったと{考|かんが}えています。'),
  tf('q5', 'inference', 'Utsikten från fornborgen var viktig för försvaret.', True,
     'Från krönet kunde man överblicka vägar, sjöar och vatten, och därför såg man fienden i tid.', '{頂上|ちょうじょう}から{道|みち}や{湖|みずうみ}を{見渡|みわた}せたので、{敵|てき}を{早|はや}めに{見|み}つけることができました。'),
 ])
conv = ('Ni pratar om fornborgar och gamla platser i naturen.',
 ['Har du besökt en fornborg eller en gammal borg på ett berg?', 'Finns det liknande platser från gamla tider i Japan?', 'Vad tror du att människorna i bygden kände när de flydde till fornborgen?', 'Varför tror du att så många fornborgar byggdes under en orolig tid?'])
fd(299, 'fornborgar', 'Fornborgar', '{古代|こだい}の{山城|やまじろ}',
   'Lär dig berätta om Sveriges fornborgar från järnåldern, hur de var byggda och vad de användes till. Du kan också förklara på svenska varför de ofta ligger högt i landskapet.',
   'スウェーデンの{鉄器時代|てっきじだい}の{古代|こだい}の{山城|やまじろ}について、どのように{造|つく}られ、{何|なに}に{使|つか}われたかを{説明|せつめい}できるようになります。また、それらがよく{高|たか}い{場所|ばしょ}にある{理由|りゆう}を、スウェーデン{語|ご}で{話|はな}せるようになります。',
   'C1', reading, conv, tags=['historia', 'järnålder', 'arkeologi'])
