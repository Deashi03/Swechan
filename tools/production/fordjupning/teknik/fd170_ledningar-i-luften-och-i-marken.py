import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
fix('s.luftledning.1', examples=[
 {'sv': 'Luftledningar är känsliga för hård vind och snö.', 'ja': '{架空電線|かくうでんせん}は{強風|きょうふう}や{雪|ゆき}に{弱|よわ}いです。'},
 {'sv': 'Nätföretaget tar bort luftledningarna i byn.', 'ja': '{送配電会社|そうはいでんがいしゃ}が{村|むら}の{架空電線|かくうでんせん}を{撤去|てっきょ}します。'}])
fix('s.jordkabel.1', explanation={'sv': 'En jordkabel klarar hård vind, snö och fallande träd mycket bättre än en luftledning. Den är dyrare att lägga och tar längre tid att laga, eftersom man måste gräva för att hitta felet. Man säger att man lägger eller gräver ner jordkabel.',
 'ja': '{地中|ちちゅう}ケーブルは、{強風|きょうふう}や{雪|ゆき}、{倒|たお}れてくる{木|き}に、「luftledning（{架空電線|かくうでんせん}）」よりずっと{強|つよ}いです。ただし、{設置|せっち}する{費用|ひよう}が{高|たか}く、{故障|こしょう}の{場所|ばしょ}を{見|み}つけるために{掘|ほ}らなければならないので、{修理|しゅうり}に{時間|じかん}がかかります。「lägga jordkabel」「gräva ner jordkabel」と{言|い}います。'})
fix('s.transformatorstation.1', defSv='Ett stort område med stora transformatorer, ofta bakom ett högt staket, där spänningen i elnätet höjs eller sänks.',
 explanation={'sv': 'En transformatorstation är en stor station, ofta med flera transformatorer och ett högt staket runt. Där möts ledningar med olika spänning. En nätstation är mycket mindre och står inne i bostadsområdet. I vardagen säger man ofta bara station.',
 'ja': '「transformatorstation」は{大|おお}きな{変電所|へんでんしょ}で、たいてい{変圧器|へんあつき}がいくつもあり、{高|たか}いフェンスに{囲|かこ}まれています。そこでは{電圧|でんあつ}の{違|ちが}う{送電線|そうでんせん}がつながります。「nätstation」はずっと{小|ちい}さく、{住宅地|じゅうたくち}の{中|なか}にあります。ふだんは「station」とだけ{言|い}うこともよくあります。'})
fix('s.nätstation.1', explanation={'sv': 'En nätstation ser ut som ett litet grönt eller grått hus och står ofta mellan husen. Där sänks spänningen till 400 volt, som går ut i ledningarna till husen. Den är mycket mindre än en transformatorstation, som står utanför staden bakom stängsel.',
 'ja': '「nätstation」は{緑|みどり}や{灰色|はいいろ}の{小|ちい}さな{建物|たてもの}のような{見|み}た{目|め}で、よく{家|いえ}と{家|いえ}の{間|あいだ}に{立|た}っています。そこで{電圧|でんあつ}が400ボルトまで{下|さ}げられ、{家|いえ}への{電線|でんせん}に{送|おく}られます。{町|まち}の{外|そと}でフェンスに{囲|かこ}まれている「transformatorstation（{変電所|へんでんしょ}）」よりずっと{小|ちい}さいです。'})
reading = ('Ledningar i luften och i marken', [
 'Elnätet behövs för överföring av el från kraftverken till alla hus i landet. En stor del av ledningarna hänger i luften mellan stolpar. En sådan luftledning är billig att bygga och lätt att laga. På stolparna sitter isolatorer av glas eller plast, som håller fast ledningen utan att strömmen kommer ner i stolpen.',
 'Där en kraftledning går genom skogen finns en ledningsgata, en bred gata utan träd. Den måste röjas med jämna mellanrum. Om träden får växa där kan de nå ledningen och orsaka strömavbrott.',
 'Luftledningar har ändå ett stort problem: de tål dåligt hård vind och snö. I januari 2005 blåste det extremt hårt i södra Sverige. Miljontals träd föll, och flera hundra tusen kunder blev utan el, vissa i flera veckor. Efter det började nätägarna gräva ner ledningarna i lokalnäten. En jordkabel ligger i marken och klarar vind, snö och fallande träd mycket bättre. Den är däremot dyrare att lägga, och man måste gräva för att hitta ett fel.',
 'Arbetet görs av montörer. De klättrar i stolpar, byter trasiga isolatorer och lägger kablar. Efter en natt med hård vind kan montörerna arbeta i många timmar för att få tillbaka strömmen.',
 'På vägen till husen passerar elen flera stationer. I en transformatorstation, som ofta ligger utanför staden bakom ett högt stängsel, sänks spänningen från de stora ledningarna. Den sista stationen är en nätstation, ett litet hus eller skåp mellan husen, där spänningen sänks till 400 volt. Barn ska aldrig leka vid eller klättra på en nätstation.'],
 [ch('q1', 'detail', 'Vad gör isolatorerna på en stolpe?', ['De håller fast ledningen utan att strömmen kommer ner i stolpen', 'De sänker spänningen till 400 volt', 'De håller träden borta från ledningen', 'De skyddar ledningen mot snö'],
     'På stolparna sitter isolatorer av glas eller plast, som håller fast ledningen utan att strömmen kommer ner i stolpen.', '{電柱|でんちゅう}には、{電気|でんき}が{柱|はしら}に{流|なが}れないように{電線|でんせん}を{支|ささ}える{碍子|がいし}がついています。'),
  tf('q2', 'detail', 'En jordkabel är billigare att lägga än en luftledning.', False,
     'Den är däremot dyrare att lägga, och man måste gräva för att hitta ett fel.', '{地中|ちちゅう}ケーブルは{設置|せっち}にお{金|かね}がかかり、{故障|こしょう}を{探|さが}すのに{掘|ほ}らなければなりません。'),
  ch('q3', 'usage', 'Vad måste man göra med en ledningsgata med jämna mellanrum?', ['Röja den', 'Gräva ner den', 'Sätta upp stängsel runt den', 'Byta isolatorer i den'],
     'Den måste röjas med jämna mellanrum.', '{送電線|そうでんせん}の{下|した}の{伐採帯|ばっさいたい}は、{定期的|ていきてき}に{木|き}を{切|き}る{必要|ひつよう}があります。'),
  ch('q4', 'inference', 'Varför började nätägarna gräva ner ledningarna efter 2005?', ['För att luftledningarna hade gått sönder när träden föll', 'För att jordkabel är billigare', 'För att montörerna inte ville klättra i stolpar', 'För att stamnätet skulle byggas om'],
     'Miljontals träd föll, och flera hundra tusen kunder blev utan el, vissa i flera veckor.', '{何百万本|なんびゃくまんぼん}もの{木|き}が{倒|たお}れ、{何十万|なんじゅうまん}もの{利用者|りようしゃ}が{停電|ていでん}し、{何週間|なんしゅうかん}も{電気|でんき}が{来|こ}なかった{人|ひと}もいました。'),
  tf('q5', 'inference', 'Spänningen är lägre efter nätstationen än före transformatorstationen.', True,
     'Den sista stationen är en nätstation, ett litet hus eller skåp mellan husen, där spänningen sänks till 400 volt.', '{最後|さいご}の{配電用|はいでんよう}{変電設備|へんでんせつび}で、{電圧|でんあつ}は400ボルトまで{下|さ}げられます。')])
conv = ('Ni pratar om elledningar och strömavbrott.',
 ['Ser man många elstolpar där du bor? Hur ser de ut?', 'Tycker du att alla ledningar ska grävas ner? Vad kostar det?',
  'Vad gör du om strömmen går i flera dagar?', 'Skulle du vilja arbeta som montör? Varför eller varför inte?'])
fd(170, 'ledningar-i-luften-och-i-marken', 'Ledningar i luften och i marken', '{空中|くうちゅう}と{地中|ちちゅう}の{電線|でんせん}',
   'Lär dig beskriva hur elledningar byggs och lagas, jämföra luftledningar med jordkabel och förklara vilka stationer elen passerar på vägen till husen.',
   '{電線|でんせん}がどのように{作|つく}られ{修理|しゅうり}されるかを{説明|せつめい}し、{架空電線|かくうでんせん}と{地中|ちちゅう}ケーブルを{比|くら}べ、{電気|でんき}が{家|いえ}に{届|とど}くまでに{通|とお}る{施設|しせつ}を{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['energi'])
