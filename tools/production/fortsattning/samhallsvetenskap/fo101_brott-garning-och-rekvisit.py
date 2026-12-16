import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fo import *
fix('s.nödvärn.1', defSv='Rätten att försvara sig själv eller någon annan när någon använder våld, om man inte gör mer än vad som behövs.',
    defJa='{暴力|ぼうりょく}をふるわれたときに、{自分|じぶん}や{他人|たにん}を{守|まも}る{権利|けんり}。ただし{必要|ひつよう}{以上|いじょう}のことをしてはいけない。',
    explanation={'sv': 'Den som blir utsatt för våld har rätt att försvara sig. Det kallas nödvärn. Man får göra det som behövs för att stoppa våldet, men försvaret får inte vara helt orimligt i förhållande till våldet. Om man fortsätter att slå när faran är över är det inte längre nödvärn.',
    'ja': '{暴力|ぼうりょく}をふるわれた{人|ひと}には、{自分|じぶん}を{守|まも}る{権利|けんり}があります。これを「nödvärn（{正当防衛|せいとうぼうえい}）」といいます。{暴力|ぼうりょく}を{止|と}めるのに{必要|ひつよう}なことはしてよいのですが、{暴力|ぼうりょく}に{比|くら}べて{明|あき}らかにやりすぎであってはいけません。{危険|きけん}が{去|さ}った{後|あと}もなぐり{続|つづ}ければ、もう{正当防衛|せいとうぼうえい}ではありません。'})
reading = ('När är en handling ett brott?', [
 'Allt som är dåligt är inte brottsligt. Att ljuga för en vän är till exempel fel, men det är inte straffbart. En handling blir ett brott först när en lag säger att man kan få straff för den.',
 'I Sverige står de flesta brott i brottsbalken. Där beskrivs varje brott med ett antal rekvisit, alltså villkor som måste vara uppfyllda. Om ett enda rekvisit saknas är gärningen inte det brottet. Domstolen går därför igenom rekvisiten ett i taget.',
 'Vad som räknas som brott kan också ändras. När riksdagen kriminaliserar något stiftar den en lag som gör en handling straffbar. År 1999 kriminaliserades till exempel köp av sex i Sverige. Den som bryter mot en sådan lag kan få straff, även om handlingen var tillåten förut.',
 'Det räcker inte heller att veta vad som hände. Domstolen måste också veta vem gärningspersonen är och om hon eller han kan få straff. Den som är under 15 år är inte straffmyndig. Om ett barn begår ett brott är det i stället socialtjänsten som ska hjälpa barnet och familjen.',
 'Till sist finns det situationer då en gärning inte blir ett brott. Den som blir utsatt för våld får försvara sig i nödvärn. Men försvaret får inte gå mycket längre än vad som behövs för att stoppa våldet.'],
 [ch('q1', 'detail', 'Var står de flesta brotten i Sverige?', ['I brottsbalken', 'I grundlagen', 'I folkrätten', 'I domstolens regler'],
     'I Sverige står de flesta brott i brottsbalken.', 'スウェーデンでは、ほとんどの{犯罪|はんざい}が{刑法典|けいほうてん}に{書|か}かれています。'),
  tf('q2', 'detail', 'En gärning kan vara ett visst brott även om ett rekvisit saknas.', False,
     'Om ett enda rekvisit saknas är gärningen inte det brottet.', '{構成要件|こうせいようけん}が{一|ひと}つでも{欠|か}けていれば、その{犯罪|はんざい}にはなりません。'),
  ch('q3', 'usage', 'Vad gör riksdagen när den kriminaliserar något?', ['Gör en handling straffbar', 'Tar bort ett brott ur lagen', 'Dömer en gärningsperson', 'Hjälper ett barn som har begått brott'],
     'När riksdagen kriminaliserar något stiftar den en lag som gör en handling straffbar.', '「kriminalisera」とは、{法律|ほうりつ}を{作|つく}ってある{行為|こうい}を{処罰|しょばつ}の{対象|たいしょう}にすることです。'),
  tf('q4', 'inference', 'Ett barn på 13 år som tar någon annans cykel kan inte dömas till straff.', True,
     'Den som är under 15 år är inte straffmyndig.', '15{歳|さい}{未満|みまん}は{刑事責任年齢|けいじせきにんねんれい}に{達|たっ}していないので、{刑罰|けいばつ}は{受|う}けません。'),
  ch('q5', 'inference', 'När är det inte längre nödvärn?', ['När försvaret går mycket längre än vad som behövs', 'När man försvarar någon annan', 'När den som använder våld är straffmyndig', 'När gärningen står i brottsbalken'],
     'Men försvaret får inte gå mycket längre än vad som behövs för att stoppa våldet.', '{暴力|ぼうりょく}を{止|と}めるのに{必要|ひつよう}な{範囲|はんい}を{大|おお}きく{超|こ}えると、{正当防衛|せいとうぼうえい}ではなくなります。')])
conv = ('Ni diskuterar ett fall från nyheterna och försöker avgöra om det var ett brott.',
 ['Finns det något som du tycker borde kriminaliseras? Varför?', 'Är 15 år en bra ålder för att bli straffmyndig?',
  'Hur långt får man gå när man försvarar sig?', 'Kan något vara fel utan att vara brottsligt? Ge exempel.'])
fo(101, 'brott-garning-och-rekvisit', 'Brott, gärning och rekvisit', '{犯罪|はんざい}・{行為|こうい}・{構成要件|こうせいようけん}',
   'Lär dig förklara när en handling blir ett brott enligt svensk lag och när man inte kan få straff.',
   'スウェーデンの{法律|ほうりつ}で、ある{行為|こうい}がいつ{犯罪|はんざい}になり、どんなときに{罰|ばつ}を{受|う}けないかを{説明|せつめい}できるようになります。',
   'C1', reading, conv, tags=['juridik', 'brott'])
