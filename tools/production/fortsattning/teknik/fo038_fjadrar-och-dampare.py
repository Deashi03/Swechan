import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fo import *
fix('s.fjädra.1', examples=[{'sv': 'Sängen fjädrar skönt när man sätter sig.', 'ja': '{座|すわ}ると、ベッドが{気持|きも}ちよく{沈|しず}んで{戻|もど}ります。'},
                            {'sv': 'Golvet i den gamla skolan fjädrade när vi dansade.', 'ja': '{古|ふる}い{学校|がっこう}の{床|ゆか}は、{私|わたし}たちが{踊|おど}るとしなりました。'}])
fix('s.resår.2', defSv='En del av metall inne i en säng, en soffa eller en stol, som ger efter när man sitter och sedan går tillbaka.',
    defJa='ベッドやソファ、いすの{中|なか}にある{金属|きんぞく}の{部品|ぶひん}で、{座|すわ}るとへこみ、そのあと{元|もと}に{戻|もど}るもの。')
fix('s.resår.1', examples=[{'sv': 'Mina byxor har resår runt magen.', 'ja': '{私|わたし}のズボンはおなかのまわりにゴムが{入|はい}っています。'}])
fix('s.stöt.1', examples=[{'sv': 'Bilen fick en hård stöt när den körde över hålet.', 'ja': '{穴|あな}の{上|うえ}を{通|とお}ったとき、{車|くるま}に{強|つよ}い{衝撃|しょうげき}がありました。'}])

reading = ('Fjädrar överallt', [
 'En fjäder är en del som ger efter när man trycker på den och sedan går tillbaka till sin form. Många fjädrar är gjorda av en lång tråd av metall som har böjts i ringar. När man trycker ihop en sådan fjäder, samlar den kraft. När man släpper den, trycker den tillbaka. Det som fjädrar måste alltså vara elastiskt.',
 'Fjädrar finns i många saker hemma. En säng och en soffa har resårer som gör att man sjunker ner lite när man sätter sig. En klädnypa har en liten fjäder som gör att den håller fast tvätten. På dörrar i skolor och trapphus sitter ofta en dörrstängare. Inne i den finns en fjäder som drar igen dörren och olja som gör att den stängs långsamt och tyst.',
 'Bilar och cyklar behöver fjädring. När man kör på en gropig väg, får hjulen en stöt varje gång de träffar ett hål eller en sten. Utan fjädring skulle stöten gå rakt in i hela bilen, och allt skulle skumpa och skaka.',
 'Men en fjäder ensam räcker inte. Efter en stöt fortsätter den att gå upp och ner en stund, och då gungar bilen. Därför har fjädringen också stötdämpare. De bromsar rörelsen, så att bilen snabbt blir stilla igen. Mjuk fjädring gör resan skön, och hård fjädring gör att föraren känner vägen bättre.'],
 [ch('q1', 'detail', 'Vad finns inne i en dörrstängare?', ['En fjäder och olja', 'En klädnypa', 'Ett lås', 'En resår av gummi'],
     'Inne i den finns en fjäder som drar igen dörren och olja som gör att den stängs långsamt och tyst.', '{中|なか}には、ドアを{引|ひ}き{戻|もど}すばねと、ゆっくり{静|しず}かに{閉|し}まるようにするオイルが{入|はい}っています。'),
  tf('q2', 'detail', 'En fjäder ensam gör att bilen blir stilla direkt efter en stöt.', False,
     'Efter en stöt fortsätter den att gå upp och ner en stund, och då gungar bilen.', 'ばねだけだと、{衝撃|しょうげき}のあとしばらく{上下|じょうげ}に{動|うご}き{続|つづ}け、{車|くるま}が{揺|ゆ}れます。'),
  ch('q3', 'usage', 'Vilket ord passar? ”Vägen var full av hål, så bussen ___ hela vägen.”', ['skumpade', 'fjädrade', 'tryckte ihop', 'stängde'],
     'Utan fjädring skulle stöten gå rakt in i hela bilen, och allt skulle skumpa och skaka.', 'でこぼこ{道|みち}で{乗|の}り{物|もの}ががたがた{揺|ゆ}れることを「skumpa」と{言|い}います。'),
  tf('q4', 'inference', 'En fjäder måste vara gjord av något som kan gå tillbaka till sin form.', True,
     'Det som fjädrar måste alltså vara elastiskt.', 'しなって{戻|もど}るものは、{弾力|だんりょく}がなければなりません。'),
  ch('q5', 'inference', 'Vilken fjädring passar bäst för den som vill känna vägen?', ['Hård fjädring', 'Mjuk fjädring', 'Ingen fjädring alls', 'Fjädring utan stötdämpare'],
     'Mjuk fjädring gör resan skön, och hård fjädring gör att föraren känner vägen bättre.', 'かたいサスペンションだと、{運転手|うんてんしゅ}は{道|みち}の{状態|じょうたい}をよく{感|かん}じられます。')])
conv = ('Ni pratar om saker med fjädrar och om att åka på dåliga vägar.',
 ['Vilka saker hemma hos dig har en fjäder eller resårer?', 'Har du åkt på en gropig väg? Hur kändes det?',
  'Tycker du om en mjuk eller en hård säng? Varför?', 'Vad är viktigast för dig i en bil eller på en cykel: att det är skönt eller att man känner vägen?'])
fo(38, 'fjadrar-och-dampare', 'Fjädrar och dämpare', 'ばねとダンパー',
   'Lär dig förklara hur en fjäder fungerar, var fjädrar finns i vardagen och hur fjädring och stötdämpare gör en resa skönare.',
   'ばねがどのように{働|はたら}くか、{日常|にちじょう}のどこにばねがあるか、サスペンションとショックアブソーバーが{乗|の}り{心地|ごこち}をどうよくするかを{説明|せつめい}できるようになります。',
   'B1', reading, conv, tags=['teknik', 'maskiner', 'fordon'])
