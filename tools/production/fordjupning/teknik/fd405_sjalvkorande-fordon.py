import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
fix('s.kustbevakning.1', examples=[
 {'sv': 'Kustbevakningen kontrollerar fartygen i hamnen.', 'ja': '{沿岸警備隊|えんがんけいびたい}が{港|みなと}の{船|ふね}を{検査|けんさ}しています。'},
 {'sv': 'Kustbevakningen såg från luften att olja hade läckt ut i havet.', 'ja': '{沿岸警備隊|えんがんけいびたい}は、{空|そら}から{油|あぶら}が{海|うみ}に{流出|りゅうしゅつ}しているのを{見|み}つけました。'}],
 explanation={
 'sv': 'Kustbevakningen är en svensk myndighet som patrullerar till sjöss. Den kontrollerar fartyg, letar efter olja som har läckt ut i havet och hjälper till vid sjöräddning. Den liknar en polis på havet, men den är inte en del av Försvarsmakten.',
 'ja': '{沿岸警備隊|えんがんけいびたい}は、{海|うみ}をパトロールするスウェーデンの{役所|やくしょ}です。{船|ふね}を{検査|けんさ}したり、{海|うみ}に{流出|りゅうしゅつ}した{油|あぶら}を{探|さが}したり、{海難救助|かいなんきゅうじょ}を{手伝|てつだ}ったりします。{海|うみ}の{警察|けいさつ}のようなものですが、{軍|ぐん}の{一部|いちぶ}ではありません。'})
reading = ('Fordon utan förare', [
 'I dag provar man på många platser fordon som kör själva. För att kunna göra det måste fordonet se allt runt omkring sig. Det har kameror, radar och ofta en lidar, en sensor som skickar ut laserljus och mäter hur lång tid det tar innan ljuset kommer tillbaka. På så sätt får datorn en noggrann bild av bilar, cyklar och människor.',
 'Hur mycket ett fordon klarar själv beskrivs med automationsnivåer från 0 till 5. På nivå 0 gör föraren allt. På nivå 2, som många nya bilar har, hjälper bilen till att styra och bromsa, men föraren måste hela tiden hålla koll på vägen. Först på nivå 4 och 5 kan fordonet köra utan att någon människa behöver ingripa.',
 'Under försök med självkörande bussar sitter det oftast en säkerhetsförare i bussen. Hen kör inte själv, men kan bromsa eller styra om något går fel. Målet är att bussarna en dag ska kunna köra helt utan förare. Då fjärrövervakar personal bussarna från ett kontrollrum, där de ser bilder och data på skärmar. I några städer i USA och Kina kan man redan åka robottaxi, en taxi utan förare som man beställer med en app.',
 'Det svåra är inte att köra rakt fram, utan att reagera rätt när något oväntat händer, till exempel när ett barn springer ut på vägen. En annan svår fråga är ansvarsfrågan. Om en självkörande bil krockar, vem ska då betala: ägaren, tillverkaren eller den som skrev programmet?',
 'Även till sjöss provar man fartyg som kör själva. Men när någon är i fara på havet är det fortfarande människor som rycker ut. I Sverige gör sjöräddningen och Kustbevakningen det arbetet, och många av sjöräddningens båtar körs av frivilliga.'],
 [ch('q1', 'detail', 'Vad gör en lidar?', ['Mäter avstånd med laserljus', 'Styr bussen', 'Beställer en taxi', 'Bromsar bilen'],
     'Det har kameror, radar och ofta en lidar, en sensor som skickar ut laserljus och mäter hur lång tid det tar innan ljuset kommer tillbaka.', 'ライダーはレーザー{光|こう}を{出|だ}して、{戻|もど}ってくるまでの{時間|じかん}を{測|はか}ります。'),
  tf('q2', 'inference', 'På automationsnivå 2 kan föraren läsa en bok medan bilen kör.', False,
     'På nivå 2, som många nya bilar har, hjälper bilen till att styra och bromsa, men föraren måste hela tiden hålla koll på vägen.', 'レベル2では、{運転者|うんてんしゃ}はいつも{道路|どうろ}に{注意|ちゅうい}していなければなりません。'),
  ch('q3', 'usage', 'Vad gör en säkerhetsförare?', ['Kan ta över om något går fel', 'Kör bussen hela tiden', 'Säljer biljetter', 'Lagar lidarn'],
     'Hen kör inte själv, men kan bromsa eller styra om något går fel.', '{保安|ほあん}{運転手|うんてんしゅ}は{自分|じぶん}では{運転|うんてん}しませんが、{問題|もんだい}があればすぐに{代|か}われます。'),
  ch('q4', 'detail', 'Vad är svårt för ett självkörande fordon, enligt texten?', ['Att reagera rätt när något oväntat händer', 'Att köra rakt fram', 'Att hitta en app', 'Att se på natten'],
     'Det svåra är inte att köra rakt fram, utan att reagera rätt när något oväntat händer, till exempel när ett barn springer ut på vägen.', '{難|むずか}しいのは、{予想外|よそうがい}のことが{起|お}きたときに{正|ただ}しく{反応|はんのう}することです。'),
  tf('q5', 'inference', 'Det är inte klart vem som ska betala när en självkörande bil krockar.', True,
     'Om en självkörande bil krockar, vem ska då betala: ägaren, tillverkaren eller den som skrev programmet?', '{自動運転車|じどううんてんしゃ}が{事故|じこ}を{起|お}こしたとき、{誰|だれ}が{責任|せきにん}を{負|お}うかはまだはっきりしていません。')])
conv = ('Ni pratar om självkörande fordon och om framtidens trafik.',
 ['Skulle du våga åka i en robottaxi? Varför eller varför inte?', 'Vem tycker du ska ha ansvaret om en självkörande bil krockar?',
  'Vilka jobb tror du försvinner om fordonen kör själva?', 'Tror du att självkörande bussar passar bättre i Sverige eller i Japan?'])
fd(405, 'sjalvkorande-fordon', 'Självkörande fordon', '{自動運転車|じどううんてんしゃ}',
   'Lär dig förklara hur självkörande fordon ser sin omgivning, vad automationsnivåerna betyder och vilka svåra frågor tekniken väcker.',
   '{自動運転車|じどううんてんしゃ}がどのように{周|まわ}りを{見|み}ているか、{自動化|じどうか}レベルが{何|なに}を{意味|いみ}するか、そしてこの{技術|ぎじゅつ}がどんな{難|むずか}しい{問題|もんだい}を{生|う}むかを{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['fordon', 'automation', 'trafik'])
