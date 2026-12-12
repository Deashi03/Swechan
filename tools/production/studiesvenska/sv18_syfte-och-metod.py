import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from dsl import *
from addsense import add_sense, set_label, set_sense
TAGS[:]=['universitet','forskning']

E=[
v('syfta','1 syftar syftade syftat syfta','B2',
  s('（〜を）{目指|めざ}す、{目的|もくてき}とする','Ha något som mål. Används med till.','あることを{目標|もくひょう}にする。「till」といっしょに{使|つか}う。',
    'Studien syftar till att förstå hur barn lär sig läsa.','その{研究|けんきゅう}は、{子|こ}どもがどのように{読|よ}むことを{学|まな}ぶかを{理解|りかい}することを{目的|もくてき}としています。',
    frame='Kursen|',coll=['syfta till att …','syfta till något'],
    ex2=('Den nya lagen syftade till färre olyckor.','{新|あたら}しい{法律|ほうりつ}は{事故|じこ}を{減|へ}らすことを{目指|めざ}していました。'),
    expl=('Det som något syftar till är det man vill nå med det. Man skriver ofta att en studie, en kurs eller en lag syftar till att göra något. Det är ett formellt sätt att säga vad syftet är. Syfta på betyder något annat: att mena eller tala om något.',
          'あるものが「syfta till」するのは、それによって{達成|たっせい}したいことです。{研究|けんきゅう}や{講座|こうざ}、{法律|ほうりつ}について「syftar till att …（〜を{目的|もくてき}とする）」とよく{書|か}きます。{目的|もくてき}を{述|の}べるかたい{言|い}い{方|かた}です。「syfta på」は{別|べつ}の{意味|いみ}で、あることを{指|さ}して{言|い}うことです。'),
    order=2),
  s('（〜のことを）{指|さ}して{言|い}う','Mena eller tala om något eller någon. Används med på.','あることやある{人|ひと}のことを{言|い}う。「på」といっしょに{使|つか}う。',
    'Vem syftar du på?','だれのことを{言|い}っているのですか。',lab='mena, tala om',lv='B1',order=1,coll=['syfta på något']),
  inv='SO'),
n('tillvägagångssätt','ett tillvägagångssättet tillvägagångssätt tillvägagångssätten','B2',
  s('やり{方|かた}、{手順|てじゅん}','Det sätt som man gör något på, steg för steg.','あることを{行|おこな}うやり{方|かた}。{一歩|いっぽ}ずつの{手順|てじゅん}。',
    'Beskriv ditt tillvägagångssätt så att andra kan göra likadant.','ほかの{人|ひと}が{同|おな}じようにできるように、{自分|じぶん}のやり{方|かた}を{説明|せつめい}してください。',
    coll=['ett nytt tillvägagångssätt','beskriva sitt tillvägagångssätt','välja tillvägagångssätt'],
    ex2=('Vilket tillvägagångssätt är bäst när man ska lära sig nya ord?','{新|あたら}しい{単語|たんご}を{覚|おぼ}えるには、どんなやり{方|かた}がいちばんいいですか。'),
    expl=('Ett tillvägagångssätt är hur man gör något i praktiken: vad man gör först, sedan och sist. I en uppsats beskriver man sitt tillvägagångssätt så att läsaren kan se hur man har arbetat. En metod är ett vanligt sätt att arbeta som många använder; tillvägagångssättet är hur just du gjorde.',
          '「tillvägagångssätt」は、あることを{実際|じっさい}にどう{行|おこな}うか、つまり{最初|さいしょ}に{何|なに}をし、{次|つぎ}に{何|なに}をし、{最後|さいご}に{何|なに}をするかということです。{論文|ろんぶん}では、どう{作業|さぎょう}したかが{読者|どくしゃ}にわかるように、{自分|じぶん}の{手順|てじゅん}を{説明|せつめい}します。「metod（{方法|ほうほう}）」は{多|おお}くの{人|ひと}が{使|つか}う、より{一般的|いっぱんてき}なやり{方|かた}で、「tillvägagångssätt」はあなた{自身|じしん}が{実際|じっさい}にどうやったかです。'),
    syn=[('s.metod.1','near')]),
  inv='SO'),
]
order=['s.syfte.1','syfta','s.studie.1','s.metod.1','s.kvantitativ.1','s.kvalitativ.1','s.undersökning.2','s.genomföra.1','tillvägagångssätt','s.empirisk.1']
passive=set()
words=[(k if k.startswith('s.') else 's.'+k.replace(' ','-')+'.1')+('*' if k in passive else '') for k in order]
reading=('Hur ska vi göra?',[
 'I kursen ska alla göra en liten studie i par. Kenji och Sara vill veta hur studenter från andra länder lär sig svenska utanför lektionerna. – Vad är syftet med er studie? frågar Karin. – Studien syftar till att förstå vad som hjälper mest, svarar Sara.',
 'Sedan måste de välja metod. Karin förklarar skillnaden. En kvantitativ metod handlar om siffror: man ställer samma frågor till många personer och räknar svaren. En kvalitativ metod går mer på djupet: man pratar länge med några få personer och lyssnar på hur de tänker.',
 'Kenji och Sara bestämmer sig för att göra båda. Först gör de en undersökning på nätet med tio frågor. Över hundra studenter svarar. Sedan genomför de fem långa samtal med studenter från olika länder.',
 'Karin vill att de beskriver sitt tillvägagångssätt noga: hur de hittade personerna, vilka frågor de ställde och hur de räknade. – Då kan andra göra samma sak och se om de får samma svar, säger hon.',
 '– Det här blir en empirisk studie, säger Karin. Ni bygger på det ni själva ser och hör, inte bara på vad andra har skrivit. Kenji ser fram emot att börja.'],
 [ch('q1','detail','Vad vill Kenji och Sara ta reda på?',['Hur studenter från andra länder lär sig svenska utanför lektionerna','Hur många studenter som bor i Uppsala','Vilka böcker studenterna läser','Varför svenska är svårt'],'Kenji och Sara vill veta hur studenter från andra länder lär sig svenska utanför lektionerna.','{留学生|りゅうがくせい}が{授業|じゅぎょう}の{外|そと}でどのようにスウェーデン{語|ご}を{学|まな}ぶかを{知|し}りたいと{思|おも}っています。'),
  ch('q2','usage','Vad gör man i en kvalitativ metod?',['Man pratar länge med några få personer','Man räknar svaren från många personer','Man läser bara vad andra har skrivit','Man gör ett test på nätet'],'En kvalitativ metod går mer på djupet: man pratar länge med några få personer och lyssnar på hur de tänker.','{少数|しょうすう}の{人|ひと}と{長|なが}く{話|はな}し、{考|かんが}え{方|かた}を{聞|き}きます。'),
  ch('q3','detail','Hur många samtal genomför Kenji och Sara?',['Fem','Tio','Två','Över hundra'],'Sedan genomför de fem långa samtal med studenter från olika länder.','{長|なが}い{会話|かいわ}を{五|いつ}つ{行|おこな}います。'),
  tf('q4','cause','Karin vill att de beskriver hur de har arbetat, så att andra kan göra samma sak.',True,'Då kan andra göra samma sak och se om de får samma svar, säger hon.','ほかの{人|ひと}が{同|おな}じことをして、{同|おな}じ{答|こた}えが{出|で}るか{確|たし}かめられるようにするためです。'),
  tf('q5','inference','Studien bygger bara på vad andra har skrivit.',False,'Ni bygger på det ni själva ser och hör, inte bara på vad andra har skrivit.','{自分|じぶん}たちが{見|み}たり{聞|き}いたりしたことに{基|もと}づいています。')])
conv=('Ni planerar en liten studie om något i er vardag.',
 ['Vad skulle du vilja undersöka, och vad är syftet?','Skulle du välja en kvantitativ eller en kvalitativ metod? Varför?','Vilka frågor skulle du ställa?','Varför är det viktigt att beskriva sitt tillvägagångssätt?'])
module('syfte-och-metod','SWC-KUL-07-03-04','{目的|もくてき}と{方法|ほうほう}',
 'Hur man berättar vad en studie vill ta reda på och hur den görs: att formulera ett syfte, att skilja mellan att räkna och att lyssna på djupet och att beskriva sitt arbete steg för steg.',
 '{研究|けんきゅう}が{何|なに}を{明|あき}らかにしたいのか、どのように{行|おこな}われるのかの{説明|せつめい}のしかたを{学|まな}びます。{目的|もくてき}を{述|の}べること、{数|かず}を{数|かぞ}える{方法|ほうほう}と{深|ふか}く{話|はなし}を{聞|き}く{方法|ほうほう}の{違|ちが}い、そして{作業|さぎょう}を{一歩|いっぽ}ずつ{説明|せつめい}することがわかります。',
 'B2',[prev('m.ifragasatta-och-nyansera')],words,reading,conv,E,4867+18)
