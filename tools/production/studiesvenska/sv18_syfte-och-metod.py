import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from dsl import *
from addsense import add_sense, set_label, set_sense
TAGS[:]=['universitet','forskning']

# Strict vocabulary: senses taught here, texts in core words + earlier modules (and earlier words of this module).
set_sense('s.syfte.1',defSv='Det som man vill nå med något. Varför något görs.',
  explanation={'sv':'Syftet är målet med något, till exempel med ett möte eller en lag. När man tolkar en lag som inte är tydlig, frågar man ofta vilket syfte politikerna hade med den. Uttrycket i syfte att betyder för att.',
    'ja':'「syfte」は、{会議|かいぎ}や{法律|ほうりつ}など、{何|なに}かの{目標|もくひょう}です。はっきりしない{法律|ほうりつ}を{解釈|かいしゃく}するときは、{法律|ほうりつ}を{作|つく}った{政治家|せいじか}たちにどんな{目的|もくてき}があったかをよく{考|かんが}えます。「i syfte att」は「〜するために」という{意味|いみ}です。'})
set_sense('s.studie.1',defSv='Ett vetenskapligt arbete där man tar reda på något om en viss sak.',defJa='ある{事柄|ことがら}について{何|なに}かを{明|あき}らかにする{科学的|かがくてき}な{研究|けんきゅう}。',
  explanation={'sv':'En studie är ett vetenskapligt arbete där man tar reda på något, ofta med ett tydligt mål. Man säger att en studie visar något eller att forskare gör en studie. I nyheter hör man ofta: En ny studie visar att … Man säger en studie och flera studier.',
    'ja':'「studie」は、はっきりした{目的|もくてき}をもって{何|なに}かを{明|あき}らかにする{科学的|かがくてき}な{研究|けんきゅう}です。「en studie visar（{研究|けんきゅう}が{示|しめ}している）」「göra en studie（{研究|けんきゅう}をする）」のように{使|つか}います。ニュースでは「En ny studie visar att …（{新|あたら}しい{研究|けんきゅう}によると…）」とよく{言|い}います。「en studie」「flera studier」のように{使|つか}います。'})
set_sense('s.metod.1',explanation={'sv':'I en vetenskaplig artikel finns en del om metod, där forskarna berättar exakt hur de har gjort. Då kan andra göra på samma sätt och se om de får samma resultat. Man talar också om metoder i vardagen, till exempel en bra metod för att lära sig ord.',
  'ja':'{学術論文|がくじゅつろんぶん}には{方法|ほうほう}についての{部分|ぶぶん}があり、{研究者|けんきゅうしゃ}がどのように{調|しら}べたかを{正確|せいかく}に{書|か}きます。そうすれば、{他|ほか}の{人|ひと}も{同|おな}じやり{方|かた}で{調|しら}べて、{同|おな}じ{結果|けっか}になるか{確|たし}かめられます。{日常|にちじょう}でも、たとえば{単語|たんご}を{覚|おぼ}えるいい{方法|ほうほう}のように metod と{言|い}います。'})
set_sense('s.kvantitativ.1',defSv='Som gäller hur mycket eller hur många, och som man kan räkna och visa med siffror.',
  explanation={'sv':'En kvantitativ studie har många personer som är med, och resultaten visas med siffror, tabeller och diagram. Man kan till exempel fråga tusen personer och räkna hur många procent som svarar ja.',
    'ja':'{量的研究|りょうてきけんきゅう}は{参加|さんか}する{人|ひと}が{多|おお}く、{結果|けっか}を{数字|すうじ}、{表|ひょう}、グラフで{示|しめ}します。たとえば1000{人|にん}に{聞|き}いて、{何|なん}パーセントが「はい」と{答|こた}えたかを{数|かぞ}えます。'})
set_sense('s.kvalitativ.1',examples=[
  {'sv':'Hon gjorde en kvalitativ studie med tolv långa samtal.','ja':'{彼女|かのじょ}は12{回|かい}の{長|なが}い{会話|かいわ}による{質的研究|しつてきけんきゅう}を{行|おこな}いました。'},
  {'sv':'Kvalitativa metoder tar lång tid.','ja':'{質的|しつてき}な{方法|ほうほう}は{時間|じかん}がかかります。'}],
  explanation={'sv':'En kvalitativ studie har ofta få personer som är med, men man pratar länge med var och en. Målet är att förstå hur människor tänker och känner om något, inte att räkna procent. Ordet har alltså inget med bra eller dåligt att göra.',
    'ja':'{質的研究|しつてきけんきゅう}は{参加|さんか}する{人|ひと}が{少|すく}ないことが{多|おお}いですが、{一人一人|ひとりひとり}と{長|なが}く{話|はな}します。{目的|もくてき}はパーセントを{数|かぞ}えることではなく、{人|ひと}が{何|なに}かについてどう{考|かんが}え、どう{感|かん}じているかを{理解|りかい}することです。つまり、この{語|ご}はよい{悪|わる}いという{意味|いみ}とは{関係|かんけい}ありません。'})
set_sense('s.empirisk.1',examples=[
  {'sv':'Det finns empiriskt stöd för teorin.','ja':'その{理論|りろん}には{実証的|じっしょうてき}な{裏付|うらづ}けがあります。'},
  {'sv':'Teorin har testats empiriskt i flera länder.','ja':'その{理論|りろん}はいくつかの{国|くに}で{実証的|じっしょうてき}に{検証|けんしょう}されています。'}],
  explanation={'sv':'En empirisk studie bygger på uppgifter som man har samlat in, till exempel genom långa samtal, frågor på nätet eller genom att mäta saker. Motsatsen är en studie där man bara arbetar med idéer och texter.',
    'ja':'{実証的|じっしょうてき}な{研究|けんきゅう}は、{長|なが}い{会話|かいわ}やネットでの{質問|しつもん}、{測定|そくてい}などで{集|あつ}めた{情報|じょうほう}にもとづいています。{反対|はんたい}は、{考|かんが}えや{文章|ぶんしょう}だけを{扱|あつか}う{研究|けんきゅう}です。'})

E=[
v('syfta','1 syftar syftade syftat syfta','B2',
  s('（〜を）{目指|めざ}す、{目的|もくてき}とする','Ha något som mål. Används med till.','あることを{目標|もくひょう}にする。「till」といっしょに{使|つか}う。',
    'Kursen syftar till att lära studenterna att skriva bättre.','その{講座|こうざ}は、{学生|がくせい}がもっと{上手|じょうず}に{書|か}けるようになることを{目的|もくてき}としています。',
    frame='Kursen|',coll=['syfta till att …','syfta till något'],
    ex2=('Den nya lagen syftade till att färre skulle skada sig i trafiken.','{新|あたら}しい{法律|ほうりつ}は、{交通|こうつう}でけがをする{人|ひと}を{減|へ}らすことを{目指|めざ}していました。'),
    expl=('Det som något syftar till är det man vill nå med det. Man skriver ofta att en text, en kurs eller en lag syftar till att göra något. Det är ett formellt sätt att säga vad syftet är. Syfta på betyder något annat: att mena eller tala om något.',
          'あるものが「syfta till」するのは、それによって{達成|たっせい}したいことです。{文章|ぶんしょう}や{講座|こうざ}、{法律|ほうりつ}について「syftar till att …（〜を{目的|もくてき}とする）」とよく{書|か}きます。{目的|もくてき}を{述|の}べるかたい{言|い}い{方|かた}です。「syfta på」は{別|べつ}の{意味|いみ}で、あることを{指|さ}して{言|い}うことです。'),
    order=2),
  s('（〜のことを）{指|さ}して{言|い}う','Mena eller tala om något eller någon. Används med på.','あることやある{人|ひと}のことを{言|い}う。「på」といっしょに{使|つか}う。',
    'Vem syftar du på?','だれのことを{言|い}っているのですか。',lab='mena, tala om',lv='B1',order=1,coll=['syfta på något']),
  inv='SO'),
n('tillvägagångssätt','ett tillvägagångssättet tillvägagångssätt tillvägagångssätten','B2',
  s('やり{方|かた}、{手順|てじゅん}','Det sätt som man gör något på, steg för steg.','あることを{行|おこな}うやり{方|かた}。{一歩|いっぽ}ずつの{手順|てじゅん}。',
    'Beskriv ditt tillvägagångssätt så att andra kan göra likadant.','ほかの{人|ひと}が{同|おな}じようにできるように、{自分|じぶん}のやり{方|かた}を{説明|せつめい}してください。',
    coll=['ett nytt tillvägagångssätt','beskriva sitt tillvägagångssätt','välja tillvägagångssätt'],
    ex2=('Vilket tillvägagångssätt är bäst när man ska lära sig nya ord?','{新|あたら}しい{単語|たんご}を{覚|おぼ}えるには、どんなやり{方|かた}がいちばんいいですか。'),
    expl=('Ett tillvägagångssätt är hur man gör något i verkligheten: vad man gör först, sedan och sist. I en vetenskaplig text beskriver man sitt tillvägagångssätt så att den som läser kan se hur man har arbetat. En metod är ett vanligt sätt att arbeta som många använder; tillvägagångssättet är hur just du gjorde.',
          '「tillvägagångssätt」は、あることを{実際|じっさい}にどう{行|おこな}うか、つまり{最初|さいしょ}に{何|なに}をし、{次|つぎ}に{何|なに}をし、{最後|さいご}に{何|なに}をするかということです。{学術的|がくじゅつてき}な{文章|ぶんしょう}では、どう{作業|さぎょう}したかが{読|よ}む{人|ひと}にわかるように、{自分|じぶん}の{手順|てじゅん}を{説明|せつめい}します。「metod（{方法|ほうほう}）」は{多|おお}くの{人|ひと}が{使|つか}う、より{一般的|いっぱんてき}なやり{方|かた}で、「tillvägagångssätt」はあなた{自身|じしん}が{実際|じっさい}にどうやったかです。'),
    syn=[('s.metod.1','near')]),
  inv='SO'),
]
order=['s.syfte.1','syfta','s.studie.1','s.metod.1','s.kvantitativ.1','s.kvalitativ.1','s.undersökning.2','s.genomföra.1','tillvägagångssätt','s.empirisk.1']
passive=set()
words=[(k if k.startswith('s.') else 's.'+k.replace(' ','-')+'.1')+('*' if k in passive else '') for k in order]
reading=('Hur ska vi göra?',[
 'I kursen ska alla göra en liten studie två och två. Kenji och Sara vill veta hur studenter från andra länder lär sig svenska utanför lektionerna. – Vad är syftet med er studie? frågar Karin. – Studien syftar till att förstå vad som hjälper mest, svarar Sara.',
 'Sedan måste de välja metod. Karin förklarar skillnaden. En kvantitativ metod bygger på siffror: man ställer samma frågor till många personer och räknar svaren. En kvalitativ metod går mer på djupet: man pratar länge med några få personer och lyssnar på hur de tänker.',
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
