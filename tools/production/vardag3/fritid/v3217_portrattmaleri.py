import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v3 import *
fix('s.naturtrogen.1', defSv='Som ser ut precis som i verkligheten, utan att något är ändrat.',
    defJa='{何|なに}も{変|か}えずに、{実物|じつぶつ}そのままに{見|み}える。',
    explanation={
    'sv': 'En naturtrogen bild visar personen eller saken precis som den är, med alla fel. Ett porträtt som får personen att se bättre ut än i verkligheten är inte naturtroget, och en karikatyr överdriver med flit. Ordet används också om färger och ljud: naturtrogna färger.',
    'ja': '「naturtrogen」な{絵|え}は、{人|ひと}や{物|もの}を、{欠点|けってん}も{含|ふく}めてそのままに{描|えが}きます。{実際|じっさい}よりよく{見|み}せる{肖像画|しょうぞうが}は naturtrogen ではなく、カリカチュアはわざと{大|おお}げさに{描|か}きます。{色|いろ}や{音|おと}にも{使|つか}います：「naturtrogna färger（{自然|しぜん}な{色|いろ}）」。'})
reading = ('Naoko målar mormor', [
 'Naoko går en kurs där man målar porträtt. – Ett porträtt ska inte bara likna personen. Det ska också visa vem hon är, säger kursledaren Anders. Den första uppgiften är ett självporträtt. Naoko sitter framför en spegel i tre timmar och studerar sina egna ansiktsdrag.',
 'Det svåraste är hudtonen. Naoko blandar gult, rött, vitt och lite blått tills färgen ser levande ut. Sedan målar hon de små linjerna runt ögonen. – Var inte rädd för dem, säger Anders. De visar att du skrattar mycket.',
 'Nästa uppdrag är att måla någon annan. Naokos mormor är på besök från Osaka, och hon vill gärna sitta modell. Naoko sätter henne vid fönstret, där ljuset är mjukt. Hon målar en bröstbild av mormor i profil och försöker fånga hennes blick och den glada minen hon har när hon tittar på sina barnbarn.',
 'En helg åker kursen till Gripsholms slott i Mariefred. Där finns Statens porträttsamling med flera tusen porträtt av kungar, drottningar och andra kända svenskar. Många är målade av hovmålare, konstnärer som arbetade för kungen. – Hovmålarna fick ofta göra kungen lite finare än han var, berättar guiden. Han skulle se stark och vacker ut.',
 'Hemma visar Naoko porträttet för mormor. – Det är naturtroget, säger mormor och skrattar. Men lite finare än i verkligheten hade jag gärna fått vara! Naokos lillebror ritar en karikatyr av mormor med jättestora glasögon, och den sätter mormor upp på kylskåpet.'],
 [ch('q1', 'detail', 'Vad är den första uppgiften på kursen?', ['Ett självporträtt', 'Ett porträtt av mormor', 'En karikatyr', 'En bild av ett slott'],
     'Den första uppgiften är ett självporträtt.', '{最初|さいしょ}の{課題|かだい}は{自画像|じがぞう}です。'),
  ch('q2', 'detail', 'Vad tycker Naoko är svårast?', ['Hudtonen', 'Ögonen', 'Bakgrunden', 'Håret'],
     'Det svåraste är hudtonen.', 'いちばん{難|むずか}しいのは{肌|はだ}の{色|いろ}です。'),
  ch('q3', 'usage', 'Hur syns mormor på bilden när Naoko målar henne i profil?', ['Från sidan', 'Rakt framifrån', 'Bakifrån', 'Med hela kroppen'],
     'Hon målar en bröstbild av mormor i profil och försöker fånga hennes blick och den glada minen hon har när hon tittar på sina barnbarn.', '「i profil」は{横|よこ}から{見|み}た{姿|すがた}です。'),
  tf('q4', 'detail', 'Hovmålarna målade alltid kungen precis som han såg ut.', False,
     '– Hovmålarna fick ofta göra kungen lite finare än han var, berättar guiden.', '{宮廷画家|きゅうていがか}はよく{王|おう}を{実際|じっさい}より{立派|りっぱ}に{描|か}きました。'),
  tf('q5', 'inference', 'Mormor tycker att porträttet liknar henne.', True,
     '– Det är naturtroget, säger mormor och skrattar.', '{祖母|そぼ}は「{実物|じつぶつ}そっくりだ」と{言|い}っています。')])
conv = ('Ni pratar om porträtt och om att bli målad eller tecknad.',
 ['Vem skulle du vilja måla ett porträtt av? Varför?', 'Tycker du att ett porträtt ska vara naturtroget eller lite finare än verkligheten?',
  'Har du suttit modell eller blivit tecknad som karikatyr?', 'Vilket känt porträtt tycker du om?'])
v3(217, 'portrattmaleri', 'Porträttmåleri', '{肖像画|しょうぞうが}',
   'Lär dig prata om att måla och titta på porträtt: hur man fångar ett ansikte och en blick, hur det går till att sitta modell och hur ett porträtt kan vara naturtroget eller roligt.',
   '{肖像画|しょうぞうが}を{描|か}いたり{見|み}たりすることについて、{顔|かお}やまなざしのとらえ{方|かた}、モデルになるときの{流|なが}れ、{肖像画|しょうぞうが}が{写実的|しゃじつてき}にもおもしろくもなることを{話|はな}せるようになります。',
   'B1', reading, conv, tags=['konst', 'måleri', 'kultur'])
