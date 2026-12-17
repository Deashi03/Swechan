import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fo import *
fix('s.direkt-bevis.1', explanation={
 'sv': 'I ett direkt bevis börjar man med det man redan vet, till exempel axiom eller satser, och drar slutsatser en i taget tills man kommer fram till det man ville visa. Det är det vanligaste sättet att bevisa något. Motsatsen är att man går en omväg, till exempel med ett motsägelsebevis.',
 'ja': '「direkt bevis」では、{公理|こうり}や{定理|ていり}など、すでにわかっていることから{始|はじ}め、{結論|けつろん}を{一|ひと}つずつ{導|みちび}いて、{示|しめ}したかったことにたどり{着|つ}きます。もっともよく{使|つか}われる{証明|しょうめい}の{方法|ほうほう}です。その{反対|はんたい}は、{背理法|はいりほう}のように{回|まわ}り{道|みち}をする{証明|しょうめい}です。'})
fix('s.motsägelsebevis.1', explanation={
 'sv': 'I ett motsägelsebevis antar man att det man vill visa är fel. Sedan drar man slutsatser tills man kommer fram till något omöjligt, till exempel att ett tal är både jämnt och udda. Då måste antagandet vara fel, och det man ville visa är sant. Metoden är mycket gammal och användes redan i antikens Grekland.',
 'ja': '「motsägelsebevis」では、{示|しめ}したいことが{間違|まちが}っていると{仮定|かてい}します。そこから{結論|けつろん}を{導|みちび}いていくと、ある{数|かず}が{偶数|ぐうすう}でもあり{奇数|きすう}でもある、といった{不可能|ふかのう}なことにたどり{着|つ}きます。だから{仮定|かてい}が{間違|まちが}っていて、{示|しめ}したかったことが{正|ただ}しいとわかります。とても{古|ふる}い{方法|ほうほう}で、{古代|こだい}ギリシャですでに{使|つか}われていました。'})
fix('s.induktionsbevis.1', explanation={
 'sv': 'Ett induktionsbevis har två steg. Först visar man att påståendet gäller för det första talet, oftast 1. Sedan visar man att om det gäller för ett tal n, så gäller det också för n + 1. Då gäller det för alla positiva heltal, ungefär som när en rad brickor faller: den första faller, och varje bricka får nästa att falla.',
 'ja': '「induktionsbevis」には{二|ふた}つの{段階|だんかい}があります。まず、{命題|めいだい}が{最初|さいしょ}の{数|かず}（たいていは1）で{成|な}り{立|た}つことを{示|しめ}します。{次|つぎ}に、ある{数|かず}nで{成|な}り{立|た}てば、n + 1でも{成|な}り{立|た}つことを{示|しめ}します。するとすべての{正|せい}の{整数|せいすう}で{成|な}り{立|た}ちます。{並|なら}べたドミノのように、{最初|さいしょ}の{一枚|いちまい}が{倒|たお}れ、どの{一枚|いちまい}も{次|つぎ}を{倒|たお}すのと{似|に}ています。'})
fix('s.kant.2', explanation={
 'sv': 'En kant i en graf visar att två noder hänger ihop, till exempel att det går en väg, en flyglinje eller en kabel mellan dem. En kant kan ha en riktning, som en gata där man bara får köra åt ett håll, och den kan ha ett tal, till exempel avståndet. I vardagen betyder kant den smala delen längst ut på något, till exempel bordskanten.',
 'ja': 'グラフの「kant」は、{二|ふた}つの{頂点|ちょうてん}がつながっていることを{示|しめ}します。たとえば、{道|みち}や{航空路線|こうくうろせん}やケーブルがあるということです。{一方通行|いっぽうつうこう}の{道|みち}のように{向|む}きがあることも、{距離|きょり}などの{数|かず}がついていることもあります。ふだんの{言葉|ことば}では、テーブルの{縁|ふち}のように、ものの{一番|いちばん}{外側|そとがわ}の{部分|ぶぶん}という{意味|いみ}です。'})
fix('s.riktad-graf.1',
 examples=[{'sv': 'En stad med många gator där man bara får köra åt ett håll kan beskrivas med en riktad graf.', 'ja': '{一方通行|いっぽうつうこう}の{道|みち}が{多|おお}い{町|まち}は、{有向|ゆうこう}グラフで{表|あらわ}せます。'},
  {'sv': 'I en riktad graf ritar man kanterna som pilar.', 'ja': '{有向|ゆうこう}グラフでは、{辺|へん}を{矢印|やじるし}で{描|か}きます。'}],
 explanation={
 'sv': 'I en riktad graf ritar man kanterna som pilar. Att det går en pil från A till B betyder inte att man kan gå från B till A. Riktade grafer används till exempel för gator där man bara får köra åt ett håll, för vem som följer vem på sociala medier och för länkar mellan webbsidor.',
 'ja': '「riktad graf」では{辺|へん}を{矢印|やじるし}で{描|か}きます。AからBへ{矢印|やじるし}があっても、BからAへ{行|い}けるとはかぎりません。{一方通行|いっぽうつうこう}の{道|みち}、SNSで{誰|だれ}が{誰|だれ}をフォローしているか、ウェブページどうしのリンクなどに{使|つか}われます。'})
fix('s.förbindelse.2', examples=[{'sv': 'Polisen letar efter en förbindelse mellan de två bränderna.', 'ja': '{警察|けいさつ}は、{二|ふた}つの{火事|かじ}の{間|あいだ}のつながりを{探|さが}しています。'}])
reading = ('Hur vet man att något är sant?', [
 'I matematiken räcker det inte att något verkar stämma. Man måste bevisa det. Allt bygger på några få axiom, grundregler som man accepterar utan bevis. Från dem bevisar man satser, steg för steg.',
 'Det vanligaste är ett direkt bevis. Man vill till exempel visa att summan av två jämna tal är jämn. Två jämna tal kan skrivas 2a och 2b. Summan är 2a + 2b = 2(a + b), som är jämn, vilket skulle bevisas.',
 'I ett motsägelsebevis antar man i stället att det man vill visa är fel. Anta att det finns ett största heltal, N. Men N + 1 är ännu större. Det är en motsägelse, så det finns inget största heltal.',
 'Ett induktionsbevis liknar en lång rad med brickor. Först visar man att påståendet gäller för talet 1: den första brickan faller. Sedan visar man att om det gäller för ett tal, gäller det också för nästa. Då faller alla brickorna.',
 'Bevis används också om grafer, alltså punkter och kanter mellan dem. En karta över flygets förbindelser mellan städer är en graf. Om man bara kan resa åt ett håll längs varje kant, är det en riktad graf. I ett träd, en graf som delar sig i grenar, kallas punkterna längst ut för löv.'],
 [ch('q1', 'detail', 'Vad är ett axiom?', ['En grundregel som man accepterar utan bevis', 'En sats som har bevisats', 'Ett bevis i två steg', 'En punkt längst ut i ett träd'],
     'Allt bygger på några få axiom, grundregler som man accepterar utan bevis.', '{公理|こうり}は、{証明|しょうめい}なしに{認|みと}める{基本|きほん}の{決|き}まりです。'),
  tf('q2', 'detail', 'Summan av två jämna tal kan skrivas 2(a + b).', True,
     'Summan är 2a + 2b = 2(a + b), som är jämn, vilket skulle bevisas.', '2a + 2b ＝ 2(a + b) なので、{和|わ}は{偶数|ぐうすう}です。'),
  ch('q3', 'usage', 'Vad gör man först i ett motsägelsebevis?', ['Antar att det man vill visa är fel', 'Visar att det gäller för talet 1', 'Ritar en graf', 'Skriver vilket skulle bevisas'],
     'I ett motsägelsebevis antar man i stället att det man vill visa är fel.', '{背理法|はいりほう}では、まず{示|しめ}したいことが{間違|まちが}っていると{仮定|かてい}します。'),
  tf('q4', 'inference', 'I ett induktionsbevis räcker det att visa att påståendet gäller för talet 1.', False,
     'Sedan visar man att om det gäller för ett tal, gäller det också för nästa.', '1で{成|な}り{立|た}つことに{加|くわ}えて、{次|つぎ}の{数|かず}でも{成|な}り{立|た}つことを{示|しめ}す{必要|ひつよう}があります。'),
  ch('q5', 'detail', 'Vad kallas punkterna längst ut i ett träd?', ['Löv', 'Kanter', 'Axiom', 'Förbindelser'],
     'I ett träd, en graf som delar sig i grenar, kallas punkterna längst ut för löv.', '{木|き}のいちばん{端|はし}の{点|てん}は「löv（{葉|は}）」と{呼|よ}ばれます。')])
conv = ('Ni pratar om bevis och om hur man kan veta att något är sant.',
 ['Vad betyder det att bevisa något i vardagen, jämfört med i matematiken?', 'Kan du förklara med egna ord varför det inte finns något största heltal?',
  'Vilka förbindelser använder du när du reser hem till Japan eller till en annan stad?', 'Kan du rita ett träd över din familj? Vilka är löven?'])
fo(130, 'bevismetoder', 'Bevismetoder', '{証明|しょうめい}の{方法|ほうほう}',
   'Lär dig förklara hur man bevisar något i matematiken på några olika sätt, och beskriva grafer och träd med punkter och kanter.',
   '{数学|すうがく}で{何|なに}かを{証明|しょうめい}するいくつかの{方法|ほうほう}を{説明|せつめい}し、{点|てん}と{辺|へん}を{使|つか}ってグラフや{木|き}を{説明|せつめい}できるようになります。',
   'C1', reading, conv, tags=['matematik', 'logik'])
