import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v2 import *

fix('s.huvudentré.1', defSv='Den största och viktigaste dörren in i en byggnad.',
    defJa='{建物|たてもの}に{入|はい}るための、いちばん{大|おお}きくて{大切|たいせつ}な{入|い}り{口|ぐち}。')
fix('s.entréplan.1', defSv='Den våning i en byggnad där man kommer in från gatan.',
    defJa='{通|とお}りから{建物|たてもの}に{入|はい}ったところにある{階|かい}。')

reading = ('Det nya biblioteket', [
 'Kommunen har byggt en ny offentlig byggnad: ett stort bibliotek. På lördag är det öppet hus. Takeshi vill gå dit med sin mamma, som sitter i rullstol. De tar också med hennes hund.',
 'Vid huvudentrén finns det en trappa, men bredvid trappan finns en ramp. Takeshis mamma kan rulla upp själv. – Det är bra att hela huset är rullstolsanpassat, säger hon.',
 'På entréplanet finns en informationsdisk. Kvinnan bakom disken ger dem en karta över huset. Det har kommit många besökare. En väktare i mörkblå kläder står vid dörren. – Hunden får gärna vara med, men den måste gå i koppel, säger han.',
 'Takeshi lägger sin ryggsäck i ett förvaringsskåp. Sedan åker de hiss upp till tredje våningen. Där finns böcker för barn och ett tyst rum där man kan läsa.',
 'På väg hem går de genom parken bakom biblioteket. Där finns en ny hundrastgård. Mamma släpper hunden, och den springer runt och leker med två andra hundar. – Det här blev en bra dag för oss alla, säger hon.',
 ], [
  ch('q1', 'detail', 'Vilken dag är det öppet hus?', ['På lördag', 'På söndag', 'På måndag', 'Varje dag'],
     'På lördag är det öppet hus.', '{土曜日|どようび}に{一般公開|いっぱんこうかい}があります。'),
  ch('q2', 'inference', 'Varför är rampen viktig för Takeshis mamma?', ['Hon sitter i rullstol.', 'Hon har en barnvagn.', 'Hon tycker inte om hissar.', 'Trappan är stängd.'],
     'Takeshi vill gå dit med sin mamma, som sitter i rullstol.', 'お{母|かあ}さんは{車|くるま}いすを{使|つか}っているので、スロープが{必要|ひつよう}です。'),
  ch('q3', 'detail', 'Var lägger Takeshi sin ryggsäck?', ['I ett förvaringsskåp', 'Vid informationsdisken', 'I hissen', 'Hos väktaren'],
     'Takeshi lägger sin ryggsäck i ett förvaringsskåp.', 'タケシはリュックをロッカーに{入|い}れます。'),
  tf('q4', 'usage', 'Hunden får springa fritt inne i biblioteket.', False,
     '– Hunden får gärna vara med, men den måste gå i koppel, säger han.', '{犬|いぬ}は{入|はい}れますが、リードをつけなければなりません。'),
  tf('q5', 'detail', 'I hundrastgården får hunden springa utan koppel.', True,
     'Mamma släpper hunden, och den springer runt och leker med två andra hundar.', 'ドッグランでは、お{母|かあ}さんが{犬|いぬ}を{放|はな}し、{犬|いぬ}は{自由|じゆう}に{走|はし}り{回|まわ}ります。'),
 ])
conv = ('Ni pratar om offentliga byggnader och parker där ni bor.',
 ['Vilka offentliga byggnader besöker du ofta?', 'Har du varit på öppet hus någonstans? Vad såg du?',
  'Är det lätt att komma fram med rullstol eller barnvagn där du bor?', 'Får hundar följa med in i affärer och på bussen i Japan?'])
v2(178, 'besok-i-en-offentlig-byggnad', 'Besöka en offentlig byggnad', '{公共|こうきょう}の{建物|たてもの}を{訪|おとず}れる',
   'Lär dig hitta och berätta om ett besök i en offentlig byggnad och förstå regler för till exempel rullstolar och hundar.',
   '{公共|こうきょう}の{建物|たてもの}での{行|い}き{方|かた}や{訪問|ほうもん}について{話|はな}し、{車|くるま}いすや{犬|いぬ}などに{関|かん}する{決|き}まりがわかるようになります。',
   'B1', reading, conv, tags=['samhälle', 'stad', 'offentliga byggnader'],
   factSources=[('Lokaler dit allmänheten har tillträde ska vara tillgängliga och användbara för personer med nedsatt rörelseförmåga.', 'Plan- och bygglagen (2010:900) 8 kap.; Boverket', 'årligen')])
