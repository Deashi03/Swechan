import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fo import *
fix('s.avrundningsfel.1', explanation={
 'sv': 'En dator sparar bara ett visst antal decimaler. Därför blir det nästan alltid små avrundningsfel. Ett enda fel är mycket litet, men om datorn räknar miljoner steg efter varandra kan felen växa och bli stora. Därför måste man tänka på avrundningsfel när man skriver datorprogram.',
 'ja': 'コンピューターは、決まった{桁数|けたすう}の{小数|しょうすう}しか{保存|ほぞん}しません。そのため、ほとんどいつも{小|ちい}さな{丸|まる}め{誤差|ごさ}が{生|しょう}じます。{一|ひと}つの{誤差|ごさ}はとても{小|ちい}さいですが、{何百万回|なんびゃくまんかい}も{続|つづ}けて{計算|けいさん}すると、{誤差|ごさ}が{積|つ}み{重|かさ}なって{大|おお}きくなることがあります。だから、プログラムを{書|か}くときは{丸|まる}め{誤差|ごさ}に{気|き}をつけなければなりません。'.replace('決まった', '{決|き}まった')})
fix('s.steglängd.1', examples=[
 {'sv': 'Med en kortare steglängd blir resultatet noggrannare.', 'ja': '{刻|きざ}み{幅|はば}を{短|みじか}くすると、{結果|けっか}がより{正確|せいかく}になります。'},
 {'sv': 'Datorn räknar med en steglängd på 0,1 sekunder.', 'ja': 'コンピューターは0.1{秒|びょう}の{刻|きざ}み{幅|はば}で{計算|けいさん}します。'}])
fix('s.målfunktion.1',
 examples=[{'sv': 'Målfunktionen visar hela kostnaden för transporterna.', 'ja': '{目的関数|もくてきかんすう}は{輸送|ゆそう}にかかる{費用|ひよう}の{合計|ごうけい}を{表|あらわ}します。'},
  {'sv': 'Datorn letar efter det minsta värdet på målfunktionen.', 'ja': 'コンピューターは、{目的関数|もくてきかんすう}がいちばん{小|ちい}さくなる{値|あたい}を{探|さが}します。'}],
 explanation={
 'sv': 'När man vill hitta den bästa lösningen på ett problem, bestämmer man först vad som är bäst och skriver det som en målfunktion. Ett företag vill kanske göra vinsten så stor som möjligt, och en kommun vill att restiden för bussarna ska bli så kort som möjligt. Sedan letar man efter de värden som ger målfunktionen dess största eller minsta värde.',
 'ja': '{問題|もんだい}のいちばんよい{答|こた}えを{見|み}つけたいときは、まず{何|なに}がいちばんよいかを{決|き}めて、それを{目的関数|もくてきかんすう}として{書|か}きます。{会社|かいしゃ}なら{利益|りえき}をできるだけ{大|おお}きくしたいでしょうし、{市|し}ならバスの{所要時間|しょようじかん}をできるだけ{短|みじか}くしたいでしょう。そのあと、{目的関数|もくてきかんすう}が{最大|さいだい}または{最小|さいしょう}になる{値|あたい}を{探|さが}します。'})
reading = ('Räkna i små steg', [
 'Ett komplext tal som 3 + 2i har två delar. Realdelen är 3 och imaginärdelen är 2. Man kan rita talet som en punkt i talplanet: tre steg åt höger och två steg uppåt. Konjugatet till 3 + 2i är 3 − 2i. Det ligger lika långt under tallinjen som talet ligger över.',
 'Många ekvationer går inte att lösa med en formel. Då använder man en numerisk metod, där en dator räknar fram ett närmevärde i många små steg. Man börjar med ett startvärde, en gissning, och gör den bättre steg för steg. Varje sådant steg kallas en iteration.',
 'En enkel metod är intervallhalvering. Om man vet att en lösning finns mellan 1 och 2, tittar man på mitten, 1,5, och behåller den halva där lösningen finns. Efter tio steg är intervallet mer än tusen gånger mindre.',
 'När en dator räknar ut hur vädret eller en boll rör sig, räknar den i små steg i tiden. Med en kort steglängd blir svaret bättre, men det tar längre tid. Datorn sparar också bara ett visst antal decimaler, så det blir små avrundningsfel. Efter miljoner steg kan de bli stora.',
 'Numeriska metoder används också för att hitta den bästa lösningen på ett problem. Man skriver det man vill göra så litet som möjligt, till exempel en kostnad, som en målfunktion. Sedan letar datorn efter de värden som ger det minsta värdet.'],
 [ch('q1', 'detail', 'Vad är imaginärdelen i 3 + 2i?', ['2', '3', '2i', '−2'],
     'Realdelen är 3 och imaginärdelen är 2.', '3 + 2i の{虚部|きょぶ}は2です。'),
  ch('q2', 'detail', 'Vad är konjugatet till 3 + 2i?', ['3 − 2i', '−3 + 2i', '−3 − 2i', '2 + 3i'],
     'Konjugatet till 3 + 2i är 3 − 2i.', '3 + 2i の{共役複素数|きょうやくふくそすう}は 3 − 2i です。'),
  tf('q3', 'usage', 'En numerisk metod ger oftast ett närmevärde.', True,
     'Då använder man en numerisk metod, där en dator räknar fram ett närmevärde i många små steg.', '{数値的|すうちてき}な{方法|ほうほう}では、コンピューターが{近似値|きんじち}を{求|もと}めます。'),
  ch('q4', 'detail', 'Var tittar man först om lösningen finns mellan 1 och 2?', ['På 1,5', 'På 1', 'På 2', 'På 0'],
     'Om man vet att en lösning finns mellan 1 och 2, tittar man på mitten, 1,5, och behåller den halva där lösningen finns.', '1と2の{真|ま}ん{中|なか}の1.5を{調|しら}べます。'),
  tf('q5', 'inference', 'En lång steglängd ger alltid det bästa svaret.', False,
     'Med en kort steglängd blir svaret bättre, men det tar längre tid.', '{刻|きざ}み{幅|はば}が{短|みじか}いほうが{答|こた}えは{正確|せいかく}になります。')])
conv = ('Ni pratar om hur datorer räknar ut saker som är för svåra att räkna för hand.',
 ['Vilka saker i samhället tror du att datorer räknar ut i små steg, som vädret?', 'Har du märkt ett avrundningsfel på en miniräknare eller i ett kalkylprogram?',
  'Om du ska gissa ett tal mellan 1 och 100, hur gör du för att gissa så få gånger som möjligt?', 'Vad skulle din målfunktion vara om du planerade en resa?'])
fo(154, 'talplanet-och-numeriska-metoder', 'Talplanet och numeriska metoder', '{複素数平面|ふくそすうへいめん}と{数値計算|すうちけいさん}',
   'Lär dig visa komplexa tal som punkter i ett plan och förklara hur en dator kan räkna fram ett närmevärde i många små steg.',
   '{複素数|ふくそすう}を{平面|へいめん}{上|じょう}の{点|てん}として{表|あらわ}し、コンピューターがたくさんの{小|ちい}さな{段階|だんかい}で{近似値|きんじち}を{求|もと}める{方法|ほうほう}を{説明|せつめい}できるようになります。',
   'C1', reading, conv, tags=['matematik', 'numerik'])
