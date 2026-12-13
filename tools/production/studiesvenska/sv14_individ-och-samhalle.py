import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from dsl import *
from addsense import set_sense
TAGS[:]=['studiesvenska','samhälle']
# Betydelse som lärs ut först här (kvalitetskontraktet K7: abstrakt B1-ord med symbolbild)
set_sense('s.social.2', collocations=['sociala frågor','sociala problem','sociala medier'],
  explanation={'sv':'Social i den här betydelsen gäller samhället och hur människor lever tillsammans, till exempel sociala problem eller sociala frågor. Det är inte samma sak som att en person är social och tycker om att vara med andra.',
               'ja':'この{意味|いみ}の「social」は、{社会|しゃかい}や、{人々|ひとびと}がどう{一緒|いっしょ}に{暮|く}らしているかに{関|かか}わることです。「sociala problem（{社会問題|しゃかいもんだい}）」「sociala frågor（{社会的|しゃかいてき}な{問題|もんだい}）」のように{言|い}います。{人|ひと}が「social（{社交的|しゃこうてき}）」で、{他人|たにん}と{一緒|いっしょ}にいるのが{好|す}きだという{意味|いみ}とは{違|ちが}います。'})
from vocfix import fix, link
# Strikt ordförråd: modulens ord och deras andra betydelser skrivs om med grundord
fix('s.kulturell.1', expl=('Kulturell används om sådant som en grupp människor delar, till exempel språk, mat, högtider och vanor. Man talar ofta om kulturell bakgrund eller kulturella skillnader.',
  '「kulturell」は、{言葉|ことば}・{食|た}べ{物|もの}・{祝日|しゅくじつ}・{習慣|しゅうかん}など、ある{人々|ひとびと}の{集|あつ}まりが{共通|きょうつう}に{持|も}っているものについて{使|つか}います。「{文化的|ぶんかてき}な{背景|はいけい}」や「{文化的|ぶんかてき}な{違|ちが}い」とよく{言|い}います。'))
fix('s.identitet.1', defSv='Den bild man har av vem man är, till exempel genom språk, familj och land.',
  defJa='{言葉|ことば}や{家族|かぞく}、{国|くに}などからくる、{自分|じぶん}が{何者|なにもの}であるかという{感覚|かんかく}。')
fix('s.identitet.2', defSv='Vem en viss person är, till exempel enligt ett pass.', defJa='パスポートなどからわかる、その{人|ひと}が{誰|だれ}であるか。')
fix('s.norm.1', note=('En regel som ingen har skrivit ner kallas ofta en norm. Norm är ett brett ord för hur man brukar vara och hur andra tycker att man ska vara.',
  '{誰|だれ}も{書|か}き{留|と}めていないきまりは、よく「norm」と{呼|よ}ばれます。「norm」は、ふつうどうふるまうか、ほかの{人|ひと}がどうふるまうべきだと{思|おも}っているかを{表|あらわ}す{広|ひろ}い{言葉|ことば}です。'))
fix('s.värdering.1', note=('Värderingar är det man tycker är viktigt i livet. Stå för är verbet: man står för sina värderingar.',
  '「värderingar」は{人生|じんせい}で{大切|たいせつ}だと{思|おも}うことです。「stå för」は{動詞|どうし}で、「{自分|じぶん}の{価値観|かちかん}を{大切|たいせつ}にする」のように{使|つか}います。'),
  expl=('Värderingar är det som en människa tycker är viktigt, till exempel ärlighet, frihet, familj eller att alla ska ha samma chans. De styr hur man lever och vilka val man gör. Man pratar ofta om värderingar som alla delar i en familj, på en arbetsplats eller i ett samhälle.',
        '「värderingar（{価値観|かちかん}）」は、{正直|しょうじき}さ・{自由|じゆう}・{家族|かぞく}・{誰|だれ}にでも{同|おな}じチャンスがあることなど、その{人|ひと}が{大切|たいせつ}だと{思|おも}うことです。どのように{生|い}き、どんな{選択|せんたく}をするかを{左右|さゆう}します。{家族|かぞく}・{職場|しょくば}・{社会|しゃかい}で{共有|きょうゆう}される{価値観|かちかん}について、よく{話|はな}されます。'))
fix('s.aktör.1', ex={1:('Det finns tre stora aktörer som säljer el i Sverige.','スウェーデンには、{電気|でんき}を{売|う}る{大|おお}きなプレーヤーが{三|みっ}つあります。'),
                    2:('Flera nya aktörer har börjat sälja mat på nätet.','いくつかの{新|あたら}しいプレーヤーが、ネットで{食品|しょくひん}を{売|う}り{始|はじ}めました。')},
  expl=('En aktör är någon som är aktiv och har en roll på ett område, till exempel ett företag, en kommun eller staten. Ordet används mycket i nyheter och i formella texter: stora och små aktörer, privata aktörer.',
        '「aktör」は、{会社|かいしゃ}、{自治体|じちたい}、{国|くに}など、ある{分野|ぶんや}で{活動|かつどう}し、{役割|やくわり}を{持|も}っている{人|ひと}や{組織|そしき}のことです。「stora och små aktörer（{大小|だいしょう}のプレーヤー）」「privata aktörer（{民間|みんかん}の{事業者|じぎょうしゃ}）」のように、ニュースやかたい{文章|ぶんしょう}でよく{使|つか}われます。'))
fix('s.organisation.1', expl=('En organisation är en grupp som har ett mål som alla delar och regler för hur man arbetar. Det kan vara en liten förening eller en stor organisation som FN.',
  '「organisation」は、{共通|きょうつう}の{目標|もくひょう}と{活動|かつどう}のルールを{持|も}つグループです。{小|ちい}さな{会|かい}のこともあれば、{国連|こくれん}のような{大|おお}きな{組織|そしき}のこともあります。'))
fix('s.institution.1', defSv='En viktig och fast del av samhället, till exempel riksdagen, polisen eller en skola.',
  defJa='{議会|ぎかい}、{警察|けいさつ}、{学校|がっこう}など、{社会|しゃかい}の{大切|たいせつ}で{安定|あんてい}した{仕組|しく}み。',
  ex={1:('Skolan och polisen är viktiga institutioner i ett land.','{学校|がっこう}や{警察|けいさつ}は、{国|くに}にとって{大切|たいせつ}な{機関|きかん}です。'),
      2:('I Sverige litar många på institutionerna.','スウェーデンでは、{多|おお}くの{人|ひと}が{社会|しゃかい}の{機関|きかん}を{信頼|しんらい}しています。')},
  expl=('En institution är något i samhället som har funnits länge och som har en tydlig uppgift, till exempel riksdagen, polisen eller skolan. Ordet kan också betyda en del av ett universitet, till exempel institutionen för historia.',
        '「institution」は、{議会|ぎかい}、{警察|けいさつ}、{学校|がっこう}など、{長|なが}く{存在|そんざい}し、はっきりした{役割|やくわり}を{持|も}つ{社会|しゃかい}の{仕組|しく}みのことです。「institutionen för historia（{歴史学科|れきしがっか}）」のように、{大学|だいがく}の{学科|がっか}という{意味|いみ}もあります。'))
link('s.norm.1','s.oskriven-regel.1','s.konventionell.1','s.jantelagen.1')  # K5
link('s.värdering.1','s.övertygelse.1')  # K5
E=[
a('ekonomisk','ekonomiskt ekonomiska ekonomiska','B1',
  s('{経済|けいざい}の、{経済的|けいざいてき}な','Som har med pengar och ekonomi att göra.','お{金|かね}や{経済|けいざい}に{関係|かんけい}がある。',
    'Många studenter har ekonomiska problem.','{多|おお}くの{学生|がくせい}が{経済的|けいざいてき}な{問題|もんだい}を{抱|かか}えています。',
    coll=['ekonomiska problem','ekonomisk hjälp','ekonomisk utveckling'],
    expl=('Ekonomisk beskriver allt som har med pengar att göra, för en person, ett företag eller ett land: ekonomisk hjälp, ekonomisk utveckling. Ordet kan också betyda att något inte kostar mycket, till exempel en ekonomisk bil.',
          '「ekonomisk」は、{個人|こじん}、{会社|かいしゃ}、{国|くに}にとって、お{金|かね}に{関係|かんけい}があることすべてを{表|あらわ}します：「ekonomisk hjälp（{経済的|けいざいてき}な{援助|えんじょ}）」「ekonomisk utveckling（{経済発展|けいざいはってん}）」。「en ekonomisk bil（{経済的|けいざいてき}な{車|くるま}）」のように、あまりお{金|かね}がかからないという{意味|いみ}にもなります。'),
    lab='pengar',order=1),
  s('{経済的|けいざいてき}な、{節約|せつやく}になる','Som inte kostar mycket eller använder lite, till exempel lite bensin.','あまりお{金|かね}がかからない、または{燃料|ねんりょう}などをあまり{使|つか}わない。',
    'Det är mer ekonomiskt att laga mat hemma.','{家|いえ}で{料理|りょうり}するほうが{経済的|けいざいてき}です。',
    lab='billig',lv='B1',order=2),
  inv='SO'),
]
words=['s.individ.1','s.social.2','s.ekonomisk.1','s.kulturell.1','s.identitet.1','s.norm.1','s.värdering.1','s.aktör.1','s.organisation.1','s.institution.1']
reading=('Vem bestämmer hur vi lever?',
 ['På dagens lektion diskuterar gruppen en stor fråga: hur mycket bestämmer individen själv, och hur mycket bestämmer samhället? Karin skriver upp två ord: individ och samhälle.',
  'Sara menar att varje människa påverkas av normer, alltså regler om hur man ska vara som ingen har skrivit ner. – I Sverige är det till exempel en norm att man säger du till alla, säger hon. Det säger något om svenska värderingar, till exempel att alla är lika mycket värda.',
  'Kenji berättar om sin egen identitet. Han känner sig japansk, men efter ett år i Uppsala också lite svensk. – Min kulturella bakgrund präglar mig fortfarande, men jag har också ändrat mig, säger han.',
  'Ali tar upp ekonomiska och sociala frågor. Han menar att många aktörer påverkar en människas liv: staten, kommunen, familjen och olika organisationer. Skolan och polisen är exempel på institutioner som finns för att samhället ska fungera.',
  'Till sist säger Karin att det inte finns något enkelt svar. – Både individen och samhället spelar roll. Det är just därför som ämnet är så intressant.'],
 [ch('q1','detail','Vilken fråga diskuterar gruppen?',['Hur mycket individen och samhället bestämmer','Hur man skriver en lång text','Varför Kenji flyttade till Sverige','Vad polisen gör'],'Hur mycket bestämmer individen själv, och hur mycket bestämmer samhället?','{個人|こじん}と{社会|しゃかい}がそれぞれどれだけ{決|き}めるのか、という{問|と}いです。'),
  ch('q2','usage','Vad är en norm enligt Sara?',['En regel om hur man ska vara som ingen har skrivit ner','En lag som staten har skrivit','En organisation som hjälper människor','Ett ord som Karin skriver upp'],'Sara menar att varje människa påverkas av normer, alltså regler om hur man ska vara som ingen har skrivit ner.','サラによると、{規範|きはん}とは、どうふるまうべきかについての{書|か}かれていない{決|き}まりです。'),
  ch('q3','detail','Vad är, enligt Ali, exempel på institutioner?',['Skolan och polisen','Familjen och vännerna','Kenji och Sara','Tidningar och böcker'],'Skolan och polisen är exempel på institutioner som finns för att samhället ska fungera.','{学校|がっこう}と{警察|けいさつ}が、{社会|しゃかい}の{機関|きかん}の{例|れい}として{挙|あ}げられています。'),
  tf('q4','inference','Kenji tycker att hans identitet inte har förändrats alls i Sverige.',False,'Han känner sig japansk, men efter ett år i Uppsala också lite svensk.','ケンジは{日本人|にほんじん}だと{感|かん}じていますが、ウプサラで{一年|いちねん}{過|す}ごして、{少|すこ}しスウェーデン{人|じん}のようにも{感|かん}じています。'),
  tf('q5','detail','Karin säger att det inte finns något enkelt svar på frågan.',True,'Till sist säger Karin att det inte finns något enkelt svar.','カリンは{最後|さいご}に、{簡単|かんたん}な{答|こた}えはないと{言|い}っています。')])
conv=('Ni pratar om individen och samhället i Sverige och i Japan.',
 ['Vilka normer i Sverige var nya för dig?','Vilka värderingar är viktiga för dig?','Hur har din identitet påverkats av att du lär dig svenska?','Vilka aktörer och organisationer påverkar ditt liv som student?'])
module('individ-och-samhalle','SWC-KUL-07-02-07','{個人|こじん}と{社会|しゃかい}',
 'Du lär dig att tala om hur individen och samhället påverkar varandra, om normer, värderingar och identitet, så att du kan delta i ett seminarium om samhällsfrågor.',
 '{個人|こじん}と{社会|しゃかい}がどのように{影響|えいきょう}し{合|あ}うか、また{規範|きはん}や{価値観|かちかん}、アイデンティティについて{話|はな}す{言葉|ことば}を{学|まな}びます。{社会問題|しゃかいもんだい}についてのゼミに{参加|さんか}できるようになります。',
 'B1',[prev('m.villkor-och-avgransning')],words,reading,conv,E,4867+14)
