import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v3 import *
fix('s.besöksvän.1', synonyms=[{'senseId': 's.volontär.1', 'relation': 'related'}], defSv='En person som utan lön brukar hälsa på någon som är ensam, till exempel en äldre.',
    defJa='{高齢者|こうれいしゃ}など、{孤独|こどく}な{人|ひと}のところを{無報酬|むほうしゅう}で{定期的|ていきてき}に{訪|たず}ねる{人|ひと}。',
    usageNote={
    'sv': 'En besöksvän hjälper till utan lön och kommer för att umgås, inte för att städa eller ge vård. Hemtjänsten är personal från kommunen som gör det praktiska.',
    'ja': '「besöksvän」は{無報酬|むほうしゅう}で{手伝|てつだ}う{人|ひと}で、{掃除|そうじ}や{介護|かいご}ではなく、{一緒|いっしょ}に{過|す}ごすために{来|き}ます。「hemtjänst」は、{実際|じっさい}の{手助|てだす}けをする{自治体|じちたい}のスタッフです。'})
fix('s.känna-sig-behövd.1', examples=[{'sv': 'När hon hjälper sina grannar kan hon känna sig behövd.', 'ja': '{近所|きんじょ}の{人|ひと}を{手伝|てつだ}うと、{彼女|かのじょ}は{自分|じぶん}が{必要|ひつよう}とされていると{感|かん}じられます。'}])
reading = ('Maria mitt i livet', [
 'Maria är 52 år. Hon har två skolbarn hemma och en mamma som är 84 och bor ensam. Maria hjälper sin mamma med mat och läkarbesök, och samtidigt ska barnen till träningen. – Jag är en typisk del av sandwichgenerationen, säger hon och skrattar trött.',
 'Maria ser ungdomlig ut och tränar tre gånger i veckan. I våras bestämde hon sig för att sadla om. Hon har jobbat på bank i tjugo år, men nu vill hon bli lärare. När hon sökte en praktikplats fick hon höra att hon var ”för gammal”. – Det är åldersdiskriminering, säger hon.',
 'Marias bror Per är nyskild. Han bor i en liten lägenhet och träffar barnen varannan vecka. Maria och Per pratar i telefon nästan varje kväll.',
 'Marias mamma har ett litet socialt nätverk. Många av hennes vänner har dött eller flyttat. Men nu kommer en besöksvän från en förening varje torsdag. De dricker kaffe och går en promenad. På fredagar hjälper mamma grannarnas barn med läxan. Grannarna är en regnbågsfamilj med två pappor. – Det är skönt att känna sig behövd, säger hon.',
 ], [
  ch('q1', 'detail', 'Varför säger Maria att hon är en del av sandwichgenerationen?', ['Hon tar hand om både sina barn och sin mamma.', 'Hon äter smörgåsar till lunch.', 'Hon har jobbat på bank.', 'Hon bor med sin bror.'],
     'Maria hjälper sin mamma med mat och läkarbesök, och samtidigt ska barnen till träningen.', '{子|こ}どもと{年|とし}をとった{母親|ははおや}の{両方|りょうほう}の{世話|せわ}をしているからです。'),
  ch('q2', 'usage', 'Vad betyder det att Maria vill sadla om?', ['Hon vill byta till ett helt annat yrke.', 'Hon vill köpa en häst.', 'Hon vill flytta.', 'Hon vill sluta träna.'],
     'I våras bestämde hon sig för att sadla om.', '「sadla om」は、まったく{別|べつ}の{職業|しょくぎょう}に{変|か}わることです。'),
  tf('q3', 'inference', 'Maria tycker att hon blev behandlad orättvist.', True,
     '– Det är åldersdiskriminering, säger hon.', '{年齢|ねんれい}だけで{判断|はんだん}されたので、{不公平|ふこうへい}だと{感|かん}じています。'),
  tf('q4', 'detail', 'Marias mamma har ett stort socialt nätverk.', False,
     'Marias mamma har ett litet socialt nätverk.', 'お{母|かあ}さんの{人|ひと}とのつながりは{小|ちい}さいです。'),
  ch('q5', 'detail', 'Vad gör Marias mamma på fredagar?', ['Hon hjälper grannarnas barn med läxan.', 'Hon går till läkaren.', 'Hon dricker kaffe med besöksvännen.', 'Hon tränar.'],
     'På fredagar hjälper mamma grannarnas barn med läxan.', '{金曜日|きんようび}は{近所|きんじょ}の{子|こ}どもたちの{宿題|しゅくだい}を{手伝|てつだ}います。'),
 ])
conv = ('Ni pratar om familj, ålder och om att ha människor runt sig.',
 ['Känner du någon som är en del av sandwichgenerationen?', 'Vad tycker du om att sadla om mitt i livet?', 'Hur kan man bygga ett socialt nätverk när man blir äldre?', 'Finns det besöksvänner eller något liknande i Japan?'])
v3(211, 'familj-alder-och-sociala-natverk', 'Familj, ålder och sociala nätverk', '{家族|かぞく}、{年齢|ねんれい}、{人|ひと}とのつながり',
   'Lär dig prata om livet mitt i och efter medelåldern: att ta hand om flera generationer, att byta yrke, att behandlas orättvist för sin ålder och att ha människor runt sig.',
   '{中年期|ちゅうねんき}とその{後|あと}の{生活|せいかつ}、つまり{複数|ふくすう}の{世代|せだい}の{世話|せわ}をすること、{転職|てんしょく}、{年齢|ねんれい}による{不公平|ふこうへい}な{扱|あつか}い、{周|まわ}りの{人|ひと}とのつながりについて{話|はな}せるようになります。',
   'B2', reading, conv, tags=['familj', 'ålder', 'människan'])
