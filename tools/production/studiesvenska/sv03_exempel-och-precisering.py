import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from dsl import *
from addsense import add_sense, set_label, set_sense
TAGS[:]=['studier','språk']
set_sense('s.nämligen.1',explanation={'sv':'Med nämligen ger man orsaken till det man just har sagt: Jag kan inte komma. Jag är nämligen sjuk. Ordet visar att det som kommer är en förklaring.','ja':'「nämligen」を{使|つか}うと、{今|いま}{言|い}ったことの{理由|りゆう}を{述|の}べられます。「{行|い}けません。というのは、{病気|びょうき}なんです」のように。そのあとに{来|く}るのが{説明|せつめい}だということを{示|しめ}します。'})
set_sense('s.konkret.1',defSv='Som är tydligt och visar verkliga saker och exempel.',explanation={'sv':'En konkret beskrivning av ett fel säger exakt vad som är fel, till exempel ”tre siffror i tabellen stämmer inte” i stället för ”det är dåligt”. Den är lättare att förstå och att göra något åt.','ja':'{間違|まちが}いの{具体的|ぐたいてき}な{説明|せつめい}は、「よくない」ではなく、「{表|ひょう}の{数字|すうじ}が3つ{合|あ}っていない」のように、{何|なに}が{間違|まちが}っているかを{正確|せいかく}に{言|い}います。わかりやすく、{直|なお}しやすいです。'})
E=[
x('exempelvis','adverb','B1',
 s('たとえば','Till exempel.','たとえば。','Du kan exempelvis cykla till jobbet.','たとえば、{自転車|じてんしゃ}で{仕事|しごと}に{行|い}くことができます。',
   expl=('Exempelvis betyder samma sak som till exempel, men är lite mer formellt och vanligt i texter. Det står före det exempel man ger: Ge exempelvis siffror. Till skillnad från det vill säga visar ordet bara ett av flera möjliga exempel.','「exempelvis」は「till exempel（たとえば）」と{同|おな}じ{意味|いみ}ですが、{少|すこ}しかたく、{文章|ぶんしょう}でよく{使|つか}います。{挙|あ}げる{例|れい}の{前|まえ}に{置|お}きます：「Ge exempelvis siffror（たとえば{数字|すうじ}を{示|しめ}しなさい）」。「det vill säga（つまり）」と{違|ちが}って、いくつもある{例|れい}のうちの{一|ひと}つを{示|しめ}すだけです。'),
   ex2=('Många frukter, exempelvis äpplen, växer bra i Sverige.','たとえばりんごのように、スウェーデンでよく{育|そだ}つ{果物|くだもの}はたくさんあります。')),
 inv='SO'),
x('bland annat','phrase','B1',
 s('とりわけ、〜など','Som en del av flera saker; det finns fler än de man nämner.','いくつかあるもののうちの{一部|いちぶ}として。{挙|あ}げたもの{以外|いがい}にもある。','Vi talade bland annat om mat och hälsa.','{私|わたし}たちは、{食事|しょくじ}や{健康|けんこう}などについて{話|はな}しました。',
   expl=('Bland annat visar att man bara nämner några av flera saker. Det står ofta före en lista: Hon läser bland annat svenska och historia.','「bland annat」は、いくつかあるもののうち{一部|いちぶ}だけを{挙|あ}げていることを{示|しめ}します。よく{並|なら}べたものの{前|まえ}に{置|お}きます：「Hon läser bland annat svenska och historia（{彼女|かのじょ}はスウェーデン{語|ご}や{歴史|れきし}などを{勉強|べんきょう}している）」。'),
   ex2=('Staden är bland annat känd för sina gamla hus.','その{町|まち}は、とりわけ{古|ふる}い{家|いえ}で{知|し}られています。')),
 inv='SO'),
x('främst','adverb','B1',
 s('{主|おも}に、{何|なに}よりも','Mer än något annat; i första hand.','ほかの{何|なに}よりも。まず{第一|だいいち}に。','Kursen är främst för nya studenter.','このコースは{主|おも}に{新入生|しんにゅうせい}のためのものです。',lab='i första hand',order=1,
   expl=('Främst säger vad som är viktigast eller störst av flera saker: Han läser främst på kvällen. Ordet står ofta före det som det gäller. Framför allt betyder nästan samma sak, men främst är lite mer formellt.','「främst」は、いくつかのうちで{何|なに}がいちばん{大切|たいせつ}か、いちばん{多|おお}いかを{表|あらわ}します：「Han läser främst på kvällen（{彼|かれ}は{主|おも}に{夜|よる}に{勉強|べんきょう}する）」。たいてい{関係|かんけい}する{語|ご}の{前|まえ}に{置|お}きます。「framför allt」もほとんど{同|おな}じ{意味|いみ}ですが、「främst」のほうが{少|すこ}しかたい{言葉|ことば}です。'),
   ex2=('Det är främst unga som cyklar i staden.','{町|まち}で{自転車|じてんしゃ}に{乗|の}るのは{主|おも}に{若|わか}い{人|ひと}です。')),
 s('いちばん{前|まえ}に','Längst fram, före alla andra.','ほかの{誰|だれ}よりも{前|まえ}に。','Läraren gick främst i gruppen.','{先生|せんせい}がグループのいちばん{前|まえ}を{歩|ある}きました。',lab='längst fram',order=2),
 inv=('SO',1)),
x('framför allt','phrase','B1',
 s('とりわけ、{特|とく}に','Mer än något annat; det viktigaste är.','ほかの{何|なに}よりも。いちばん{大切|たいせつ}なのは。','Hon vill framför allt lära sig tala svenska.','{彼女|かのじょ}は{何|なに}よりもスウェーデン{語|ご}を{話|はな}せるようになりたいと{思|おも}っています。',
   expl=('Framför allt lyfter fram den viktigaste saken i en lista eller en tanke: Många kommer hit, framför allt på sommaren. Det liknar främst, men framför allt är vanligare i tal. Skillnaden mot bland annat är att framför allt säger vad som är viktigast, inte bara vad som finns med.','「framför allt」は、{並|なら}べたものや{考|かんが}えの{中|なか}でいちばん{大切|たいせつ}なものを{取|と}り{上|あ}げます：「Många kommer hit, framför allt på sommaren（{多|おお}くの{人|ひと}が、{特|とく}に{夏|なつ}にここに{来|く}る）」。「främst」に{似|に}ていますが、「framför allt」のほうが{話|はな}し{言葉|ことば}でよく{使|つか}われます。「bland annat（〜など）」との{違|ちが}いは、ただ{含|ふく}まれているものではなく、いちばん{大切|たいせつ}なものを{示|しめ}すことです。'),
   ex2=('Det som är viktigast är framför allt att du sover bra.','いちばん{大切|たいせつ}なのは、{何|なに}よりもよく{眠|ねむ}ることです。')),
 inv='SO'),
x('såsom','conjunction','B2',
 s('〜のような、たとえば〜','Som till exempel; används före ett eller flera exempel.','たとえば〜のような。{一|ひと}つまたはいくつかの{例|れい}の{前|まえ}に{使|つか}う。','Vi läste några svenska böcker, såsom Pippi Långstrump.','「{長|なが}くつ{下|した}のピッピ」のような、スウェーデンの{本|ほん}を{何冊|なんさつ}か{読|よ}みました。',
   reg='formal',
   expl=('Såsom står före exempel på det man just har nämnt: Länder såsom Sverige och Japan. Ordet är formellt och skrivs mest i texter; i tal säger man som eller till exempel. Till skillnad från exempelvis står såsom direkt före de exempel man ger, ofta efter ett substantiv i plural.','「såsom」は、{直前|ちょくぜん}に{言|い}ったものの{例|れい}の{前|まえ}に{置|お}きます：「Länder såsom Sverige och Japan（スウェーデンや{日本|にほん}のような{国|くに}）」。かたい{言葉|ことば}で、おもに{文章|ぶんしょう}で{使|つか}います。{話|はな}すときは「som」や「till exempel」と{言|い}います。「exempelvis」と{違|ちが}って、「såsom」はたいてい{複数形|ふくすうけい}の{名詞|めいし}のすぐ{後|あと}、{例|れい}の{直前|ちょくぜん}に{来|き}ます。'),
   ex2=('Ämnen såsom matematik och biologi är svåra för honom.','{数学|すうがく}や{生物学|せいぶつがく}のような{科目|かもく}は、{彼|かれ}には{難|むずか}しいです。')),
 inv='SO'),
a('allmän','allmänt allmänna allmänna allmännare allmännast','B1',
 s('{一般的|いっぱんてき}な、{全般的|ぜんぱんてき}な','Som gäller alla eller de flesta; som inte tar upp små saker.','すべての、またはほとんどの{人|ひと}やものに{当|あ}てはまる。{細|こま}かいことに{触|ふ}れない。','Hon gav en allmän bild av problemet.','{彼女|かのじょ}はその{問題|もんだい}の{全体的|ぜんたいてき}な{様子|ようす}を{説明|せつめい}しました。',lab='som gäller de flesta',order=1,
   expl=('Något allmänt gäller många eller tar upp det stora, inte det lilla. En allmän fråga är bred, och en allmän bild visar det viktigaste. Man säger också att något är allmänt känt, alltså att nästan alla vet det.','「allmän」は、{多|おお}くのものに{当|あ}てはまること、{細|こま}かいことではなく{大|おお}きなことを{扱|あつか}うことを{表|あらわ}します。「en allmän fråga」は{幅広|はばひろ}い{質問|しつもん}で、「en allmän bild」は{大|おお}まかな{様子|ようす}です。「allmänt känt（{広|ひろ}く{知|し}られている）」とも{言|い}います。'),
   ex2=('Det är allmänt känt att sport är bra för hälsan.','{運動|うんどう}が{健康|けんこう}によいことは{広|ひろ}く{知|し}られています。')),
 s('{公共|こうきょう}の','Som hör till samhället och är öppen för alla.','{社会|しゃかい}のもので、{誰|だれ}でも{使|つか}える。','Man får inte röka på allmän plats.','{公共|こうきょう}の{場所|ばしょ}でたばこを{吸|す}うことは{禁止|きんし}されています。',lab='för alla i samhället',order=2,lv='B2',coll=['allmän plats','allmänna kommunikationer']),
 inv='SO'),
a('generell','generellt generella generella','B2',
 s('{一般的|いっぱんてき}な、{全体|ぜんたい}に{当|あ}てはまる','Som gäller i de flesta fall, inte bara i ett enda.','ある{一|ひと}つの{場合|ばあい}だけでなく、ほとんどの{場合|ばあい}に{当|あ}てはまる。','Det är en generell regel för alla kurser.','それはすべてのコースに{当|あ}てはまる{一般的|いっぱんてき}な{規則|きそく}です。',
   coll=['en generell regel','generellt sett','i generella drag'],
   expl=('En generell regel gäller nästan alltid, inte bara i ett enda fall. Man säger ofta generellt sett när man talar om det vanliga: Generellt sett sover unga för lite. Generell liknar allmän, men generell används mer om regler och om det man kommer fram till, och motsatsen är specifik.','「generell」は、ある{一|ひと}つの{場合|ばあい}だけでなく、ほとんどいつも{当|あ}てはまる{規則|きそく}や{結論|けつろん}について{使|つか}います。ふつうのことを{言|い}うとき「generellt sett（{一般的|いっぱんてき}に{言|い}って）」とよく{言|い}います：「Generellt sett sover unga för lite（{一般的|いっぱんてき}に{若者|わかもの}は{睡眠|すいみん}が{足|た}りない）」。「allmän」に{似|に}ていますが、「generell」は{規則|きそく}や{結論|けつろん}についてよく{使|つか}われ、{反対|はんたい}の{言葉|ことば}は「specifik」です。'),
   ex2=('Generellt sett äter svenskar lunch tidigt.','{一般的|いっぱんてき}に{言|い}って、スウェーデン{人|じん}は{昼食|ちゅうしょく}を{早|はや}い{時間|じかん}に{食|た}べます。')),
 inv='SO'),
a('specifik','specifikt specifika specifika','B2',
 s('{特定|とくてい}の、{具体的|ぐたいてき}な','Som gäller en bestämd sak och inte något annat.','ある{決|き}まったものだけに{関係|かんけい}する。','Har du en specifik fråga om texten?','その{文章|ぶんしょう}について{具体的|ぐたいてき}な{質問|しつもん}がありますか。',
   coll=['en specifik fråga','specifikt för','i det här specifika fallet'],
   expl=('Specifik betyder att det gäller en enda, bestämd sak och inte allt möjligt. En specifik fråga är smal och exakt, inte bred. Konkret och specifik liknar varandra, men konkret betyder att man ger tydliga exempel och specifik att man pekar ut just en sak.','「specifik」は、いろいろなものではなく、ある{一|ひと}つの{決|き}まったものに{関|かん}することを{表|あらわ}します。「en specifik fråga」は{範囲|はんい}が{狭|せま}く{正確|せいかく}な{質問|しつもん}で、{幅広|はばひろ}い{質問|しつもん}ではありません。「konkret」と「specifik」は{似|に}ていますが、「konkret」ははっきりした{例|れい}のこと、「specifik」はある{一|ひと}つのものを{特定|とくてい}することです。'),
   ex2=('Problemet är specifikt för små städer.','その{問題|もんだい}は{小|ちい}さな{町|まち}に{特有|とくゆう}のものです。')),
 inv='SO'),
]
order=['exempelvis','bland annat','främst','framför allt','s.nämligen.1','s.konkret.1','allmän','specifik','generell','såsom']
passive=set()
def sid(k):
    k,_,n=k.partition('@'); return k if k.startswith('s.') else 's.'+k.replace(' ','-')+'.'+(n or '1')
words=[sid(k)+('*' if k in passive else '') for k in order]
reading=('Ett mejl från Karin',[
 'Kenji har skrivit en kort text om varför så många studenter i Uppsala cyklar. Nu får han ett mejl från Karin. Hon tycker att texten är bra, men lite för allmän.',
 '”Du skriver att cykeln är bra för miljön. Det stämmer generellt, men du måste också vara konkret. Ge exempelvis siffror: hur många studenter cyklar till universitetet?”',
 '”Studenter cyklar av flera orsaker, bland annat för att det är billigt och snabbt. Men vilken orsak är viktigast? Skriv framför allt om den.”',
 'Kenji bestämmer sig för att skriva främst om pengar. Han frågar Sara, Ali och tjugo andra studenter. De flesta svarar samma sak: de cyklar nämligen för att bussen kostar för mycket. Några cyklar också för att det är bra för hälsan.',
 'Kenji lägger till specifika siffror och några korta svar, såsom ”jag sparar 500 kronor i månaden”. Nu börjar texten med en allmän bild och går sedan vidare till konkreta exempel. – Nu förstår man vad du menar, skriver Karin.'],
 [ch('q1','detail','Vad tycker Karin om Kenjis text?',['Den är bra, men lite för allmän','Den är för lång','Den har för många siffror','Den har för få ord'],'Hon tycker att texten är bra, men lite för allmän.','{内容|ないよう}が{少|すこ}し{一般的|いっぱんてき}すぎると{思|おも}っています。'),
  ch('q2','usage','Vilket exempel på något konkret ger Karin?',['Hur många studenter cyklar till universitetet','Att cykeln är bra för miljön','Att det finns flera orsaker','Att Kenji ska skriva kort'],'Ge exempelvis siffror: hur många studenter cyklar till universitetet?','{大学|だいがく}に{自転車|じてんしゃ}で{通|かよ}う{学生|がくせい}の{数|かず}です。'),
  ch('q3','cause','Varför cyklar de flesta studenter som Kenji frågar?',['Bussen kostar för mycket','Det är bra för miljön','De tycker om sport','De bor nära universitetet'],'De cyklar nämligen för att bussen kostar för mycket.','バスが{高|たか}すぎるからです。'),
  tf('q4','detail','Kenji frågar bara Sara och Ali.',False,'Han frågar Sara, Ali och tjugo andra studenter.','ほかの{学生|がくせい}20{人|にん}にも{聞|き}きます。'),
  tf('q5','inference','Den nya texten går från det stora till det lilla.',True,'Nu börjar texten med en allmän bild och går sedan vidare till konkreta exempel.','{全体的|ぜんたいてき}な{様子|ようす}から{具体的|ぐたいてき}な{例|れい}へと{進|すす}みます。')])
conv=('Ni hjälper varandra att göra en text mer konkret.',
 ['Varför väljer studenter att bo där de bor? Ge bland annat två orsaker.','Vad vill du framför allt lära dig på universitetet?','Ge ett konkret exempel på något som är billigt i din stad.','Är det lättare att skriva allmänt eller specifikt? Varför?'])
module('exempel-och-precisering','SWC-KUL-07-01-03','{例|れい}と{具体化|ぐたいか}',
 'Hur man ger exempel och gör en text mer exakt: man går från det allmänna till det konkreta, lyfter fram det viktigaste och visar att listan har fler delar.',
 '{例|れい}を{挙|あ}げて{文章|ぶんしょう}をより{正確|せいかく}にする{方法|ほうほう}を{学|まな}びます：{一般的|いっぱんてき}なことから{具体的|ぐたいてき}なことへ{進|すす}み、いちばん{大切|たいせつ}なことを{強調|きょうちょう}し、ほかにもあることを{示|しめ}します。',
 'B1',[prev('m.delar-och-helhet')],words,reading,conv,E,4870)
