import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fo import *
fix('s.linjärprogrammering.1', explanation={
 'sv': 'Linjärprogrammering utvecklades under och efter andra världskriget, för att planera transporter och material. Bivillkoren bildar ett område i ett diagram, och om det finns en bästa lösning, finns det alltid en sådan i ett av områdets hörn. Namnet kommer från ett ord för planering och har inget med datorprogram att göra.',
 'ja': '{線形計画法|せんけいけいかくほう}は、{第二次世界大戦中|だいにじせかいたいせんちゅう}からその{後|ご}にかけて、{輸送|ゆそう}や{物資|ぶっし}の{計画|けいかく}のために{発展|はってん}しました。{制約条件|せいやくじょうけん}はグラフ{上|じょう}に{一|ひと}つの{領域|りょういき}を{作|つく}り、{最適|さいてき}な{解|かい}があれば、その{領域|りょういき}の{角|かど}のどれかに{必|かなら}ず{一|ひと}つはあります。ここでの「programmering」は「{計画|けいかく}」という{意味|いみ}で、コンピューターのプログラムを{書|か}くことではありません。'})
fix('s.schemaläggning.1', explanation={
 'sv': 'Schemaläggning är ett vanligt problem på arbetsplatser. På ett sjukhus måste det alltid finnas personal, men ingen får jobba för mycket, och alla har olika önskemål. I en skola får två klasser inte vara i samma rum samtidigt. Datorer kan hjälpa till att hitta ett bra schema.',
 'ja': 'スケジューリングは{職場|しょくば}でよくある{問題|もんだい}です。{病院|びょういん}にはいつも{職員|しょくいん}がいなければなりませんが、{誰|だれ}も{働|はたら}きすぎてはいけませんし、{希望|きぼう}も{人|ひと}それぞれです。{学校|がっこう}では、{二|ふた}つのクラスが{同時|どうじ}に{同|おな}じ{部屋|へや}を{使|つか}うことはできません。コンピューターがよい{予定表|よていひょう}を{見|み}つける{手助|てだす}けをしてくれます。'})
fix('s.kontrollsiffra.1', explanation={
 'sv': 'Kontrollsiffror finns i personnummer, kontonummer, streckkoder och kortnummer. Om man skriver fel på en siffra, stämmer inte kontrollsiffran, och datorn säger till direkt. En kontrollsiffra skyddar inte mot den som vill lura systemet. Den är till för att hitta misstag.',
 'ja': 'チェックディジットは、{個人番号|こじんばんごう}、{口座番号|こうざばんごう}、バーコード、カード{番号|ばんごう}などについています。{数字|すうじ}を{一|ひと}つ{書|か}き{間違|まちが}えるとチェックディジットが{合|あ}わなくなり、コンピューターがすぐに{知|し}らせてくれます。{仕組|しく}みをだまそうとする{人|ひと}を{防|ふせ}ぐものではなく、{間違|まちが}いを{見|み}つけるためのものです。'})
reading = ('Hemligheter och planer', [
 'Kryptografi är läran om hur man skriver meddelanden så att bara rätt person kan läsa dem. Ett av de äldsta chiffren flyttar varje bokstav tre steg i alfabetet, så att A blir D. Det är lätt att knäcka, eftersom det bara finns några få sätt att flytta bokstäverna.',
 'Modern kryptografi bygger på talteori. Med en öppen nyckel kan vem som helst kryptera ett meddelande till en bank, men bara banken kan läsa det. Metoden använder en envägsfunktion: det är lätt att ta två stora primtal gånger varandra, men nästan omöjligt att göra primtalsfaktoriseringen av svaret.',
 'Inte allt handlar om hemligheter. Den sista siffran i ett personnummer är en kontrollsiffra. Den räknas fram från de andra siffrorna, så att datorn märker direkt om någon har skrivit fel.',
 'Matematik används också för att planera. Ett sjukhus behöver en schemaläggning där det alltid finns personal, men där ingen jobbar för mycket. Sådana krav kallas bivillkor. Om målfunktionen och alla bivillkor kan ritas som raka linjer, kan man hitta den bästa lösningen med linjärprogrammering.',
 'För att planera behöver man ofta en matematisk modell av verkligheten. I modellen finns parametrar, tal som man kan ändra, till exempel hur många som kommer till sjukhuset varje timme. Om man ändrar en parameter kan man se hur planen påverkas.'],
 [ch('q1', 'detail', 'Vad blir bokstaven A i det gamla chiffret?', ['D', 'B', 'C', 'Z'],
     'Ett av de äldsta chiffren flyttar varje bokstav tre steg i alfabetet, så att A blir D.', '{文字|もじ}を3つずらすので、AはDになります。'),
  tf('q2', 'inference', 'Med en öppen nyckel kan vem som helst läsa bankens meddelanden.', False,
     'Med en öppen nyckel kan vem som helst kryptera ett meddelande till en bank, men bara banken kan läsa det.', '{公開鍵|こうかいかぎ}で{暗号化|あんごうか}はだれでもできますが、{読|よ}めるのは{銀行|ぎんこう}だけです。'),
  ch('q3', 'usage', 'Varför finns det en kontrollsiffra i personnumret?', ['För att datorn ska märka om någon har skrivit fel', 'För att göra numret hemligt', 'För att kryptera meddelanden', 'För att planera personalens arbete'],
     'Den räknas fram från de andra siffrorna, så att datorn märker direkt om någon har skrivit fel.', 'チェックディジットがあると、{書|か}き{間違|まちが}いにコンピューターがすぐ{気|き}づきます。'),
  ch('q4', 'detail', 'Vad kallas krav som en lösning måste klara?', ['Bivillkor', 'Parametrar', 'Chiffer', 'Kontrollsiffror'],
     'Sådana krav kallas bivillkor.', 'そのような{条件|じょうけん}を{制約条件|せいやくじょうけん}と{言|い}います。'),
  tf('q5', 'detail', 'I en matematisk modell kan man ändra en parameter för att se hur planen påverkas.', True,
     'Om man ändrar en parameter kan man se hur planen påverkas.', 'パラメーターを{変|か}えると、{計画|けいかく}がどう{変|か}わるかがわかります。')])
conv = ('Ni pratar om hur matematik skyddar information och hjälper till att planera.',
 ['Har du skrivit hemliga meddelanden som barn? Hur gjorde du?', 'Var i vardagen använder du kryptografi utan att tänka på det?',
  'Vilka bivillkor har du när du planerar din vecka?', 'Vilka parametrar skulle du ändra i en modell av trafiken där du bor?'])
fo(161, 'kryptografi-och-optimering', 'Kryptografi och optimering', '{暗号|あんごう}と{最適化|さいてきか}',
   'Lär dig förklara hur matematik gör meddelanden hemliga och hittar fel i nummer, och hur man med modeller och krav kan planera på bästa sätt.',
   '{数学|すうがく}がどのようにメッセージを{秘密|ひみつ}にし、{番号|ばんごう}の{間違|まちが}いを{見|み}つけるのかを{説明|せつめい}し、モデルと{条件|じょうけん}を{使|つか}ってもっともよい{計画|けいかく}を{立|た}てる{方法|ほうほう}を{説明|せつめい}できるようになります。',
   'C1', reading, conv, tags=['matematik', 'tillämpad matematik'])
