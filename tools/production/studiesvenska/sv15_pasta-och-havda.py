import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from dsl import *
from addsense import add_sense, set_label, set_sense
TAGS[:]=['universitet','argumentation']

# betona.2 is first taught here: give it the B2 card (explanation, use, two examples).
set_sense('s.betona.2',
  examples=[{'sv':'Läkaren betonade att jag måste vila.','ja':'{医者|いしゃ}は{私|わたし}が{休|やす}まなければならないと{強調|きょうちょう}しました。'},
            {'sv':'I sin text betonar hon att alla barn har rätt att gå i skolan.','ja':'{彼女|かのじょ}は{文章|ぶんしょう}の{中|なか}で、すべての{子|こ}どもに{学校|がっこう}へ{行|い}く{権利|けんり}があると{強調|きょうちょう}しています。'}],
  explanation={'sv':'Den som betonar något säger det extra tydligt, så att alla märker det. Man betonar ofta ett krav eller en risk: Hon betonade att man inte får komma för sent. Ordet kommer från att säga ett ord starkare än de andra.',
               'ja':'「betona」する{人|ひと}は、みんなが{気|き}づくように、{特|とく}にはっきりと{言|い}います。よく{要求|ようきゅう}や{危険|きけん}について{使|つか}います：「Hon betonade att man inte får komma för sent（{彼女|かのじょ}は{遅|おく}れてはいけないと{強調|きょうちょう}した）」。もとは、ある{語|ご}をほかの{語|ご}より{強|つよ}く{言|い}うという{意味|いみ}から{来|き}ています。'},
  collocations=['betona att …','betona vikten av något','betona en risk'],
  usageNote={'sv':'Betona och framhålla betyder nästan samma sak. Betona hörs ofta om krav och risker, framhålla om fördelar och goda sidor.',
             'ja':'「betona」と「framhålla」はほとんど{同|おな}じ{意味|いみ}です。「betona」は{要求|ようきゅう}や{危険|きけん}について、「framhålla」は{利点|りてん}やよい{面|めん}についてよく{使|つか}われます。'})

# Strict vocabulary (first Studiesvenska module has no prerequisites): core words only in these senses.
set_sense('s.hävda.1',explanation={'sv':'Hävda liknar påstå, men den som hävdar något säger det ofta mer bestämt och står för det. Man hävdar sin uppfattning eller hävdar att något är sant. Påstå kan ibland låta som att man inte tror på personen: han påstår att han var hemma.',
  'ja':'「hävda」は「påstå」に{似|に}ていますが、「hävda」する{人|ひと}はたいていもっときっぱりと{言|い}い、その{発言|はつげん}に{責任|せきにん}を{持|も}ちます。{自分|じぶん}の{考|かんが}えを{主張|しゅちょう}したり、あることが{本当|ほんとう}だと{主張|しゅちょう}したりします。「påstå」は、「han påstår att han var hemma（{彼|かれ}は{家|いえ}にいたと{言|い}い{張|は}っている）」のように、{相手|あいて}を{信|しん}じていないように{聞|き}こえることがあります。'})
set_sense('s.hävda.2',defSv='Säga bestämt att man ska få något som man tycker att man har rätt till.')
set_sense('s.betona.1',examples=[{'sv':'I ordet tomat betonar man den andra delen.','ja':'「tomat」という{語|ご}では、{後|うし}ろの{部分|ぶぶん}を{強|つよ}く{発音|はつおん}します。'},
  {'sv':'Om du betonar fel ord kan meningen betyda något annat.','ja':'{違|ちが}う{語|ご}を{強|つよ}く{言|い}うと、{文|ぶん}の{意味|いみ}が{変|か}わることがあります。'}])
set_sense('s.argument.1',defSv='Ett skäl som man ger för att visa att det man påstår eller tycker är riktigt.',defJa='{自分|じぶん}が{主張|しゅちょう}していることや{考|かんが}えていることが{正|ただ}しいと{示|しめ}すために{挙|あ}げる{理由|りゆう}。')

E=[
v('konstatera','1 konstaterar konstaterade konstaterat konstatera','B2',
  s('（{事実|じじつ}として）{述|の}べる、{確認|かくにん}する','Säga eller skriva att något är så, ofta efter att man har sett eller kontrollerat det.','{見|み}たり{確|たし}かめたりしたあとで、あることがそうだと{言|い}ったり{書|か}いたりする。',
    'Hon tittade på klockan och konstaterade att bussen redan hade gått.','{彼女|かのじょ}は{時計|とけい}を{見|み}て、バスはもう{出|で}てしまったと{確認|かくにん}しました。',
    frame='Hon|',coll=['konstatera att …','kan konstatera','det konstateras att …'],
    ex2=('Läraren konstaterar att alla har gjort uppgiften.','{先生|せんせい}は、{全員|ぜんいん}が{課題|かだい}をやったことを{確認|かくにん}します。'),
    expl=('Den som konstaterar något säger lugnt att det är så, utan att diskutera det. Ofta har man först sett, läst eller räknat något. Konstatera låter säkert; påstå och hävda används när det inte är säkert att det stämmer.',
          '「konstatera」する{人|ひと}は、あることがそうだと、{議論|ぎろん}せずに{落|お}ち{着|つ}いて{述|の}べます。たいてい、その{前|まえ}に{何|なに}かを{見|み}たり{読|よ}んだり{数|かぞ}えたりしています。「konstatera」は{確|たし}かなことに{聞|き}こえます。それが{正|ただ}しいかどうか{確|たし}かでないときは「påstå」や「hävda」を{使|つか}います。')),
  inv='SO'),
v('framhålla','4 framhåller framhöll framhållit framhåll pp=framhållen','B2',
  s('（{大切|たいせつ}な{点|てん}として）{強調|きょうちょう}する、{取|と}り{上|あ}げる','Säga tydligt att något är viktigt eller bra, så att andra tänker på det.','ほかの{人|ひと}がそれについて{考|かんが}えるように、あることが{大切|たいせつ}だ、よいとはっきり{言|い}う。',
    'Rektorn framhöll att alla elever ska känna sig trygga.','{校長|こうちょう}は、すべての{生徒|せいと}が{安心|あんしん}できるようにすべきだと{強調|きょうちょう}しました。',
    frame='Hon|',coll=['framhålla att …','framhålla fördelarna','framhålla något som ett exempel'],
    ex2=('I texten framhåller hon hur bra det är att cykla.','{彼女|かのじょ}は{文章|ぶんしょう}の{中|なか}で、{自転車|じてんしゃ}に{乗|の}ることがどんなによいかを{強調|きょうちょう}しています。'),
    expl=('Den som framhåller något lyfter fram det, så att det syns mer än resten. Man framhåller ofta fördelar, goda sidor eller ett bra exempel: Hon framhöll hur mycket han hade hjälpt till. Ordet är vanligt i tal och i texter om vad någon har sagt.',
          '「framhålla」する{人|ひと}は、あることをほかのことより{目立|めだ}つように{取|と}り{上|あ}げます。{利点|りてん}やよい{面|めん}、よい{例|れい}についてよく{使|つか}います：「Hon framhöll hur mycket han hade hjälpt till（{彼女|かのじょ}は{彼|かれ}がどれほど{手伝|てつだ}ってくれたかを{強調|きょうちょう}した）」。スピーチや、だれかが{言|い}ったことを{伝|つた}える{文章|ぶんしょう}でよく{使|つか}われます。'),
    note=('Framhålla och betona betyder nästan samma sak. Framhålla används gärna om fördelar, betona om krav och risker. Fram står fast i ordet: man säger framhåller, inte håller fram.',
          '「framhålla」と「betona」はほとんど{同|おな}じ{意味|いみ}です。「framhålla」は{利点|りてん}に、「betona」は{要求|ようきゅう}や{危険|きけん}によく{使|つか}われます。「fram」は{動詞|どうし}にくっついたままで、「håller fram」とは{言|い}いません。')),
  inv='SO'),
x('enligt','preposition','A2',
  s('〜によれば、〜によると','Visar vem som säger eller tycker något, eller var en uppgift kommer från.','ある{内容|ないよう}を{言|い}っている{人|ひと}や、その{情報|じょうほう}がどこから{来|き}ているかを{示|しめ}す。',
    'Enligt Karin är texten för lång.','カリンによれば、その{文章|ぶんしょう}は{長|なが}すぎます。',
    ex2=('Enligt tidningen blir det regn i morgon.','{新聞|しんぶん}によると、{明日|あした}は{雨|あめ}になります。'),
    coll=['enligt någon','enligt tidningen','enligt forskarna'],
    expl=('Enligt säger att det är någon annan som säger eller tycker något. Enligt Ali är filmen bra betyder att Ali tycker så, inte att det säkert är sant. Därför är enligt viktigt i texter där man skriver om vad andra har sagt; det är vanligare och mer formellt än som Ali säger.',
          '「enligt」は、それを{言|い}ったり{考|かんが}えたりしているのはほかの{人|ひと}だということを{示|しめ}します。「Enligt Ali är filmen bra」は、アリがそう{思|おも}っているということで、{必|かなら}ずしも{正|ただ}しいという{意味|いみ}ではありません。そのため、ほかの{人|ひと}が{言|い}ったことについて{書|か}く{文章|ぶんしょう}では「enligt」が{大切|たいせつ}です。「som Ali säger（アリが{言|い}うように）」よりよく{使|つか}われ、かたい{言|い}い{方|かた}です。'),
    order=1),
  s('〜に{従|したが}って、〜のとおりに','Så som en regel, en plan eller en lag säger.','{規則|きそく}や{計画|けいかく}、{法律|ほうりつ}に{書|か}かれているとおりに。',
    'Vi gör allt enligt planen.','{私|わたし}たちはすべて{計画|けいかく}どおりにやります。',lab='så som en regel säger',order=2),
  inv=('SO',1)),
]
order=['s.påstå.1','s.hävda.1','konstatera','framhålla','s.påpeka.1','s.betona.2','s.argument.1','s.argumentera.1','s.faktum.1','enligt']
passive=set()
words=[(k if k.startswith('s.') else 's.'+k.replace(' ','-')+'.1')+('*' if k in passive else '') for k in order]
reading=('Vem säger vad?',[
 'Kenji läser svenska i Uppsala. Inför en lektion läser han en artikel i tidningen. Där argumenterar forskaren Lars Berg för att unga ska använda mobilen mindre på kvällen. Han påstår att nästan alla tonåringar sover för lite. Kenji blir förvånad. Kan det verkligen stämma?',
 'På lektionen tar läraren Karin upp artikeln. – Enligt Berg sover unga en timme mindre än för tio år sedan, säger hon. Men bara för att en forskare säger något är det inte ett faktum. Det blir ett faktum först när någon kan visa att det stämmer.',
 'Sara hävdar bestämt att Berg har rätt. – Jag ser det hos alla mina vänner, säger hon. Ali påpekar att Berg inte skriver var siffrorna kommer från. – Det är ett bra argument, säger Karin. Man måste kunna se var en uppgift kommer från.',
 'Sedan läser de resten av artikeln. Berg konstaterar att många skolor redan har regler för mobilen. Han framhåller att unga lär sig bättre när de sover bra, och han betonar att föräldrarna också har en viktig roll.',
 'Till nästa vecka ska Kenji skriva en kort text om artikeln. Han ska visa tydligt vad Berg säger och vad han själv tycker. – Skriv inte bara att Berg har fel, säger Karin. Ge skäl!'],
 [ch('q1','detail','Vad påstår Lars Berg i artikeln?',['Att nästan alla tonåringar sover för lite','Att unga ska ha mobilen i skolan','Att föräldrarna inte kan göra något','Att unga sover mer än förr'],'Han påstår att nästan alla tonåringar sover för lite.','{彼|かれ}は、ほとんどすべての{十代|じゅうだい}の{若者|わかもの}が{睡眠|すいみん}{不足|ぶそく}だと{主張|しゅちょう}しています。'),
  ch('q2','usage','Varför säger Karin att det Berg säger inte är ett faktum?',['Ingen har visat att det stämmer','Berg är inte forskare','Artikeln är för kort','Alla vet redan att det är fel'],'Det blir ett faktum först när någon kan visa att det stämmer.','{本当|ほんとう}だと{示|しめ}されて{初|はじ}めて{事実|じじつ}になるからです。'),
  ch('q3','detail','Vad påpekar Ali?',['Att Berg inte skriver var siffrorna kommer från','Att Sara har rätt','Att skolor ska ha regler för mobilen','Att han själv sover för lite'],'Ali påpekar att Berg inte skriver var siffrorna kommer från.','アリは、バーリが{数字|すうじ}の{出所|でどころ}を{書|か}いていないと{指摘|してき}しています。'),
  tf('q4','detail','Berg betonar att bara skolorna har en viktig roll.',False,'… och han betonar att föräldrarna också har en viktig roll.','バーリは、{親|おや}にも{大切|たいせつ}な{役割|やくわり}があると{強調|きょうちょう}しています。'),
  tf('q5','inference','Karin vill att Kenji ska ge skäl för det han tycker.',True,'– Skriv inte bara att Berg har fel, säger Karin. Ge skäl!','カリンは、ただ「{間違|まちが}っている」と{書|か}くのではなく、{理由|りゆう}を{挙|あ}げるように{言|い}っています。')])
conv=('Ni pratar om hur man vet om det någon säger är sant.',
 ['Vad är skillnaden mellan att påstå något och att konstatera något?','Vilket argument tycker du är bäst i en diskussion om mobilen?','Hur kan man visa att något är ett faktum?','Enligt vem eller vad får du dina nyheter?'])
module('pasta-och-havda','SWC-KUL-07-03-01','{主張|しゅちょう}する・{述|の}べる',
 'Hur man skriver och talar om vad andra säger: skillnaden mellan att säga något säkert och att bara säga att det är sant, hur man lyfter fram det viktiga och hur man skiljer en åsikt från ett faktum.',
 '{他|ほか}の{人|ひと}の{発言|はつげん}について{話|はな}したり{書|か}いたりする{方法|ほうほう}を{学|まな}びます。{確|たし}かなことを{述|の}べるのと、{本当|ほんとう}だと{言|い}い{張|は}るだけのことの{違|ちが}い、{大切|たいせつ}な{点|てん}の{取|と}り{上|あ}げ{方|かた}、そして{意見|いけん}と{事実|じじつ}の{見分|みわ}け{方|かた}がわかります。',
 'B1',[prev('m.individ-och-samhalle')],words,reading,conv,E,4867+15)
