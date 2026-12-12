import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from dsl import *
from addsense import add_sense, set_label, set_sense
TAGS[:]=['studier','språk']
set_sense('s.grad.1',defSv='Det man mäter värme i. Vatten fryser vid noll grader.')
set_sense('s.begränsad.1',defSv='Som inte kan bli större eller gå längre än en viss nivå.',
 examples=[{'sv':'Platsen i bilen är begränsad.','ja':'{車|くるま}の{中|なか}の{場所|ばしょ}は{限|かぎ}られています。'},{'sv':'Vi har begränsad tid, så vi måste börja nu.','ja':'{時間|じかん}が{限|かぎ}られているので、{今|いま}{始|はじ}めなければなりません。'}],
 explanation={'sv':'Begränsad betyder att något inte kan bli större eller gå längre än en viss nivå. Man säger till exempel att tiden eller platsen är begränsad.','ja':'「begränsad」は、ある{限度|げんど}より{大|おお}きくなったり{先|さき}に{進|すす}んだりできないという{意味|いみ}です。たとえば{時間|じかん}や{場所|ばしょ}が{限|かぎ}られていると{言|い}います。'})
set_sense('s.grad.4',examples=[{'sv':'Resultatet beror i hög grad på vädret.','ja':'{結果|けっか}は{天気|てんき}に{大|おお}きく{左右|さゆう}されます。'},{'sv':'Priset påverkar i viss grad vad studenter köper.','ja':'{値段|ねだん}は、{学生|がくせい}が{何|なに}を{買|か}うかにある{程度|ていど}{影響|えいきょう}します。'}],
 explanation={'sv':'Grad säger här hur mycket något gäller eller händer. Man säger i hög grad när det är mycket, i viss grad när det är lite och i lägre grad när det är mindre.','ja':'ここでの「grad」は、{何|なに}かがどのくらい{当|あ}てはまるか、{起|お}こるかを{表|あらわ}します。{大|おお}いにの{場合|ばあい}は「i hög grad」、{少|すこ}しの{場合|ばあい}は「i viss grad」、より{少|すく}ない{場合|ばあい}は「i lägre grad」と{言|い}います。'})
E=[
a('ökad','ökat ökade ökade','B1',
 s('{増|ふ}えた、{高|たか}まった','Som har blivit större eller fler än förut.','{以前|いぜん}より{大|おお}きく、または{多|おお}くなった。','Det finns en ökad risk för sjukdom när man sover för lite.','{睡眠|すいみん}が{足|た}りないと、{病気|びょうき}になる{危険|きけん}が{高|たか}まります。',
   expl=('Ökad visar att något har blivit större: en ökad risk, ett ökat intresse, ökade priser. Ordet kommer från verbet öka och står före ett substantiv.','「ökad」は、{何|なに}かが{大|おお}きくなったことを{示|しめ}します：「en ökad risk（{高|たか}まった{危険|きけん}）」「ett ökat intresse（{高|たか}まった{関心|かんしん}）」「ökade priser（{上|あ}がった{値段|ねだん}）」。{動詞|どうし}「öka（{増|ふ}える）」から{来|き}た{言葉|ことば}で、{名詞|めいし}の{前|まえ}に{置|お}きます。'),
   ex2=('Skolan har fått ett ökat antal elever.','その{学校|がっこう}では{生徒|せいと}の{数|かず}が{増|ふ}えました。')),
 inv='SO'),
a('omfattande','indecl','B2',
 s('{大規模|だいきぼ}な、{広範囲|こうはんい}にわたる','Som är stor och tar upp mycket.','{大|おお}きく、{多|おお}くのことを{扱|あつか}っている。','Boken är omfattande: den har 900 sidor.','その{本|ほん}は900ページもある{大|おお}きなものです。',
   coll=['en omfattande studie','omfattande skador','omfattande förändringar'],
   expl=('Omfattande används om något som är stort och tar upp många delar: en omfattande bok, omfattande skador. Ordet kommer från verbet omfatta och har samma form före alla substantiv. Stor säger bara hur stort något är, men omfattande säger att det tar upp eller gäller mycket.','「omfattande」は、{大|おお}きく、{多|おお}くの{部分|ぶぶん}にわたるものについて{使|つか}います：「en omfattande bok（{大部|たいぶ}の{本|ほん}）」「omfattande skador（{広範囲|こうはんい}にわたる{被害|ひがい}）」。{動詞|どうし}「omfatta」から{来|き}た{言葉|ことば}で、どの{名詞|めいし}の{前|まえ}でも{形|かたち}は{変|か}わりません。「stor」は{大|おお}きさだけを{言|い}いますが、「omfattande」は{多|おお}くのことを{含|ふく}む、{多|おお}くのことに{関|かか}わるという{意味|いみ}です。'),
   ex2=('Stormen orsakade omfattande skador på husen.','{嵐|あらし}で{家々|いえいえ}に{大|おお}きな{被害|ひがい}が{出|で}ました。')),
 inv='SO'),
n('utsträckning','en utsträckningen utsträckningar utsträckningarna','B2',
 s('{程度|ていど}、{範囲|はんい}','Hur mycket något gäller eller händer.','{何|なに}かがどのくらい{当|あ}てはまるか、{起|お}こるか。','Studenterna använder i stor utsträckning datorer.','{学生|がくせい}たちはコンピューターを{大|おお}いに{使|つか}っています。',lab='hur mycket',order=1,
   coll=['i stor utsträckning','i viss utsträckning','i vilken utsträckning'],
   expl=('Utsträckning används nästan bara i fasta uttryck: i stor utsträckning betyder mycket, i viss utsträckning betyder lite eller delvis, och i vilken utsträckning frågar hur mycket. Uttrycken är formella och vanliga i texter. Grad betyder nästan samma sak: i hög grad och i stor utsträckning används på samma sätt.','「utsträckning」は、ほとんど{決|き}まった{表現|ひょうげん}の{中|なか}だけで{使|つか}います：「i stor utsträckning」は「{大|おお}いに」、「i viss utsträckning」は「ある{程度|ていど}」、「i vilken utsträckning」は「どの{程度|ていど}」という{意味|いみ}です。かたい{表現|ひょうげん}で、{文章|ぶんしょう}によく{出|で}てきます。「grad」もほとんど{同|おな}じ{意味|いみ}で、「i hög grad」と「i stor utsträckning」は{同|おな}じように{使|つか}います。'),
   ex2=('I vilken utsträckning påverkar vädret oss?','{天気|てんき}は、どの{程度|ていど}{私|わたし}たちに{影響|えいきょう}するのでしょうか。'),
   syn=[('s.grad.4','near')]),
 s('{広|ひろ}がり、{長|なが}さ','Hur långt något går från en ände till en annan.','{何|なに}かが{一方|いっぽう}の{端|はし}から{反対|はんたい}の{端|はし}までどのくらい{広|ひろ}がっているか。','Skogens utsträckning är stor.','その{森|もり}は{広|ひろ}く{広|ひろ}がっています。',lab='hur långt',order=2),
 inv='SO'),
a('ytterligare','indecl','B1',
 s('さらに、もっと','En eller flera till, mer än dem som redan finns.','すでにあるものに{加|くわ}えて、さらに{一|ひと}つ、またはいくつか。','Vi behöver ytterligare två veckor.','{私|わたし}たちには、さらに2{週間|しゅうかん}{必要|ひつよう}です。',
   expl=('Ytterligare betyder fler eller mer än det som redan finns: ytterligare två veckor, ytterligare en fråga. Ordet är lite formellt; i tal säger man ofta två veckor till.','「ytterligare」は、すでにあるものに{加|くわ}えて「さらに」という{意味|いみ}です：「ytterligare två veckor（さらに2{週間|しゅうかん}）」「ytterligare en fråga（もう{一|ひと}つの{質問|しつもん}）」。{少|すこ}しかたい{言葉|ことば}で、{話|はな}すときは「två veckor till」とよく{言|い}います。'),
   note=('Ytterligare kan också stå före ett adjektiv och betyda ännu mer: Problemet blev ytterligare större.','「ytterligare」は{形容詞|けいようし}の{前|まえ}に{置|お}いて「さらに」という{意味|いみ}にもなります：「Problemet blev ytterligare större（{問題|もんだい}はさらに{大|おお}きくなった）」。'),
   ex2=('Hon fick ytterligare en fråga från läraren.','{彼女|かのじょ}は{先生|せんせい}からもう{一|ひと}つ{質問|しつもん}を{受|う}けました。')),
 inv='SO'),
x('relativt','adverb','B1',
 s('{比較的|ひかくてき}、わりと','Ganska, när man jämför med något annat.','ほかのものと{比|くら}べて、かなり。','Lägenheten är relativt billig.','そのアパートは{比較的|ひかくてき}{安|やす}いです。',
   expl=('Relativt står före ett adjektiv eller före ord som ofta och snabbt och betyder ganska, om man jämför med det vanliga: relativt billig, relativt ofta. Ordet är vanligt i texter. Till skillnad från mycket säger relativt att något bara är det när man jämför med annat.','「relativt」は{形容詞|けいようし}や、ofta・snabbtのような{語|ご}の{前|まえ}に{置|お}き、ふつうと{比|くら}べて「かなり」という{意味|いみ}です：「relativt billig（{比較的|ひかくてき}{安|やす}い）」「relativt ofta（{比較的|ひかくてき}よく）」。{文章|ぶんしょう}でよく{使|つか}われます。「mycket（とても）」と{違|ちが}って、ほかと{比|くら}べたうえでそうだ、という{意味|いみ}です。'),
   ex2=('Det var relativt få som kom till mötet.','{会議|かいぎ}に{来|き}た{人|ひと}は{比較的|ひかくてき}{少|すく}なかったです。')),
 inv='SO'),
x('endast','adverb','B1',
 s('ただ〜だけ','Bara; inte mer än.','ただそれだけ。それ{以上|いじょう}ではない。','Kursen har endast tio platser.','そのコースの{定員|ていいん}はわずか10{人|にん}です。',
   expl=('Endast betyder bara, men ordet är mer formellt och vanligt i texter, regler och på skyltar: Endast för personal. Det står före det som det gäller. I tal säger man nästan alltid bara.','「endast」は「bara（〜だけ）」と{同|おな}じ{意味|いみ}ですが、よりかたい{言葉|ことば}で、{文章|ぶんしょう}や{規則|きそく}、{看板|かんばん}によく{使|つか}われます：「Endast för personal（{関係者|かんけいしゃ}{以外|いがい}{立入禁止|たちいりきんし}）」。{関係|かんけい}する{語|ご}の{前|まえ}に{置|お}きます。{話|はな}すときは、ほとんどいつも「bara」を{使|つか}います。'),
   ex2=('Endast hälften av studenterna klarade provet.','{試験|しけん}に{合格|ごうかく}したのは、{学生|がくせい}の{半分|はんぶん}だけでした。')),
 inv=('SO',1)),
x('enbart','adverb','B2',
 s('もっぱら、〜だけ','Bara, och inget annat.','ほかのものはなく、それだけ。','Han läser enbart på kvällen.','{彼|かれ}はもっぱら{夜|よる}に{勉強|べんきょう}します。',
   reg='formal',
   expl=('Enbart betyder bara och säger extra tydligt att inget annat finns med: Han äter enbart grönsaker. Ordet är formellt. Endast och enbart betyder nästan samma sak, men enbart används gärna när man vill säga helt och hållet bara det, och endast när man säger inte mer än ett antal.','「enbart」は「bara（〜だけ）」という{意味|いみ}で、ほかには{何|なに}もないことをはっきり{示|しめ}します：「Han äter enbart grönsaker（{彼|かれ}は{野菜|やさい}だけを{食|た}べる）」。かたい{言葉|ことば}です。「endast」と「enbart」はほぼ{同|おな}じ{意味|いみ}ですが、「enbart」は「すっかりそれだけ」と{言|い}いたいとき、「endast」は「ある{数|かず}より{多|おお}くない」と{言|い}いたいときによく{使|つか}います。'),
   ex2=('Det beror inte enbart på pengar.','それはお{金|かね}だけが{原因|げんいん}ではありません。')),
 inv='SO'),
]
order=['s.andel.2','s.grad.4','s.begränsad.1','ökad','omfattande','utsträckning','ytterligare','relativt','endast','enbart']
passive=set()
def sid(k):
    k,_,n=k.partition('@'); return k if k.startswith('s.') else 's.'+k.replace(' ','-')+'.'+(n or '1')
words=[sid(k)+('*' if k in passive else '') for k in order]
reading=('Studenter som arbetar',[
 'Karin har gett gruppen en artikel om studenter som arbetar. Artikeln bygger på svar från 3 000 studenter, så den är relativt omfattande.',
 'Enligt artikeln har en stor andel av studenterna ett jobb, nästan 60 procent. Andelen har blivit större de senaste tio åren. Den ökade andelen kan bero på att det har blivit dyrt att bo i en stor stad.',
 'Men i vilken utsträckning påverkar jobbet studenternas resultat? Det beror på hur mycket man arbetar. Den som arbetar endast några timmar i veckan klarar sig lika bra som andra. Den som arbetar mer än 20 timmar får i hög grad sämre resultat.',
 'Kenji har själv ett jobb i en affär, men hans tid är begränsad. – Jag arbetar enbart på lördagar, säger han. Sara arbetar mer, 15 timmar i veckan, och hon tycker att det är svårt att hinna läsa.',
 '– Vi behöver ytterligare siffror, säger Ali. Hur många studenter har ett jobb som har med deras ämne att göra? Gruppen bestämmer sig för att fråga Karin.'],
 [ch('q1','detail','Hur många studenter svarade på frågorna i artikeln?',['3 000','60','300','20'],'Artikeln bygger på svar från 3 000 studenter.','3000{人|にん}です。'),
  ch('q2','cause','Varför kan andelen studenter som arbetar ha ökat?',['Det har blivit dyrt att bo i en stor stad','Kurserna har blivit lättare','Fler studenter vill ha en bil','Det finns fler jobb i affärer'],'Den ökade andelen kan bero på att det har blivit dyrt att bo i en stor stad.','{大|おお}きな{町|まち}に{住|す}むのが{高|たか}くなったからかもしれません。'),
  ch('q3','usage','Vilka studenter får i hög grad sämre resultat?',['De som arbetar mer än 20 timmar i veckan','De som arbetar några timmar i veckan','De som inte arbetar alls','De som arbetar på lördagar'],'Den som arbetar mer än 20 timmar får i hög grad sämre resultat.','{週|しゅう}に20{時間|じかん}{以上|いじょう}{働|はたら}く{学生|がくせい}です。'),
  tf('q4','detail','Kenji arbetar på lördagar och söndagar.',False,'Jag arbetar enbart på lördagar, säger han.','ケンジは{土曜日|どようび}だけ{働|はたら}いています。'),
  tf('q5','inference','Gruppen tycker att artikeln inte säger allt de vill veta.',True,'Vi behöver ytterligare siffror, säger Ali.','もっと{数字|すうじ}が{必要|ひつよう}だと{言|い}っています。')])
conv=('Ni pratar om studier, arbete och tid.',
 ['Hur stor andel av din tid går till studier, arbete och fritid?','Är det bra att arbeta vid sidan av studierna? I vilken utsträckning?','Vad är relativt billigt och vad är dyrt i din stad?','Vad skulle du göra om du hade ytterligare två timmar varje dag?'])
module('mangd-och-omfattning','SWC-KUL-07-01-04','{量|りょう}と{範囲|はんい}',
 'Hur man i en akademisk text säger hur mycket, hur stor del och hur långt något gäller: med procent, med uttryck för grad och med ord som begränsar.',
 '{学術的|がくじゅつてき}な{文章|ぶんしょう}で、どのくらいの{量|りょう}か、どのくらいの{割合|わりあい}か、どの{程度|ていど}{当|あ}てはまるかを{言|い}う{方法|ほうほう}を{学|まな}びます：パーセント、{程度|ていど}を{表|あらわ}す{表現|ひょうげん}、{範囲|はんい}を{限|かぎ}る{言葉|ことば}。',
 'B2',[prev('m.exempel-och-precisering')],words,reading,conv,E,4871)
