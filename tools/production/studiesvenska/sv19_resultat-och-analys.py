import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from dsl import *
from addsense import add_sense, set_label, set_sense
TAGS[:]=['universitet','forskning']
set_sense('s.belysa.2',examples=[{'sv':'Boken belyser hur det är att vara ny i ett land.','ja':'その{本|ほん}は、ある{国|くに}に{来|き}たばかりの{人|ひと}がどう{感|かん}じるかに{光|ひかり}を{当|あ}てています。'},{'sv':'Artikeln belyste problemet från flera håll.','ja':'その{記事|きじ}は、その{問題|もんだい}をさまざまな{角度|かくど}から{明|あき}らかにしました。'}])

# Strict vocabulary: other senses and existing senses rewritten with core words + earlier modules.
set_sense('s.mönster.2',examples=[
  {'sv':'Diagrammet visar ett tydligt mönster: fler köper mat på fredagar.','ja':'そのグラフには、{金曜日|きんようび}に{食料品|しょくりょうひん}を{買|か}う{人|ひと}が{多|おお}いという、はっきりしたパターンが{表|あらわ}れています。'},
  {'sv':'Priserna följer samma mönster varje år.','ja':'{価格|かかく}は{毎年|まいとし}{同|おな}じパターンをたどります。'}],
  explanation={'sv':'Ett mönster i data är något som kommer tillbaka: varje måndag är det många människor på bussen, varje sommar säljs mycket glass. När man har hittat ett mönster kan man ofta gissa vad som händer nästa gång. En trend går åt ett håll, uppåt eller nedåt, under lång tid, men ett mönster kommer tillbaka om och om igen. Man talar också om mönster i hur människor gör, till exempel när de sover eller äter.',
    'ja':'データのパターンとは、くり{返|かえ}し{現|あらわ}れるものです。{毎週月曜日|まいしゅうげつようび}はバスに{乗|の}る{人|ひと}が{多|おお}い、{毎年夏|まいとしなつ}はアイスクリームがよく{売|う}れる、といったことです。パターンが{見|み}つかれば、{次|つぎ}に{何|なに}が{起|お}こるかをある{程度|ていど}{予想|よそう}できます。「trend（{傾向|けいこう}）」は{長|なが}い{期間|きかん}に{上|うえ}か{下|した}の{一|ひと}つの{方向|ほうこう}へ{動|うご}くことですが、パターンは{何度|なんど}もくり{返|かえ}されます。{人|ひと}がいつ{寝|ね}たり{食|た}べたりするかなど、{人|ひと}の{行動|こうどう}のパターンについても{言|い}います。'})
set_sense('s.mönster.1',examples=[
  {'sv':'Tröjan har ett mönster med blommor.','ja':'そのセーターには{花|はな}の{模様|もよう}があります。'},
  {'sv':'Hon målade ett mönster av små blå prickar på koppen.','ja':'{彼女|かのじょ}はカップに{小|ちい}さな{青|あお}い{水玉|みずたま}の{模様|もよう}を{描|か}きました。'}])
set_sense('s.mönster.3',defSv='Ett papper med former som man följer när man syr eller stickar något.',
  examples=[{'sv':'Hon syr en tröja efter ett mönster.','ja':'{彼女|かのじょ}は{型紙|かたがみ}どおりにセーターを{縫|ぬ}っています。'}])
set_sense('s.fenomen.1',explanation={'sv':'Ett fenomen kan vara något i naturen, som norrsken, eller något i samhället, som ett nytt fenomen på nätet. Hos Kant betyder fenomen saker så som de visar sig för oss.',
  'ja':'「fenomen」は、オーロラのような{自然|しぜん}の{現象|げんしょう}にも、「ネット{上|じょう}の{新|あたら}しい{現象|げんしょう}」のような{社会|しゃかい}の{出来事|できごと}にも{使|つか}います。カントの{哲学|てつがく}では、{物|もの}が{私|わたし}たちに{現|あらわ}れるままの{姿|すがた}を「{現象|げんしょう}」と{呼|よ}びます。'})
set_sense('s.underlag.1',defSv='Fakta och papper som man behöver för att kunna bestämma något.',defJa='{何|なに}かを{決|き}めるために{必要|ひつよう}な{事実|じじつ}や{書類|しょるい}。',
  examples=[{'sv':'Siffrorna blev underlag för beslutet.','ja':'その{数字|すうじ}が{決定|けってい}の{判断材料|はんだんざいりょう}になりました。'},
            {'sv':'Politikerna tycker att de har för lite underlag för att bestämma sig.','ja':'{政治家|せいじか}たちは、{決|き}めるための{材料|ざいりょう}が{少|すく}なすぎると{考|かんが}えています。'}],
  explanation={'sv':'Ett underlag är det man bygger ett beslut på. När politiker eller chefer ska bestämma något, behöver de ett bra underlag: fakta, siffror och olika uppfattningar. Ordet används också på arbetsplatser och i forskning.',
    'ja':'「underlag」は、{決定|けってい}のもとになるものです。{政治家|せいじか}や{上司|じょうし}が{何|なに}かを{決|き}めるときには、{事実|じじつ}や{数字|すうじ}、さまざまな{意見|いけん}といった、よい{判断材料|はんだんざいりょう}が{必要|ひつよう}です。{職場|しょくば}や{研究|けんきゅう}でもよく{使|つか}う{言葉|ことば}です。'})
set_sense('s.underlag.2',defSv='Det som något ligger eller står på, till exempel marken.',defJa='{地面|じめん}など、{物|もの}が{置|お}かれたり{立|た}ったりしている{下|した}の{面|めん}。')
set_sense('s.belysa.1',defSv='Lysa på något med en lampa eller ett annat starkt ljus.',defJa='ランプやほかの{強|つよ}い{光|ひかり}で{何|なに}かを{照|て}らす。',
  examples=[{'sv':'Två starka lampor belyser huset.','ja':'{二|ふた}つの{強|つよ}いライトが{家|いえ}を{照|て}らしています。'},
            {'sv':'Hon belyste koppen från sidan, så att formen syntes tydligt.','ja':'{彼女|かのじょ}はカップを{横|よこ}から{照|て}らして、{形|かたち}がはっきり{見|み}えるようにしました。'}])
set_sense('s.belysa.2',explanation={'sv':'Att belysa en fråga är som att lysa med en lampa på den: plötsligt syns saker som man inte såg förut. Ordet används i texter, nyheter och skolarbeten. Beröra betyder bara att man tar upp ett ämne, men belysa betyder att man visar det tydligt.',
  'ja':'{問題|もんだい}を「belysa」するのは、そこにランプの{光|ひかり}を{当|あ}てるようなものです。{今|いま}まで{見|み}えなかったところが{急|きゅう}に{見|み}えてきます。{文章|ぶんしょう}やニュース、{学校|がっこう}のレポートで{使|つか}います。「beröra」は{話題|わだい}を{取|と}り{上|あ}げるだけですが、「belysa」ははっきり{見|み}せるという{意味|いみ}です。'})

E=[
n('resultat','ett resultatet resultat resultaten','A2',
  s('{結果|けっか}','Det som blir följden av ett arbete, en undersökning eller något som har hänt.','{作業|さぎょう}や{調査|ちょうさ}、できごとの{後|あと}に{出|で}てくるもの。',
    'Resultatet av undersökningen kommer i maj.','{調査|ちょうさ}の{結果|けっか}は5{月|がつ}に{出|で}ます。',
    coll=['få ett resultat','visa ett resultat','studiens resultat'],
    ex2=('Våra resultat visar att de flesta läser på kvällen.','{私|わたし}たちの{結果|けっか}は、ほとんどの{人|ひと}が{夜|よる}に{読書|どくしょ}することを{示|しめ}しています。'),
    expl=('Ett resultat är det man får fram när något är klart, till exempel svaren från en undersökning. I en studie skriver man först vad man har kommit fram till, resultatet, och sedan vad det betyder. Ordet används ofta i plural: studiens resultat.',
          '「resultat」は、{何|なに}かが{終|お}わったときに{得|え}られるもので、たとえば{調査|ちょうさ}の{答|こた}えです。{研究|けんきゅう}ではまず{明|あき}らかになったこと、つまり{結果|けっか}を{書|か}き、それからその{意味|いみ}を{書|か}きます。「studiens resultat（{研究|けんきゅう}の{結果|けっか}）」のように、よく{複数形|ふくすうけい}で{使|つか}います。'),
    order=1),
  s('（{試合|しあい}や{試験|しけん}の）{成績|せいせき}、{記録|きろく}','Hur bra det går i sport eller i ett prov, till exempel en tid eller ett antal rätt.','スポーツや{試験|しけん}でどれくらいよくできたか。たとえばタイムや{正解|せいかい}の{数|かず}。',
    'Hon fick sitt bästa resultat i år.','{彼女|かのじょ}は{今年|ことし}、{自己最高|じこさいこう}の{記録|きろく}を{出|だ}しました。',lab='i sport eller prov',lv='A2',order=2),
  inv=('SO',1)),
v('framträda','2 framträder framträdde framträtt framträd','B2',
  s('{現|あらわ}れる、はっきりしてくる','Bli tydligt, eller börja synas, ofta lite i taget.','たいてい{少|すこ}しずつ、はっきりしてくる、{見|み}えてくる。',
    'När vi räknade svaren framträdde ett tydligt mönster.','{答|こた}えを{数|かぞ}えると、はっきりとしたパターンが{現|あらわ}れました。',
    coll=['ett mönster framträder','framträda tydligt','en bild framträder'],
    ex2=('Ur mörkret framträdde en båt.','{暗|くら}やみの{中|なか}から{一隻|いっせき}の{船|ふね}が{現|あらわ}れました。'),
    expl=('Det som framträder börjar synas eller blir tydligt, ofta lite i taget, som en bild som kommer fram. I texter om forskning skriver man att ett mönster eller en bild framträder när man har gått igenom sina data. Ordet säger att det inte syntes från början.',
          '「framträda」するものは、たいてい{少|すこ}しずつ、{絵|え}が{浮|う}かび{上|あ}がるように、{見|み}えてきたりはっきりしてきたりします。{研究|けんきゅう}の{文章|ぶんしょう}では、データを{調|しら}べたあとでパターンや{全体像|ぜんたいぞう}が「framträda」すると{書|か}きます。{最初|さいしょ}は{見|み}えていなかったことを{表|あらわ}します。'),
    order=1),
  s('（{人前|ひとまえ}に）{出|で}る、{出演|しゅつえん}する','Visa sig inför många människor, till exempel för att sjunga eller tala.','{歌|うた}ったり{話|はな}したりするために、{大勢|おおぜい}の{人|ひと}の{前|まえ}に{出|で}る。',
    'Hon framträdde i tv för första gången.','{彼女|かのじょ}は{初|はじ}めてテレビに{出演|しゅつえん}しました。',lab='inför publik',lv='B2',order=2),
  inv='SO'),
v('visa sig','1 visar_sig visade_sig visat_sig visa_dig','B1',
  s('（〜だと）わかる、{判明|はんめい}する','Bli känt, ofta efter en tid, att något är på ett visst sätt.','しばらくして、あることがある{状態|じょうたい}だとわかる。',
    'Det visade sig att nästan alla läste på kvällen.','ほとんどの{人|ひと}が{夜|よる}に{読書|どくしょ}していることがわかりました。',
    coll=['det visade sig att …','visa sig vara …'],
    ex2=('Den nya metoden visade sig vara bättre.','{新|あたら}しい{方法|ほうほう}のほうがよいことがわかりました。'),
    expl=('Det visade sig att … säger man när man får veta något som man inte visste förut, ofta efter att ha väntat eller tagit reda på saken. Man kan också säga att något visar sig vara bra eller fel. Det man har fått veta är nytt och kanske inte det man trodde.',
          '「det visade sig att …」は、それまで{知|し}らなかったことを、たいてい{待|ま}ったり{調|しら}べたりしたあとで{知|し}るときに{言|い}います。「visa sig vara bra/fel（よい／{間違|まちが}いだとわかる）」とも{言|い}います。わかったことは{新|あたら}しく、{思|おも}いがけないことかもしれません。'),
    order=1),
  s('{姿|すがた}を{見|み}せる、{現|あらわ}れる','Komma fram så att man kan se det eller den.','{見|み}えるように{出|で}てくる。',
    'Till slut visade sig solen.','とうとう{太陽|たいよう}が{顔|かお}を{出|だ}しました。',lab='synas',lv='B1',order=2),
  inv='SO'),
]
order=['resultat','s.data.1','s.analysera.1','s.analys.1','s.mönster.2','framträda','visa sig','s.fenomen.1','s.underlag.1','s.belysa.2']
passive=set()
words=[(k if k.startswith('s.') else 's.'+k.replace(' ','-')+'.1')+('*' if k in passive else '') for k in order]
reading=('Vad säger svaren?',[
 'Efter tre veckor har Kenji och Sara samlat in sina data: 112 svar på frågorna på nätet och fem långa samtal. Nu ska de analysera allt.',
 'Först räknar de svaren. Snart framträder ett tydligt mönster: de som har svenska vänner pratar mer svenska varje dag. Det visar sig också att många lär sig nya ord från filmer och tv.',
 'I samtalen hittar de något som de inte hade väntat sig. Flera studenter berättar att svenskar ofta svarar på engelska när de försöker prata svenska. Karin säger att det är ett känt fenomen i Sverige.',
 '– Ert resultat är intressant, säger Karin. Men i analysen måste ni förklara vad siffrorna betyder, inte bara visa dem. Och fem samtal är ett litet underlag. Ni kan inte säga att det gäller alla.',
 'Kenji och Sara skriver om sina texter. Med korta citat från samtalen belyser de hur det känns att vilja prata svenska och få svar på engelska. Nu förstår den som läser mer än vad siffrorna kan visa.'],
 [ch('q1','detail','Vilka data har Kenji och Sara samlat in?',['112 svar på nätet och fem samtal','Fem svar på nätet och 112 samtal','Bara siffror från en myndighet','Citat från böcker'],'… 112 svar på frågorna på nätet och fem långa samtal.','{質問|しつもん}への112の{回答|かいとう}と、{五|いつ}つの{長|なが}い{会話|かいわ}です。'),
  ch('q2','detail','Vilket mönster framträder när de räknar svaren?',['De som har svenska vänner pratar mer svenska','De som tittar på tv pratar mindre svenska','Alla pratar svenska lika mycket','De som bor ensamma pratar mest svenska'],'Snart framträder ett tydligt mönster: de som har svenska vänner pratar mer svenska varje dag.','スウェーデン{人|じん}の{友人|ゆうじん}がいる{人|ひと}ほど、{毎日|まいにち}スウェーデン{語|ご}をよく{話|はな}します。'),
  ch('q3','usage','Varför säger Karin att fem samtal är ett litet underlag?',['Man kan inte säga att resultatet gäller alla','Samtalen var för korta','Studenterna talade engelska','Samtalen var på nätet'],'Och fem samtal är ett litet underlag. Ni kan inte säga att det gäller alla.','{五|いつ}つの{会話|かいわ}だけでは、すべての{人|ひと}に{当|あ}てはまるとは{言|い}えないからです。'),
  tf('q4','detail','Många studenter lär sig nya ord från filmer och tv.',True,'Det visar sig också att många lär sig nya ord från filmer och tv.','{多|おお}くの{人|ひと}が{映画|えいが}やテレビから{新|あたら}しい{単語|たんご}を{覚|おぼ}えています。'),
  tf('q5','inference','Enligt Karin räcker det att visa siffrorna i analysen.',False,'Men i analysen måste ni förklara vad siffrorna betyder, inte bara visa dem.','{数字|すうじ}を{見|み}せるだけでなく、その{意味|いみ}を{説明|せつめい}しなければなりません。')])
conv=('Ni pratar om att förstå siffror och svar från en undersökning.',
 ['Har du varit med i en undersökning? Vad handlade den om?','Vilket mönster ser du i hur du själv lär dig svenska?','Har du också fått svar på engelska när du pratar svenska? Hur kändes det?','Vad är skillnaden mellan resultat och analys?'])
module('resultat-och-analys','SWC-KUL-07-03-05','{結果|けっか}と{分析|ぶんせき}',
 'Hur man berättar vad en undersökning har kommit fram till: att gå igenom svar och siffror, att se vad som upprepas och att förklara vad det betyder i stället för att bara visa det.',
 '{調査|ちょうさ}で{明|あき}らかになったことの{伝|つた}え{方|かた}を{学|まな}びます。{回答|かいとう}や{数字|すうじ}を{調|しら}べること、くり{返|かえ}し{現|あらわ}れるものに{気|き}づくこと、そしてただ{見|み}せるのではなく、その{意味|いみ}を{説明|せつめい}することがわかります。',
 'B2',[prev('m.syfte-och-metod')],words,reading,conv,E,4867+19)
