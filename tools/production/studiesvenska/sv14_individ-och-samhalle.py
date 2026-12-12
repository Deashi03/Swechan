import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from dsl import *
from addsense import set_sense
TAGS[:]=['studiesvenska','samhälle']
# Betydelse som lärs ut först här (kvalitetskontraktet K7: abstrakt B1-ord med symbolbild)
set_sense('s.social.2', collocations=['sociala frågor','sociala problem','sociala medier'],
  explanation={'sv':'Social i den här betydelsen handlar om samhället och om hur människor lever tillsammans, till exempel sociala problem eller sociala frågor. Det är inte samma sak som att en person är social och tycker om att vara med andra.',
               'ja':'この{意味|いみ}の「social」は、{社会|しゃかい}や、{人々|ひとびと}がどう{一緒|いっしょ}に{暮|く}らしているかに{関|かか}わることです。「sociala problem（{社会問題|しゃかいもんだい}）」「sociala frågor（{社会的|しゃかいてき}な{問題|もんだい}）」のように{言|い}います。{人|ひと}が「social（{社交的|しゃこうてき}）」で、{他人|たにん}と{一緒|いっしょ}にいるのが{好|す}きだという{意味|いみ}とは{違|ちが}います。'})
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
 ['På dagens seminarium diskuterar gruppen en stor fråga: hur mycket bestämmer individen själv, och hur mycket bestämmer samhället? Karin skriver två ord på tavlan: individ och samhälle.',
  'Sara menar att varje människa påverkas av normer, alltså oskrivna regler om hur man ska vara. – I Sverige är det till exempel en norm att man säger du till alla, säger hon. Det säger något om svenska värderingar, till exempel att alla är lika mycket värda.',
  'Kenji berättar om sin egen identitet. Han känner sig japansk, men efter ett år i Uppsala också lite svensk. – Min kulturella bakgrund präglar mig fortfarande, men jag har också ändrat mig, säger han.',
  'Ali tar upp ekonomiska och sociala frågor. Han menar att många aktörer påverkar en människas liv: staten, kommunen, familjen och olika organisationer. Skolan och domstolarna är exempel på institutioner som finns för att samhället ska fungera.',
  'Till sist säger Karin att det inte finns något enkelt svar. – Både individen och samhället spelar roll. Det är just därför som ämnet är så intressant.'],
 [ch('q1','detail','Vilken fråga diskuterar gruppen?',['Hur mycket individen och samhället bestämmer','Hur man skriver en uppsats','Varför Kenji flyttade till Sverige','Vad en domstol gör'],'Hur mycket bestämmer individen själv, och hur mycket bestämmer samhället?','{個人|こじん}と{社会|しゃかい}がそれぞれどれだけ{決|き}めるのか、という{問|と}いです。'),
  ch('q2','usage','Vad är en norm enligt Sara?',['En oskriven regel om hur man ska vara','En lag som staten har skrivit','En organisation som hjälper människor','Ett ord på tavlan'],'Sara menar att varje människa påverkas av normer, alltså oskrivna regler om hur man ska vara.','サラによると、{規範|きはん}とは、どうふるまうべきかについての{書|か}かれていない{決|き}まりです。'),
  ch('q3','detail','Vad är, enligt Ali, exempel på institutioner?',['Skolan och domstolarna','Familjen och vännerna','Kenji och Sara','Tidningar och böcker'],'Skolan och domstolarna är exempel på institutioner som finns för att samhället ska fungera.','{学校|がっこう}と{裁判所|さいばんしょ}が、{社会|しゃかい}の{機関|きかん}の{例|れい}として{挙|あ}げられています。'),
  tf('q4','inference','Kenji tycker att hans identitet inte har förändrats alls i Sverige.',False,'Han känner sig japansk, men efter ett år i Uppsala också lite svensk.','ケンジは{日本人|にほんじん}だと{感|かん}じていますが、ウプサラで{一年|いちねん}{過|す}ごして、{少|すこ}しスウェーデン{人|じん}のようにも{感|かん}じています。'),
  tf('q5','detail','Karin säger att det inte finns något enkelt svar på frågan.',True,'Till sist säger Karin att det inte finns något enkelt svar.','カリンは{最後|さいご}に、{簡単|かんたん}な{答|こた}えはないと{言|い}っています。')])
conv=('Ni pratar om individen och samhället i Sverige och i Japan.',
 ['Vilka normer i Sverige var nya för dig?','Vilka värderingar är viktiga för dig?','Hur har din identitet påverkats av att du lär dig svenska?','Vilka aktörer och organisationer påverkar ditt liv som student?'])
module('individ-och-samhalle','SWC-KUL-07-02-07','{個人|こじん}と{社会|しゃかい}',
 'Du lär dig att tala om hur individen och samhället påverkar varandra, om normer, värderingar och identitet, så att du kan delta i ett seminarium om samhällsfrågor.',
 '{個人|こじん}と{社会|しゃかい}がどのように{影響|えいきょう}し{合|あ}うか、また{規範|きはん}や{価値観|かちかん}、アイデンティティについて{話|はな}す{言葉|ことば}を{学|まな}びます。{社会問題|しゃかいもんだい}についてのゼミに{参加|さんか}できるようになります。',
 'B1',[prev('m.villkor-och-avgransning')],words,reading,conv,E,4867+14)
