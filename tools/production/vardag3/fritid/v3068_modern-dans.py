import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v3 import *
fix('s.danssko.1', defSv='En lätt sko som är mjuk under foten och som man har när man dansar.')

reading = ('En kväll på Dansens hus', [
 'Sara har två biljetter till en dansföreställning på Dansens hus i Stockholm och frågar om Kenji vill följa med. ”Det är modern dans”, säger hon. ”Ett danskompani från Göteborg.” Kenji har bara sett balett på tv, men han säger ja.',
 'Scenen är nästan tom. Sex dansare kommer in, alla barfota och i enkla grå kläder. Det finns ingen musik i början. Man hör bara hur de andas. Sedan börjar en långsam, graciös rörelse som går från dansare till dansare, som en våg.',
 'Dansarna faller mot golvet, rullar och reser sig igen. De bär varandra och leker med kroppens tyngd. Ibland står en dansare helt stilla, och bara händerna rör sig. Plötsligt tar en annan dansare ett stort språng över hela scenen. Deras kroppsspråk är så uttrycksfullt att Kenji nästan hör vad de säger.',
 'Efteråt, på vägen hem, säger Kenji: ”Jag förstod inte riktigt vad det handlade om. Det var väldigt abstrakt och experimentellt.” Sara skrattar. ”Det finns inget rätt svar. Var och en gör sin egen tolkning. Vad kände du?” Kenji tänker efter. ”Lugn. Och lite sorg.”',
 'I juni tar Sara med Kenji till en dansbana vid en sjö. Där dansar man vals och bugg till ett band. Kenji har köpt nya dansskor, men han trampar ändå Sara på fötterna. – Det känns frigörande att bara dansa utan att tänka, säger han och skrattar.',
 ], [
  ch('q1', 'detail', 'Vad hör publiken i början av föreställningen?', ['Bara hur dansarna andas', 'Ett stort band', 'En kör', 'Publiken som klappar'],
     'Det finns ingen musik i början. Man hör bara hur de andas.', '{初|はじ}めは{音楽|おんがく}がなく、ダンサーの{息|いき}の{音|おと}だけが{聞|き}こえます。'),
  ch('q2', 'detail', 'Vad har dansarna på sig?', ['Barfota och i enkla grå kläder', 'I vita tutuer', 'I kostym och klänning', 'I röda kläder och skor'],
     'Sex dansare kommer in, alla barfota och i enkla grå kläder.', '{全員|ぜんいん}{裸足|はだし}で、シンプルなグレーの{服|ふく}を{着|き}ています。'),
  ch('q3', 'usage', 'Vad menar Sara med att var och en gör sin egen tolkning?', ['Att alla får förstå föreställningen på sitt eget sätt', 'Att alla måste läsa programmet', 'Att dansarna improviserade allt', 'Att föreställningen var för lång'],
     'Det finns inget rätt svar. Var och en gör sin egen tolkning.', '{正解|せいかい}はなく、{一人|ひとり}ひとりが{自分|じぶん}なりに{理解|りかい}してよい、という{意味|いみ}です。'),
  tf('q4', 'detail', 'Kenji förstod genast vad föreställningen handlade om.', False,
     'Jag förstod inte riktigt vad det handlade om.', 'ケンジはよくわからなかったと{言|い}っています。'),
  tf('q5', 'inference', 'Kenji dansar perfekt på dansbanan.', False,
     'Kenji har köpt nya dansskor, men han trampar ändå Sara på fötterna.', '{新|あたら}しいダンスシューズを{買|か}いましたが、それでもサラの{足|あし}を{踏|ふ}んでしまいます。'),
 ])
conv = ('Ni pratar om modern dans och om att se och göra konst som är svår att förstå.',
 ['Har du sett modern dans? Vad tyckte du?', 'Måste en föreställning ha en berättelse för att vara bra?', 'Har du dansat på en dansbana? Hur var det?', 'Finns det en modern dansform från Japan som du kan berätta om?'])
v3(68, 'modern-dans', 'Modern dans', 'モダンダンス',
   'Lär dig tala om modern dans och om att gå på en dansföreställning: hur dansarna rör sig, hur man beskriver en föreställning som är svår att förstå och hur det känns att dansa själv.',
   'モダンダンスとダンス{公演|こうえん}について、ダンサーの{動|うご}き、わかりにくい{公演|こうえん}の{言|い}い{表|あらわ}し{方|かた}、{自分|じぶん}で{踊|おど}るときの{気持|きも}ちを{話|はな}せるようになります。',
   'B1', reading, conv, tags=['dans', 'kultur', 'fritid'],
   factSources=[{'text': 'Dansens hus i Stockholm är en scen för dans.', 'source': 'Dansens hus, dansenshus.se', 'checked': '2026-11-26', 'recheck': 'årligen'}])
