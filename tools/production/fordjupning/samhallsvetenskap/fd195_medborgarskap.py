import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
reading = ('Att bli svensk medborgare', [
 'Ett medborgarskap är ett band enligt lagen mellan en person och ett land. Den som är svensk medborgare har till exempel alltid rätt att bo i Sverige och att rösta i riksdagsvalet. Barn till svenska medborgare blir oftast medborgare redan när de föds. Andra kan förvärva medborgarskap genom att ansöka om det. Det formella ordet för det är naturalisering.',
 'För naturalisering finns det flera krav, och Migrationsverket prövar varje ansökan. Man måste ha bott i Sverige tillräckligt länge. Den tiden kallas hemvisttid, och hur lång den ska vara beror på ens situation. Man måste också kunna styrka sin identitet, oftast med ett pass. Dessutom kontrollerar myndigheten ens vandel, alltså hur man har levt, till exempel om man har begått brott eller har stora skulder.',
 'Vissa personer är statslösa. De är inte medborgare i något land, kanske för att landet där de föddes har upphört att finnas. Statslösa har ofta svårt att resa, eftersom de inte kan få ett vanligt pass. För dem kan ett nytt medborgarskap betyda mycket.',
 'Man blir medborgare när beslutet kommer. Ändå bjuder många kommuner in sina nya medborgare till en medborgarskapsceremoni, ofta runt nationaldagen den 6 juni. Där brukar det vara tal och musik. Det är frivilligt att gå dit.',
 'Ett medborgarskap försvinner inte när man flyttar. Det finns hundratusentals utlandssvenskar, alltså svenska medborgare som bor i ett annat land, och de har också rätt att rösta. Men att vara en del av ett samhälle handlar om mer än papper. I Sverige är många med i en förening, till exempel en idrottsklubb eller en kör. De flesta är ideella föreningar, där pengarna går till verksamheten och inte till medlemmarna. Där kan nya och gamla invånare mötas.'],
 [ch('q1', 'detail', 'Vad kontrollerar myndigheten när den prövar ens vandel?', ['Hur man har levt, till exempel om man har begått brott', 'Hur länge man har bott i landet', 'Vilket språk man talar hemma', 'Om man är med i en förening'],
     'Dessutom kontrollerar myndigheten ens vandel, alltså hur man har levt, till exempel om man har begått brott eller har stora skulder.', '{役所|やくしょ}は{素行|そこう}、つまり{犯罪|はんざい}をしたことがあるか、{大|おお}きな{借金|しゃっきん}があるかなどを{確|たし}かめます。'),
  tf('q2', 'detail', 'Man måste gå på en medborgarskapsceremoni för att bli medborgare.', False,
     'Det är frivilligt att gå dit.', '{式典|しきてん}に{出|で}るかどうかは{自由|じゆう}です。'),
  ch('q3', 'usage', 'Hon visar sitt pass för Migrationsverket. Vad gör hon?', ['Styrker sin identitet', 'Förvärvar ett hus', 'Blir statslös', 'Startar en förening'],
     'Man måste också kunna styrka sin identitet, oftast med ett pass.', 'パスポートなどで{自分|じぶん}が{誰|だれ}かを{示|しめ}すことを「styrka sin identitet」と{言|い}います。'),
  tf('q4', 'inference', 'En svensk som bor i Japan kan fortfarande rösta i riksdagsvalet.', True,
     'Det finns hundratusentals utlandssvenskar, alltså svenska medborgare som bor i ett annat land, och de har också rätt att rösta.', '{外国|がいこく}に{住|す}むスウェーデン{国民|こくみん}も{投票権|とうひょうけん}を{持|も}っています。'),
  ch('q5', 'inference', 'Varför kan ett medborgarskap betyda mycket för en statslös person?', ['Hon kan då få ett vanligt pass och resa', 'Hon slipper betala skatt', 'Hon blir automatiskt med i en förening', 'Hon behöver aldrig styrka sin identitet'],
     'Statslösa har ofta svårt att resa, eftersom de inte kan få ett vanligt pass.', '{無国籍|むこくせき}の{人|ひと}はふつうのパスポートをもらえないので、{旅行|りょこう}が{難|むずか}しいことがよくあります。')])
conv = ('Ni pratar om medborgarskap och om att höra till ett land.',
 ['Vad betyder det för dig att vara medborgare i ett land?', 'Kan man ha två medborgarskap i Japan? Vad tycker du om det?',
  'Skulle du vilja gå på en medborgarskapsceremoni? Varför?', 'Är du med i någon förening? Vad gör ni där?'])
fd(195, 'medborgarskap', 'Medborgarskap', '{国籍|こくせき}',
   'Lär dig förstå hur man blir svensk medborgare, vilka krav som finns och vad det kan betyda att höra till ett land.',
   'スウェーデン{国籍|こくせき}を{得|え}る{方法|ほうほう}と{条件|じょうけん}を{理解|りかい}し、ある{国|くに}に{属|ぞく}することが{何|なに}を{意味|いみ}するかを{話|はな}し{合|あ}えるようになります。',
   'C1', reading, conv, tags=['samhälle', 'migration'])
