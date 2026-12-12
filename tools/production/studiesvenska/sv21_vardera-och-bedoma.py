import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from dsl import *
from addsense import add_sense, set_label, set_sense
TAGS[:]=['universitet','argumentation']

# giltig.1 is 'valid (ticket, passport)'; the academic sense 'valid (reason, conclusion)' was missing (SO: giltigt skäl).
set_label('s.giltig.1','gäller')
add_sense('e.giltig',2,s('{妥当|だとう}な、{正当|せいとう}な','Som bygger på goda skäl och därför kan godtas, till exempel ett skäl eller ett svar.','{十分|じゅうぶん}な{理由|りゆう}に{基|もと}づいていて、{受|う}け{入|い}れられる。たとえば{理由|りゆう}や{答|こた}えについて{言|い}う。',
  'Sjukdom är ett giltigt skäl att stanna hemma.','{病気|びょうき}は{家|いえ}にいる{正当|せいとう}な{理由|りゆう}です。',
  lab='kan godtas',lv='B2',order=2,tags=['universitet','argumentation'],
  coll=['ett giltigt skäl','en giltig slutsats','giltig för …'],
  ex2=('Det du säger är bara giltigt för dina egna vänner, inte för alla.','あなたの{言|い}うことは{自分|じぶん}の{友人|ゆうじん}にしか{当|あ}てはまらず、すべての{人|ひと}に{当|あ}てはまるわけではありません。'),
  expl=('En giltig slutsats eller ett giltigt skäl går att godta, eftersom det bygger på något som håller. I studier frågar man ofta för vilka en slutsats är giltig: för alla, eller bara för den grupp man har undersökt? Ett giltigt pass eller en giltig biljett är något annat: de gäller och kan användas.',
        '「giltig」な{結論|けつろん}や{理由|りゆう}は、しっかりした{根拠|こんきょ}に{基|もと}づいているので{受|う}け{入|い}れることができます。{研究|けんきゅう}では、{結論|けつろん}がだれに{当|あ}てはまるのか、すべての{人|ひと}なのか、{調|しら}べたグループだけなのかをよく{問|と}います。「giltigt pass（{有効|ゆうこう}なパスポート）」や「giltig biljett（{有効|ゆうこう}な{切符|きっぷ}）」は{別|べつ}の{意味|いみ}で、{効力|こうりょく}があって{使|つか}えるということです。')))

E=[
a('nödvändig','nödvändigt nödvändiga nödvändiga','A2',
  s('{必要|ひつよう}な、{欠|か}かせない','Som man måste ha eller göra; det går inte utan.','{持|も}っていなければならない、またはしなければならない。それなしではうまくいかない。',
    'Det är nödvändigt att boka i förväg.','{前|まえ}もって{予約|よやく}することが{必要|ひつよう}です。',
    ex2=('Vi fick bara den mest nödvändiga hjälpen.','{私|わたし}たちは、{最低限|さいていげん}{必要|ひつよう}な{手助|てだす}けしか{受|う}けられませんでした。'),
    coll=['det är nödvändigt att …','nödvändig för något','om det är nödvändigt'],
    expl=('Det som är nödvändigt måste finnas eller göras, annars går det inte. Mat och vatten är nödvändiga för livet. Ordet är starkare än viktig: något viktigt är bra att ha, men utan något nödvändigt fungerar det inte alls.',
          '「nödvändig」なものは、なければならないもの、しなければならないことで、そうでないとうまくいきません。{食|た}べ{物|もの}と{水|みず}は{生|い}きるために{必要|ひつよう}です。「viktig（{大切|たいせつ}な）」より{強|つよ}い{言葉|ことば}で、{大切|たいせつ}なものはあるとよいものですが、「nödvändig」なものがないとまったく{機能|きのう}しません。')),
  inv=('SO',1)),
n('brist','en bristen brister bristerna','A2',
  s('{不足|ふそく}','När det inte finns tillräckligt av något.','あるものが{十分|じゅうぶん}にないこと。',
    'Det är brist på lärare i många kommuner.','{多|おお}くの{自治体|じちたい}で{教師|きょうし}が{不足|ふそく}しています。',
    coll=['brist på något','i brist på'],order=1,lab='för lite'),
  s('{欠点|けってん}、{不備|ふび}','Något som är fel eller inte tillräckligt bra hos något, till exempel i en text eller en undersökning.','{文章|ぶんしょう}や{調査|ちょうさ}などにある、{間違|まちが}っている{点|てん}や{十分|じゅうぶん}でない{点|てん}。',
    'Studien har flera brister.','その{研究|けんきゅう}にはいくつかの{欠点|けってん}があります。',
    lab='svag punkt',lv='B1',order=2,coll=['brister i något','en allvarlig brist','peka på brister'],
    ex2=('Den största bristen i texten är att källorna saknas.','その{文章|ぶんしょう}の{最大|さいだい}の{欠点|けってん}は、{出典|しゅってん}が{示|しめ}されていないことです。'),
    expl=('En brist i en undersökning eller en text är något som inte är tillräckligt bra, till exempel för få svar eller en källa som inte går att lita på. Man pekar på brister när man granskar ett arbete. I den andra betydelsen, brist på, saknas det helt enkelt för mycket av något.',
          '{調査|ちょうさ}や{文章|ぶんしょう}の「brist」とは、たとえば{回答|かいとう}が{少|すく}なすぎることや、{信頼|しんらい}できない{情報源|じょうほうげん}など、{十分|じゅうぶん}によくない{点|てん}のことです。{作品|さくひん}を{評価|ひょうか}するとき、{欠点|けってん}を{指摘|してき}します。もう{一|ひと}つの{意味|いみ}の「brist på」は、あるものが{足|た}りないということです。')),
  inv=('SO',1)),
a('betydande','indecl','B2',
  s('かなりの、{相当|そうとう}な','Ganska stor, så stor att det har betydelse.','{意味|いみ}を{持|も}つほど、かなり{大|おお}きい。',
    'En betydande del av svaren kom från samma kurs.','{回答|かいとう}のかなりの{部分|ぶぶん}が{同|おな}じ{講座|こうざ}から{来|き}ていました。',
    coll=['en betydande del','en betydande skillnad','betydande kostnader'],
    ex2=('Det kostar betydande summor att bygga en ny skola.','{新|あたら}しい{学校|がっこう}を{建|た}てるには、かなりの{金額|きんがく}がかかります。'),
    expl=('Betydande betyder att något är så stort att man måste räkna med det: en betydande skillnad, en betydande del. Ordet är vanligt i rapporter och nyheter. Väsentlig kan betyda nästan samma sak, men betydande handlar oftare om storlek och mängd.',
          '「betydande」は、{無視|むし}できないほど{大|おお}きいことを{表|あらわ}します：「en betydande skillnad（かなりの{違|ちが}い）」「en betydande del（かなりの{部分|ぶぶん}）」。レポートやニュースでよく{使|つか}われます。「väsentlig」もほぼ{同|おな}じ{意味|いみ}になることがありますが、「betydande」は{大|おお}きさや{量|りょう}についてよく{使|つか}われます。'),
    order=1),
  s('{重要|じゅうよう}な、{有名|ゆうめい}な','Som är viktig och känd, till exempel en konstnär eller en författare.','{芸術家|げいじゅつか}や{作家|さっか}などが、{重要|じゅうよう}で{有名|ゆうめい}な。',
    'Hon är en av landets mest betydande författare.','{彼女|かのじょ}はその{国|くに}で{最|もっと}も{重要|じゅうよう}な{作家|さっか}の{一人|ひとり}です。',lab='viktig och känd',lv='B2',order=2),
  inv='SO'),
a('väsentlig','väsentligt väsentliga väsentliga väsentligare väsentligast','B2',
  s('{本質的|ほんしつてき}な、{重要|じゅうよう}な','Som är mycket viktig för helheten; det som saken handlar om.','{全体|ぜんたい}にとってとても{大切|たいせつ}な。{物事|ものごと}の{中心|ちゅうしん}にある。',
    'Det väsentliga är att ni själva säger vad studien inte kan visa.','{大切|たいせつ}なのは、{研究|けんきゅう}で{示|しめ}せないことを{自分|じぶん}たちで{言|い}うことです。',
    coll=['det väsentliga','en väsentlig fråga','skilja det väsentliga från det oväsentliga'],
    ex2=('Han tog bara med de mest väsentliga sakerna på resan.','{彼|かれ}は{旅行|りょこう}に{本当|ほんとう}に{必要|ひつよう}なものだけを{持|も}っていきました。'),
    expl=('Det som är väsentligt är det viktigaste, det som en sak egentligen handlar om. När man sammanfattar en text ska man ta med det väsentliga och lämna bort detaljer. Väsentlig liknar viktig men låter mer formellt. Det som är nödvändigt måste finnas; det som är väsentligt är det centrala.',
          '「väsentlig」なことは、いちばん{大切|たいせつ}なこと、{物事|ものごと}が{本当|ほんとう}に{扱|あつか}っていることです。{文章|ぶんしょう}を{要約|ようやく}するときは、{本質的|ほんしつてき}なことを{入|い}れて、{細|こま}かいことは{省|はぶ}きます。「viktig」に{似|に}ていますが、よりかたく{聞|き}こえます。「nödvändig」なものはなければならないもの、「väsentlig」なものは{中心|ちゅうしん}にあるものです。'),
    order=1),
  s('かなりの、ずっと','Ganska stor; ofta i formen väsentligt: väsentligt bättre.','かなり{大|おお}きい。よく{比較|ひかく}の{言葉|ことば}の{前|まえ}で「ずっと」の{意味|いみ}で{使|つか}う。',
    'Den nya versionen är väsentligt bättre.','{新|あたら}しい{版|はん}はずっとよくなっています。',lab='ganska stor',lv='B2',order=2,
    note=('Används oftast i formen väsentligt före ett ord som bättre, större eller mer.','たいてい「väsentligt」の{形|かたち}で、「bättre」「större」「mer」などの{前|まえ}に{置|お}かれます。')),
  inv='SO'),
]
order=['s.bedöma.1','s.kritik.1','s.relevant.1','s.lämplig.1','brist','s.rimlig.1','nödvändig','väsentlig','betydande','s.giltig.2']
passive=set()
words=[{'brist':'s.brist.2'}.get(k, k if k.startswith('s.') else 's.'+k.replace(' ','-')+'.1')+('*' if k in passive else '') for k in order]
reading=('Andras ögon',[
 'Innan Karin bedömer studierna läser grupperna varandras texter. Elin och Ali läser Kenji och Saras text och ger dem kritik. Kenji är lite nervös.',
 '– Er fråga är relevant, börjar Elin. Många som kommer hit undrar hur man får svenska vänner. Metoden passar också frågan. Att prata länge med några studenter är ett lämpligt sätt att förstå hur de tänker.',
 'Sedan pekar Ali på en brist. En betydande del av dem som svarade läser samma kurs i svenska. – Då är det inte säkert att svaren säger något om alla studenter i Uppsala, säger han.',
 'Kenji tycker att kritiken är rimlig. Han och Sara bestämmer att det är nödvändigt att skriva tydligt vem som svarade och vem som inte var med.',
 'När Karin har läst den nya versionen säger hon: – Er slutsats är giltig för de studenter ni har frågat, men inte för alla. Det väsentliga är att ni säger det själva. Då kan läsaren lita på er.'],
 [ch('q1','detail','Vem ger Kenji och Sara kritik först?',['Elin och Ali','Karin','Sara','Några studenter i Uppsala'],'Elin och Ali läser Kenji och Saras text och ger dem kritik.','エリンとアリが{批評|ひひょう}をします。'),
  ch('q2','cause','Varför tycker Elin att frågan är relevant?',['Många som kommer hit undrar hur man får svenska vänner','Den är kort och enkel','Karin har bestämt den','Den handlar om siffror'],'Många som kommer hit undrar hur man får svenska vänner.','スウェーデンに{来|く}る{多|おお}くの{人|ひと}が、スウェーデン{人|じん}の{友人|ゆうじん}の{作|つく}り{方|かた}を{知|し}りたいと{思|おも}っているからです。'),
  ch('q3','usage','Vilken brist pekar Ali på?',['Många som svarade läser samma kurs','Texten har inga citat','Studien har för många svar','Metoden passar inte frågan'],'En betydande del av dem som svarade läser samma kurs i svenska.','{回答者|かいとうしゃ}のかなりの{部分|ぶぶん}が{同|おな}じスウェーデン{語|ご}の{講座|こうざ}を{受|う}けています。'),
  tf('q4','detail','Kenji blir arg på Ali för kritiken.',False,'Kenji tycker att kritiken är rimlig.','ケンジはその{批判|ひはん}を{妥当|だとう}だと{思|おも}っています。'),
  tf('q5','inference','Karin tycker att slutsatsen gäller alla studenter i Uppsala.',False,'Er slutsats är giltig för de studenter ni har frågat, men inte för alla.','{結論|けつろん}は{質問|しつもん}した{学生|がくせい}にしか{当|あ}てはまりません。')])
conv=('Ni pratar om att ge och få kritik på ett arbete.',
 ['Hur känns det när någon ger dig kritik?','Hur ger man kritik som är rimlig och inte elak?','Vad är det väsentliga i en bra text, tycker du?','Vad är nödvändigt för att du ska lita på en undersökning?'])
module('vardera-och-bedoma','SWC-KUL-07-03-07','{評価|ひょうか}する・{判断|はんだん}する',
 'Hur man värderar ett arbete på ett sakligt sätt: att se om en fråga och en metod passar ihop, att peka på svagheter utan att vara elak och att säga för vem en slutsats gäller.',
 '{作品|さくひん}を{客観的|きゃっかんてき}に{評価|ひょうか}する{方法|ほうほう}を{学|まな}びます。{問|と}いと{方法|ほうほう}が{合|あ}っているかを{見|み}ること、{意地悪|いじわる}にならずに{弱|よわ}い{点|てん}を{指摘|してき}すること、そして{結論|けつろん}がだれに{当|あ}てはまるかを{言|い}うことがわかります。',
 'B2',[prev('m.dra-slutsatser')],words,reading,conv,E,4867+21)
