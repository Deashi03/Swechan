import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v3 import *
fix('s.tub.1', defSv='En liten mjuk förpackning som är formad som ett rör. Ur den får man till exempel tandkräm, kräm eller färg när man klämmer på den.')
fix('s.palettkniv.1', defSv='En liten kniv som inte är vass, med ett tunt blad som går att böja. Man blandar färg med den eller lägger färgen tjockt på duken.',
    defJa='{切|き}れない{小|ちい}さなナイフで、{薄|うす}くてしなる{金属|きんぞく}の{部分|ぶぶん}がある。{絵|え}の{具|ぐ}を{混|ま}ぜたり、キャンバスに{厚|あつ}く{塗|ぬ}ったりする。')

reading = ('Lördag i ateljén', [
 'Karin är konstnär och har en ateljé i en gammal fabrik i Norrköping. På lördagarna kommer hennes granne Yuki dit för att lära sig måla. Yuki har målat akvarell förut, men nu vill hon prova något nytt.',
 'Först får Yuki ta på sig ett förkläde. – Akrylfärg går inte att få bort ur kläderna när den har torkat, säger Karin. Hon trycker ut lite färg ur några tuber på en palett. När akrylfärgen är våt kan man blanda den med vatten, så penslarna tvättar man i vatten.',
 'Akrylfärg har kort torktid. Efter en halvtimme kan Yuki lägga ett nytt lager. Färgen är täckande, så hon kan måla över det som hon inte är nöjd med. – Med akvarell går det inte, men här är det lätt, skrattar hon.',
 'Karin själv målar mest med oljefärg. Den torkar långsamt, ibland i flera veckor, och hon blandar den med lite linolja. Hon målar tjockt med en palettkniv, och när något blir fel skrapar hon bort färgen. Penslarna gör hon rena med en särskild vätska.',
 'Till sist visar Karin en målning som snart ska till en utställning. Den är färdig, men den måste torka i flera veckor till innan den kan hänga på väggen. – Oljefärg kräver tålamod, säger Karin.',
 ], [
  ch('q1', 'inference', 'Varför ska Yuki ha förkläde?', ['Akrylfärg går inte att få bort ur kläderna när den har torkat', 'Det är kallt i ateljén', 'Hon ska laga mat efteråt', 'Karin vill att alla ser likadana ut'],
     'Akrylfärg går inte att få bort ur kläderna när den har torkat, säger Karin.', 'アクリル{絵|え}の{具|ぐ}は{乾|かわ}くと{服|ふく}から{落|お}ちないからです。'),
  ch('q2', 'detail', 'Vad tvättar Yuki penslarna i?', ['I vatten', 'I linolja', 'I en särskild vätska', 'I oljefärg'],
     'När akrylfärgen är våt kan man blanda den med vatten, så penslarna tvättar man i vatten.', 'アクリル{絵|え}の{具|ぐ}の{筆|ふで}は{水|みず}で{洗|あら}います。'),
  ch('q3', 'usage', 'Varför kan Yuki måla över det som hon inte är nöjd med?', ['Färgen är täckande', 'Färgen är genomskinlig', 'Färgen torkar långsamt', 'Färgen är blandad med vatten'],
     'Färgen är täckande, så hon kan måla över det som hon inte är nöjd med.', '{絵|え}の{具|ぐ}が{下|した}を{隠|かく}すので、{上|うえ}から{塗|ぬ}りつぶせます。'),
  tf('q4', 'detail', 'Oljefärg torkar snabbare än akrylfärg.', False,
     'Den torkar långsamt, ibland i flera veckor …', '{油絵|あぶらえ}の{具|ぐ}はゆっくり{乾|かわ}きます。'),
  tf('q5', 'inference', 'Karins målning kan hänga på väggen redan nästa dag.', False,
     'Den är färdig, men den måste torka i flera veckor till innan den kan hänga på väggen.', '{油絵|あぶらえ}の{具|ぐ}は{乾|かわ}くのが{遅|おそ}いので、あと{数週間|すうしゅうかん}{乾|かわ}かさなければなりません。'),
 ])
conv = ('Ni pratar om att måla med olika sorters färg.',
 ['Har du målat med akrylfärg eller oljefärg? Hur var det?', 'Vad är bra med en färg som torkar snabbt, och vad är bra med en som torkar långsamt?', 'Skulle du vilja ha en egen ateljé? Hur skulle den se ut?', 'Har du varit på en utställning? Vad såg du där?'])
v3(81, 'akryl-och-oljefarg', 'Akryl och oljefärg', 'アクリル{絵|え}の{具|ぐ}と{油絵|あぶらえ}の{具|ぐ}',
   'Lär dig berätta om att måla med akrylfärg och oljefärg: hur färgerna skiljer sig när det gäller torktid och rengöring, hur man arbetar i lager och rättar misstag, och vad som händer med en målning innan den kan visas på en utställning.',
   'アクリル{絵|え}の{具|ぐ}と{油絵|あぶらえ}の{具|ぐ}で{描|か}く：{乾|かわ}く{時間|じかん}や{手入|てい}れの{違|ちが}い、{層|そう}を{重|かさ}ねて{描|か}く{方法|ほうほう}と{失敗|しっぱい}の{直|なお}し{方|かた}、そして{絵|え}を{展覧会|てんらんかい}に{出|だ}す{前|まえ}に{何|なに}をするかを{学|まな}びます。',
   'B1', reading, conv, tags=['konst', 'måleri', 'kultur'],
   factSources=[{'text': 'Akrylfärg kan spädas med vatten när den är våt men tål vatten när den har torkat; oljefärg torkar långsamt, ofta under flera dagar eller veckor.', 'source': 'Nationalencyklopedin, uppslagen ”akrylfärg” och ”oljefärg”', 'checked': '2026-11-27', 'recheck': 'aldrig'}])
