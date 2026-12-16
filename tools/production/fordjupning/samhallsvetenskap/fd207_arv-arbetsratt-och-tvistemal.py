import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
fix('s.sakliga-skäl.1', explanation={
 'sv': 'En arbetsgivare måste ha sakliga skäl för att säga upp någon som har en fast anställning. Det finns två sorters skäl: arbetsbrist och personliga skäl, till exempel att man inte gör sitt arbete trots varningar. Före 2022 hette det saklig grund i lagen, och många säger fortfarande så.',
 'ja': '{雇用主|こようぬし}が{期間|きかん}の{定|さだ}めのない{雇用|こよう}の{人|ひと}を{解雇|かいこ}するには、{正当|せいとう}な{理由|りゆう}が{必要|ひつよう}です。{理由|りゆう}には{二|ふた}つの{種類|しゅるい}があります。{仕事|しごと}が{足|た}りないこと（arbetsbrist）と、{注意|ちゅうい}されても{仕事|しごと}をしないなどの{個人的|こじんてき}な{理由|りゆう}です。2022{年|ねん}より{前|まえ}は{法律|ほうりつ}で「saklig grund」と{呼|よ}ばれていて、{今|いま}もそう{言|い}う{人|ひと}が{多|おお}くいます。'})
fix('s.las.1', explanation={
 'sv': 'LAS är en förkortning av lagen om anställningsskydd. Den kom 1974 och ändrades mycket 2022. Lagen säger bland annat att fast anställning är huvudregeln, hur lång uppsägningstiden är och i vilken ordning personer ska sägas upp när det inte finns arbete för alla. Ett kollektivavtal kan ändra en del av reglerna.',
 'ja': '「LAS」は「lagen om anställningsskydd（{雇用保護法|こようほごほう}）」の{略|りゃく}です。1974{年|ねん}にでき、2022{年|ねん}に{大|おお}きく{改正|かいせい}されました。{期間|きかん}の{定|さだ}めのない{雇用|こよう}が{原則|げんそく}であること、{解雇|かいこ}{予告期間|よこくきかん}の{長|なが}さ、{全員|ぜんいん}の{仕事|しごと}がないときにどの{順番|じゅんばん}で{解雇|かいこ}するか、などを{定|さだ}めています。{労働協約|ろうどうきょうやく}によって{一部|いちぶ}の{決|き}まりを{変|か}えることができます。'})
reading = ('Juridik i livets stora händelser', [
 'Juridik handlar inte bara om brott. Många viktiga regler gäller vardagen: vad som händer när någon dör, eller när man förlorar sitt arbete. Den här texten tar upp två sådana områden.',
 'När någon dör måste de anhöriga först göra en bouppteckning. Det är en lista över allt som personen ägde och var skyldig. Den ska göras inom tre månader och sedan skickas till Skatteverket. Först efter det kan arvet delas. Den som vill bestämma själv vem som ska få vad kan skriva ett testamente. Det måste vara skriftligt och skrivas under med två vittnen som är där samtidigt. Men barn har alltid rätt till sin laglott, alltså hälften av det som de skulle ha fått utan testamente.',
 'Arbetsrätt handlar om förhållandet mellan arbetsgivare och de som arbetar för dem. Den viktigaste lagen är LAS, lagen om anställningsskydd. Enligt LAS måste en arbetsgivare ha sakliga skäl för att säga upp någon. Det kan vara arbetsbrist, alltså att det inte finns arbete för alla, eller att personen inte gör sitt arbete trots varningar.',
 'Ett avsked är mycket hårdare än en uppsägning. Då slutar anställningen samma dag, utan uppsägningstid. Det får bara ske om personen har gjort något mycket allvarligt, till exempel tagit pengar från kassan.',
 'Om arbetsgivaren och arbetstagaren inte är överens kan det bli ett tvistemål, alltså ett mål som inte handlar om brott, utan om att två parter är oense. Den som vänder sig till domstolen med ett krav kallas käranden. Tvister om till exempel avsked eller kollektivavtal kan prövas av Arbetsdomstolen i Stockholm. Ett beslut från Arbetsdomstolen går inte att överklaga.'],
 [ch('q1', 'detail', 'Inom hur lång tid ska en bouppteckning göras?', ['Inom tre månader', 'Inom en vecka', 'Inom ett år', 'Inom sex månader'],
     'Den ska göras inom tre månader och sedan skickas till Skatteverket.', '{遺産目録|いさんもくろく}は3か{月|げつ}{以内|いない}に{作成|さくせい}して、{税務署|ぜいむしょ}に{送|おく}らなければなりません。'),
  tf('q2', 'detail', 'Ett beslut från Arbetsdomstolen kan överklagas till hovrätten.', False,
     'Ett beslut från Arbetsdomstolen går inte att överklaga.', '{労働裁判所|ろうどうさいばんしょ}の{決定|けってい}には{不服|ふふく}を{申|もう}し{立|た}てられません。'),
  ch('q3', 'usage', 'En anställd tog pengar från kassan och fick sluta samma dag. Vad fick han?', ['Avsked', 'Laglott', 'Testamente', 'Bouppteckning'],
     'Det får bara ske om personen har gjort något mycket allvarligt, till exempel tagit pengar från kassan.', 'レジからお{金|かね}を{取|と}るような{重大|じゅうだい}なことをすると、その{日|ひ}のうちに{懲戒解雇|ちょうかいかいこ}（avsked）になることがあります。'),
  tf('q4', 'inference', 'En förälder kan inte genom ett testamente ta ifrån sitt barn hela arvet.', True,
     'Men barn har alltid rätt till sin laglott, alltså hälften av det som de skulle ha fått utan testamente.', '{子|こ}どもには、{遺言|ゆいごん}がなかった{場合|ばあい}にもらえた{分|ぶん}の{半分|はんぶん}を{受|う}け{取|と}る{権利|けんり}が、いつもあります。'),
  ch('q5', 'inference', 'En anställd stämmer sin arbetsgivare och kräver lön. Vad kallas den anställda i målet?', ['Käranden', 'Arvingen', 'Vittnet', 'Den tilltalade'],
     'Den som vänder sig till domstolen med ett krav kallas käranden.', '{要求|ようきゅう}をもって{裁判所|さいばんしょ}に{訴|うった}える{側|がわ}は「kärande（{原告|げんこく}）」と{呼|よ}ばれます。')])
conv = ('Ni pratar om arv och om regler i arbetslivet.',
 ['Tycker du att man ska kunna bestämma helt fritt i sitt testamente?', 'Vad är skillnaden mellan reglerna om arv i Sverige och i Japan?',
  'Är det rätt att det ska vara svårt att säga upp någon? Varför?', 'Vad skulle du göra om du blev uppsagd utan sakliga skäl?'])
fd(207, 'arv-arbetsratt-och-tvistemal', 'Arv, arbetsrätt och tvistemål', '{相続|そうぞく}、{労働法|ろうどうほう}、{民事訴訟|みんじそしょう}',
   'Lär dig förstå vad lagen säger om arv och om att förlora sitt arbete, och hur en tvist mellan två parter kan prövas i domstol.',
   '{相続|そうぞく}や{仕事|しごと}を{失|うしな}うことについて{法律|ほうりつ}が{何|なに}を{定|さだ}めているか、そして{二|ふた}つの{当事者|とうじしゃ}の{争|あらそ}いが{裁判所|さいばんしょ}でどう{扱|あつか}われるかを{理解|りかい}できるようになります。',
   'C1', reading, conv, tags=['samhälle', 'juridik'])
