import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v4 import *
fix('s.löparbana.1', defSv='En lång och rund bana för löpning på en idrottsplats. Den är indelad i smala delar bredvid varandra, en för varje löpare.',
    defJa='{競技場|きょうぎじょう}にある、いくつものレーンに{分|わ}かれた、{長|なが}く{丸|まる}い{形|かたち}のランニングコース。')

reading = ('Intervaller på tisdagar', [
 'Kenji har joggat lugnt i ett halvår och vill bli snabbare. En kollega tipsar honom om intervaller: ”Om du alltid springer i samma fart blir du inte snabbare.” På tisdagen följer Kenji med hennes löpargrupp till löparbanan.',
 'Tränaren Lena har ett tidtagarur runt halsen. Först joggar alla tre kilometer och gör några stegringslopp. Sedan blir det allvar: sex intervaller på ett varv var, med en och en halv minuts joggvila emellan.',
 'På de första intervallerna springer Kenji för fort, och på den fjärde orkar han knappt. ”Ta inte ut dig i början”, säger Lena. ”Pressa dig på slutet i stället.” Efter den sista intervallen har Kenji tagit ut sig helt. Han står och flåsar och svettas, men han är glad. Lena har filmat gruppen, och på filmen ser Kenji att han har hälisättning och landar långt framför kroppen.',
 'På torsdagen springer gruppen backintervaller: tio gånger fort uppför en lång uppförsbacke och lugnt ner igen. Ibland kör de fartlek i skogen, en svensk träningsform från 1930-talet. Då sprintar man fram till ett träd, joggar till nästa sten och bestämmer själv när det ska gå fort.',
 'Lena påminner gruppen om att återhämtningen är lika viktig som passen. ”Varva hårda och lugna dagar”, säger hon. ”Kroppen behöver vila för att bli starkare.” Efter två månader springer Kenji en kilometer nästan trettio sekunder fortare än förut.',
 ],
 [
  ch('q1', 'detail', 'Varför ville Kenji börja med intervaller?', ['Han ville bli snabbare', 'Han ville gå ner i vikt', 'Han hade ont i knät', 'Han ville springa kortare'],
     'Kenji har joggat lugnt i ett halvår och vill bli snabbare.', 'もっと{速|はや}くなりたかったからです。', correct=0),
  ch('q2', 'usage', 'Vad är joggvila?', ['Att jogga lugnt mellan intervallerna', 'En lång paus på en bänk', 'Ett långt och lugnt pass', 'Vila hemma i soffan'],
     'Sedan blir det allvar: sex intervaller på ett varv var, med en och en halv minuts joggvila emellan.', 'インターバルの{間|あいだ}のゆっくりしたジョギングです。', correct=2),
  ch('q3', 'detail', 'Vilket råd gav Lena under passet?', ['Att inte ta ut sig i början', 'Att springa fortare i början', 'Att sluta efter fyra intervaller', 'Att dricka mer vatten'],
     '”Ta inte ut dig i början”, säger Lena.', '{最初|さいしょ}に{力|ちから}を{使|つか}い{果|は}たさないように{言|い}いました。', correct=2),
  tf('q4', 'detail', 'När man kör fartlek bestämmer man själv när det ska gå fort.', True,
     'Då sprintar man fram till ett träd, joggar till nästa sten och bestämmer själv när det ska gå fort.', 'ファルトレクでは、いつ{速|はや}く{走|はし}るかを{自分|じぶん}で{決|き}めます。'),
  tf('q5', 'inference', 'Lena tycker att man ska träna hårt varje dag.', False,
     '”Varva hårda och lugna dagar”, säger hon.', 'きつい{日|ひ}と{楽|らく}な{日|ひ}を{交互|こうご}にするように{言|い}っています。'),
 ])
conv = ('Ni pratar om hård träning och om vila.',
 ['Har du provat intervaller eller fartlek? Hur kändes det?', 'Tycker du om att pressa dig, eller tränar du hellre lugnt?', 'Finns det en bra backe eller en löparbana där du bor?', 'Hur märker man att man har tagit ut sig för mycket?'])
v4(177, 'intervaller', 'Intervaller', 'インターバル',
   'Du lär dig att prata om hård löpträning: hur ett intervallpass går till, hur man växlar mellan fart och vila och hur man beskriver ansträngning och återhämtning.',
   'きついランニング{練習|れんしゅう}について{話|はな}せるようになります。インターバル{練習|れんしゅう}の{進|すす}め{方|かた}、{速|はや}さと{休|やす}みの{切|き}り{替|か}え{方|かた}、そして{体|からだ}のきつさや{回復|かいふく}の{言|い}い{表|あらわ}し{方|かた}を{学|まな}びます。',
   'B1', reading, conv, tags=['sport', 'löpning', 'träning'], factSources=[('Fartlek är en träningsform som utvecklades i Sverige av tränaren Gösta Holmér på 1930-talet.', 'Wikipedia, ”Fartlek”, och Athletics Weekly, ”Fartlek running: Playing with speed” (kontrollerat via webbsökning)', 'aldrig')])
