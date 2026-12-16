import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v2 import *

reading = ('Rea på lördag', [
 'Det är rea i en stor affär med kläder i stan, och Ingrid och hennes dotter Maja vill köpa nya jackor. Det är mycket folk överallt.',
 'Maja hittar tre jackor som hon vill prova. Men utanför provrummen står många i kö. – Här får man ställa sig sist, säger Ingrid. Vi står längst bak, bakom en man med fem par byxor.',
 'Plötsligt kommer en kvinna och ställer sig framför mannen. Hon försöker tränga sig före. – Ursäkta, kön börjar där borta, säger mannen lugnt. Kvinnan säger förlåt och går längst bak.',
 'Efter en stund är Maja först i kön. En provhytt blir ledig, och hon går in. Den första jackan är för stor, men den andra passar perfekt.',
 'Sedan måste de köa vid kassan också. En äldre man bakom dem har bara en sak i handen. – Varsågod, du får gärna gå före, säger Ingrid. Mannen tackar glatt.',
 'När de kommer fram tittar kvinnan i kassan upp. – Vems tur är det? – Vår, säger Maja och lägger jackan på disken. – Det var värt att stå i kö, säger hon sedan.',
 ], [
  ch('q1', 'detail', 'Var står Ingrid och Maja i kön till provrummen?', ['Längst bak', 'Först i kön', 'I mitten', 'Vid kassan'],
     'Vi står längst bak, bakom en man med fem par byxor.', '{二人|ふたり}は{列|れつ}のいちばん{後|うし}ろに{並|なら}んでいます。'),
  ch('q2', 'usage', 'Vad gör kvinnan som tränger sig före?', ['Hon ställer sig framför andra utan att fråga.', 'Hon ställer sig sist.', 'Hon frågar om hon får gå före.', 'Hon går ut ur affären.'],
     'Plötsligt kommer en kvinna och ställer sig framför mannen.', '「tränga sig före」は、{聞|き}かずに{列|れつ}の{前|まえ}に{入|はい}る、つまり{割|わ}り{込|こ}むことです。'),
  tf('q3', 'detail', 'Den första jackan passar Maja perfekt.', False,
     'Den första jackan är för stor, men den andra passar perfekt.', '1{着目|ちゃくめ}は{大|おお}きすぎて、2{着目|ちゃくめ}がぴったりでした。'),
  ch('q4', 'inference', 'Varför låter Ingrid mannen gå före?', ['Han har bara en sak att betala.', 'Han är först i kön.', 'Han har bråttom till jobbet.', 'Han jobbar i affären.'],
     'En äldre man bakom dem har bara en sak i handen.', '{男性|だんせい}は{商品|しょうひん}を{一|ひと}つしか{持|も}っていないので、イングリッドは{順番|じゅんばん}を{譲|ゆず}ります。'),
  tf('q5', 'inference', 'Maja är nöjd fast de fick vänta länge.', True,
     '– Det var värt att stå i kö, säger hon sedan.', 'マヤは「{並|なら}んだかいがあった」と{言|い}って{満足|まんぞく}しています。'),
 ])
conv = ('Ni pratar om att stå i kö och om att prova kläder.',
 ['Hur länge kan du tänka dig att köa för något?', 'Vad gör du om någon tränger sig före?', 'Hur står man i kö i Japan jämfört med Sverige?', 'Provar du alltid kläder innan du köper dem?'])
v2(145, 'provrum-och-koer', 'Provrum och köer', '{試着室|しちゃくしつ}と{行列|ぎょうれつ}',
   'Lär dig prata om att stå i kö, säga till artigt när någon går före och låta någon annan gå före dig.',
   '{列|れつ}に{並|なら}ぶことについて{話|はな}し、{割|わ}り{込|こ}まれたときに{丁寧|ていねい}に{注意|ちゅうい}したり、ほかの{人|ひと}に{順番|じゅんばん}を{譲|ゆず}ったりできるようになります。',
   'A2', reading, conv, tags=['handla', 'kläder', 'artighet'])
