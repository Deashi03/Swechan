import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
reading = ('Hur många bor i Sverige?', [
 'Sverige har haft befolkningsstatistik sedan år 1749. Då började prästerna i varje kyrka skriva upp hur många som föddes och hur många som dog. Det gör Sveriges statistik till en av de äldsta i världen.',
 'Förr gjorde man också folkräkningar. Då fick alla familjer svara på frågor om sitt liv, sin bostad och sitt arbete. Den sista folkräkningen gjordes år 1990. I dag kommer siffrorna i stället direkt från folkbokföringen. Där kan man också beställa ett personbevis, alltså ett papper med de uppgifter som finns om en själv.',
 'År 2017 passerade Sveriges folkmängd tio miljoner. Befolkningsökningen beror både på att människor lever längre och på att många har flyttat hit. Medellivslängden är i dag över 80 år.',
 'Födelsetalet har däremot minskat de senaste åren, medan dödstalet är ungefär detsamma. I genomsnitt får varje kvinna färre än två barn. Samtidigt ökar andelen äldre i befolkningen. Det syns tydligt i befolkningspyramiden, som i dag nästan är lika bred upptill som nertill.',
 'Befolkningstätheten i Sverige är låg: i genomsnitt bor det ungefär 25 personer per kvadratkilometer. Södra Sverige och storstäderna är tätbefolkade, medan stora delar av Norrland är glesbefolkade. Många små orter har en stor utflyttning av unga, medan storstäderna har en stor inflyttning.'],
 [ch('q1', 'detail', 'Vem skrev upp hur många som föddes och dog år 1749?', ['Prästerna', 'Läkarna', 'Kungen', 'Lärarna'],
     'Då började prästerna i varje kyrka skriva upp hur många som föddes och hur många som dog.', '{教会|きょうかい}の{牧師|ぼくし}たちです。'),
  ch('q2', 'detail', 'Var kommer siffrorna ifrån i dag?', ['Från folkbokföringen', 'Från folkräkningar', 'Från kyrkan', 'Från skolorna'],
     'I dag kommer siffrorna i stället direkt från folkbokföringen.', '{今|いま}は{住民登録|じゅうみんとうろく}から{直接|ちょくせつ}{得|え}ています。'),
  ch('q3', 'inference', 'Varför har befolkningen ökat?', ['Människor lever längre och många har flyttat hit', 'Födelsetalet har ökat mycket', 'Färre flyttar från Sverige', 'Man räknar på ett nytt sätt'],
     'Befolkningsökningen beror både på att människor lever längre och på att många har flyttat hit.', '{長生|ながい}きする{人|ひと}が{増|ふ}え、{多|おお}くの{人|ひと}が{移|うつ}り{住|す}んできたからです。'),
  tf('q4', 'detail', 'Andelen äldre i befolkningen blir mindre.', False,
     'Samtidigt ökar andelen äldre i befolkningen.', 'お{年寄|としよ}りの{割合|わりあい}は{増|ふ}えています。'),
  ch('q5', 'usage', 'Vilket ord passar? Många unga flyttar från små orter. Orterna har en stor …', ['utflyttning', 'inflyttning', 'folkräkning', 'befolkningstäthet'],
     'Många små orter har en stor utflyttning av unga, medan storstäderna har en stor inflyttning.', '{人|ひと}が{出|で}ていくことを「utflyttning（{転出|てんしゅつ}）」と{言|い}います。')])
conv = ('Ni jämför befolkningen i Sverige och i Japan.',
 ['Är din hemstad tätbefolkad eller glesbefolkad?', 'Varför tror du att födelsetalet har minskat i många länder?',
  'Vad händer i ett samhälle när andelen äldre ökar?', 'Hur kan en liten ort minska utflyttningen av unga?'])
fd(123, 'befolkningsstatistik', 'Befolkningsstatistik', '{人口統計|じんこうとうけい}',
   'Lär dig läsa och förklara befolkningsstatistik: hur många som bor i ett land, hur befolkningen växer och åldras och varför människor flyttar mellan landsbygd och stad.',
   '{人口統計|じんこうとうけい}を{読|よ}んで{説明|せつめい}できるようになります。{国|くに}に{何人|なんにん}{住|す}んでいるか、{人口|じんこう}がどう{増|ふ}え、{高齢化|こうれいか}していくか、そしてなぜ{人|ひと}が{地方|ちほう}と{都市|とし}の{間|あいだ}を{移動|いどう}するのかがわかります。',
   'B2', reading, conv, tags=['samhälle', 'befolkning'],
   factSources=[('Sveriges folkmängd passerade tio miljoner år 2017.', 'SCB, scb.se', 'aldrig'),
                ('Befolkningstätheten i Sverige är ungefär 25 personer per kvadratkilometer, och medellivslängden är över 80 år.', 'SCB, scb.se', 'årligen')])
