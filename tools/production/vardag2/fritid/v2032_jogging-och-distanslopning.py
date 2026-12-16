import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v2 import *

fix('s.löpare.3', defSv='En figur i ett spel på en bräda med svarta och vita rutor. Den går snett.',
    defJa='{白|しろ}と{黒|くろ}のマスがある{盤|ばん}で{遊|あそ}ぶゲームの{駒|こま}。{斜|なな}めに{動|うご}く。')
fix('s.löpa.3', examples=[{'sv': 'Stigen löper längs sjön.', 'ja': '{小道|こみち}は{湖|みずうみ}に{沿|そ}って{続|つづ}いています。'}])

reading = ('Aiko springer sin första mil', [
 'Aiko har aldrig tyckt om löpning. Men i våras bestämde hon sig för att börja jogga. Hon ville orka springa en mil innan hon fyllde fyrtio. Först köpte hon ett par riktiga löparskor.',
 'I början var hennes löprunda bara tre kilometer, och hon fick gå en bit i varje backe. Hon hade dåligt flås. Erik gav henne ett råd: – Spring i ett så lugnt tempo att du kan prata samtidigt.',
 'Nu springer Aiko tre gånger i veckan. Två pass är korta, och på söndagen springer hon ett långpass. Hon har en klocka som visar sträckan och kilometertiden. Långpasset går långsamt, ungefär sju minuter per kilometer, men det gör ingenting.',
 'I motionsspåret möter hon många andra som springer. En del joggar med hunden, andra är snabba löpare som tränar inför ett lopp. När det är mörkt på kvällen har Aiko kläder som syns i mörkret, och när det är halt springer hon på löpband på gymmet.',
 'Efter fyra månader sprang Aiko sin första mil utan att stanna. – Distanslöpning handlar inte om fart, säger hon. Det handlar om att orka. Hon behövde en timme och fem minuter, men hon är nöjd. Samma dag läser hon i lokaltidningen om ett lopp i staden: ”Vinnaren löpte milen på 31 minuter.”',
 ], [
  ch('q1', 'detail', 'Hur lång var Aikos löprunda i början?', ['Tre kilometer', 'En mil', 'Fem kilometer', 'En kilometer'],
     'I början var hennes löprunda bara tre kilometer, och hon fick gå en bit i varje backe.', '{最初|さいしょ}、アイコのランニングコースは3キロだけでした。'),
  ch('q2', 'usage', 'Vad betyder det att Aiko hade dåligt flås?', ['Hon orkade inte springa så länge', 'Hon hade fel sorts skor', 'Hon sprang för fort', 'Hon tyckte inte om att springa'],
     'Hon hade dåligt flås.', '「dåligt flås」は、スタミナがなくて{長|なが}く{走|はし}れないという{意味|いみ}です。'),
  ch('q3', 'detail', 'Vilket råd gav Erik?', ['Att springa så lugnt att hon kan prata', 'Att springa varje dag', 'Att köpa en klocka', 'Att bara springa på löpband'],
     'Erik gav henne ett råd: – Spring i ett så lugnt tempo att du kan prata samtidigt.', 'エリックは、{話|はな}しながら{走|はし}れるくらいゆっくり{走|はし}るようにアドバイスしました。'),
  tf('q4', 'detail', 'Aiko springer långpasset fortare än de andra passen.', False,
     'Långpasset går långsamt, ungefär sju minuter per kilometer, men det gör ingenting.', 'ロング{走|そう}はゆっくりで、1キロ{約|やく}7{分|ふん}です。'),
  tf('q5', 'inference', 'Aiko springer ibland inomhus.', True,
     'När det är mörkt på kvällen har Aiko kläder som syns i mörkret, och när det är halt springer hon på löpband på gymmet.', '{道|みち}が{滑|すべ}りやすいときは、ジムのランニングマシンで{走|はし}ります。'),
 ])
conv = ('Ni pratar om att springa och om att börja träna.',
 ['Springer du, eller har du provat att springa?', 'Var tycker du om att springa eller gå i din stad?', 'Vad är svårast när man börjar träna?', 'Skulle du vilja springa ett lopp? Hur långt?'])
v2(32, 'jogging-och-distanslopning', 'Jogging och distanslöpning', 'ジョギングと{長距離走|ちょうきょりそう}',
   'Lär dig berätta hur du tränar löpning, hur långt och hur fort du springer och hur du blir bättre steg för steg.',
   'ランニングの{練習|れんしゅう}の{仕方|しかた}や、どのくらいの{距離|きょり}をどのくらいの{速|はや}さで{走|はし}るか、どうやって{少|すこ}しずつ{上達|じょうたつ}するかを{話|はな}せるようになります。',
   'B1', reading, conv, tags=['fritid', 'sport', 'löpning'])
