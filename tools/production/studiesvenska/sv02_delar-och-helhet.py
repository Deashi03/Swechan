import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from dsl import *
from addsense import add_sense, set_label, set_sense
TAGS[:]=['studier','språk']
# Studiesvenska: ingå används här om delar av en kurs eller en text, inte bara om det som följer med när man köper något
set_sense('s.ingå.1',explanation={'sv':'Det som ingår är en del av något större. En bok kan ingå i en kurs, och ibland ingår frukost i priset på ett hotell.','ja':'「ingå」は、{何|なに}かが{大|おお}きなものの{一部|いちぶ}であることを{表|あらわ}します。{本|ほん}がコースに{含|ふく}まれていたり、ホテルの{料金|りょうきん}に{朝食|ちょうしょく}が{含|ふく}まれていたりします。'},
 examples=[{'sv':'Frukost ingår i priset.','ja':'{料金|りょうきん}には{朝食|ちょうしょく}が{含|ふく}まれています。'},{'sv':'Den här boken ingår i kursen.','ja':'この{本|ほん}はコースの{教材|きょうざい}に{含|ふく}まれています。'}])
set_sense('s.helhet.1',examples=[{'sv':'Helheten är mer än alla delarna.','ja':'{全体|ぜんたい}は、すべての{部分|ぶぶん}を{合|あ}わせた{以上|いじょう}のものです。'}])
set_sense('s.enskild.1',explanation={'sv':'Enskild betyder ofta en enda, till exempel varje enskild elev. I lagar betyder den enskilde en människa eller ett företag, inte staten eller en kommun. Det finns också uttryck som en enskild väg, alltså en väg som inte ägs av staten eller kommunen.','ja':'「enskild」は「varje enskild elev（{生徒|せいと}{一人一人|ひとりひとり}）」のように、「{一|ひと}つ{一|ひと}つの」という{意味|いみ}でよく{使|つか}います。{法律|ほうりつ}では「den enskilde」は、{国|くに}や{自治体|じちたい}ではない{個人|こじん}や{会社|かいしゃ}を{意味|いみ}します。「en enskild väg（{私道|しどう}）」のように、{国|くに}や{自治体|じちたい}のものではない、という{意味|いみ}もあります。'})
E=[
n('innehåll','ett innehållet innehåll innehållen','B1',
 s('{中身|なかみ}','Det som finns i en låda, en väska eller en annan sak.','{箱|はこ}やかばんなどの{中|なか}に{入|はい}っているもの。','Hon tömde väskans innehåll på bordet.','{彼女|かのじょ}はかばんの{中身|なかみ}をテーブルの{上|うえ}に{出|だ}しました。',lab='i en sak',order=1,lv='A2'),
 s('{内容|ないよう}','Det som står i en text, eller det som man får veta i en film eller en kurs.','{文章|ぶんしょう}や{映画|えいが}、コースなどが{扱|あつか}っていること。','Innehållet i boken är intressant.','その{本|ほん}の{内容|ないよう}はおもしろいです。',lab='i en text',order=2,
   expl=('Innehållet är det som står i en text eller sägs i en film. Man talar om innehållet i en bok, i ett mejl eller i en kurs. Formen är något annat än innehållet: det är hur texten ser ut.','「innehåll」は、{文章|ぶんしょう}に{書|か}いてあることや{映画|えいが}で{語|かた}られることです。{本|ほん}、メール、コースなどの{内容|ないよう}について{使|つか}います。「form（{形式|けいしき}）」は{内容|ないよう}とは{別|べつ}のもので、{文章|ぶんしょう}の{見|み}た{目|め}や{形|かたち}のことです。'),
   ex2=('Läraren talade mer om innehållet än om formen.','{先生|せんせい}は{形式|けいしき}よりも{内容|ないよう}について{多|おお}く{話|はな}しました。')),
 inv='SO'),
v('omfatta','1 omfattar omfattade omfattat omfatta','B1',
 s('（{範囲|はんい}として）{含|ふく}む、〜にわたる','Ha något som sina delar; vara så stor eller lång.','{何|なに}かをその{中|なか}に{含|ふく}む、ある{大|おお}きさや{長|なが}さがある。','Kursen omfattar tio veckor.','そのコースは10{週間|しゅうかん}にわたります。',lab='innehålla',order=1,
   expl=('Omfatta säger hur stort något är eller vad som ingår i det. Man skriver att en kurs omfattar tio veckor eller att en text omfattar tjugo sidor. Ordet är lite formellt och vanligt i planer och regler.','「omfatta」は、{何|なに}かがどのくらいの{大|おお}きさか、{何|なに}が{含|ふく}まれているかを{表|あらわ}します。「コースが10{週間|しゅうかん}にわたる」「{文章|ぶんしょう}が20ページある」のように{使|つか}います。{少|すこ}しかたい{言葉|ことば}で、{計画|けいかく}や{規則|きそく}によく{出|で}てきます。'),
   ex2=('Arbetet ska omfatta minst åtta sidor.','そのレポートは{少|すく}なくとも8ページなければなりません。')),
 s('（{考|かんが}えや{信仰|しんこう}を）{持|も}つ、{支持|しじ}する','Ha en tro eller en tanke som sin egen.','ある{信仰|しんこう}や{考|かんが}えを{自分|じぶん}のものとして{持|も}つ。','Han omfattar samma tro som sina föräldrar.','{彼|かれ}は{両親|りょうしん}と{同|おな}じ{信仰|しんこう}を{持|も}っています。',lab='ha som tro',order=2,lv='C1',reg='formal'),
 inv=('SO',1)),
n('aspekt','en aspekten aspekter aspekterna','B2',
 s('{側面|そくめん}、{観点|かんてん}','En sida av en sak eller ett problem, som man kan tänka på för sig.','ある{物事|ものごと}や{問題|もんだい}の、{別|べつ}に{考|かんが}えることができる{一|ひと}つの{面|めん}。','Pengar är en viktig aspekt av studentlivet.','お{金|かね}は{学生生活|がくせいせいかつ}の{大切|たいせつ}な{側面|そくめん}です。',
   coll=['en viktig aspekt','olika aspekter av','ur flera aspekter'],
   expl=('En aspekt är en av flera sidor av samma sak. När man skriver om mat kan man till exempel ta upp en aspekt om hälsa och en om pengar. Aspekt används mest i texter och diskussioner, och man säger ofta olika aspekter av något. En del är en bit av en sak, men en aspekt är ett sätt att se på hela saken.','「aspekt」は、{同|おな}じ{物事|ものごと}のいくつかある{面|めん}の{一|ひと}つです。たとえば{食|た}べ{物|もの}について{書|か}くとき、{健康|けんこう}の{面|めん}とお{金|かね}の{面|めん}を{取|と}り{上|あ}げることができます。おもに{文章|ぶんしょう}や{議論|ぎろん}で{使|つか}い、「olika aspekter av（〜のさまざまな{側面|そくめん}）」とよく{言|い}います。「del（{部分|ぶぶん}）」は{物|もの}の{一部|いちぶ}ですが、「aspekt」は{全体|ぜんたい}をある{見方|みかた}から{見|み}たものです。'),
   ex2=('Vi måste tänka på alla aspekter av problemet.','{私|わたし}たちは、その{問題|もんだい}のあらゆる{側面|そくめん}を{考|かんが}えなければなりません。')),
 inv='SO'),
a('övrig','övrigt övriga övriga','B1',
 s('{残|のこ}りの、そのほかの','Som finns kvar när man har tagit bort eller talat om några.','いくつかを{取|と}り{出|だ}したり、{話|はな}したりしたあとに{残|のこ}っている。','Två studenter kom, men de övriga stannade hemma.','{学生|がくせい}が{二人|ふたり}{来|き}ましたが、ほかの{人|ひと}たちは{家|いえ}にいました。',
   expl=('De övriga är alla andra, de som är kvar i gruppen. Man säger också i övrigt när man går vidare till resten: i övrigt är allt bra.','「de övriga」は、グループに{残|のこ}っているほかの{全員|ぜんいん}のことです。「i övrigt（そのほかの{点|てん}では）」は、{残|のこ}りのことに{話|はなし}を{移|うつ}すときに{使|つか}います：「i övrigt är allt bra（そのほかはすべて{順調|じゅんちょう}です）」。'),
   ex2=('Kenji läser den första delen och Sara läser den övriga texten.','ケンジが{最初|さいしょ}の{部分|ぶぶん}を{読|よ}み、サラが{残|のこ}りの{文章|ぶんしょう}を{読|よ}みます。')),
 inv='SO'),
x('samtliga','pronoun','B2',
 s('すべての、{全員|ぜんいん}','Alla, utan att någon saknas.','{誰|だれ}も{欠|か}けることなく、すべて。','Samtliga studenter fick ett mejl från läraren.','すべての{学生|がくせい}が{先生|せんせい}からメールを{受|う}け{取|と}りました。',
   reg='formal',
   expl=('Samtliga betyder alla, men ordet är formellt och används mest i texter, mejl och regler. Det står före ett substantiv i plural eller ensamt: samtliga kom. Till skillnad från alla säger samtliga extra tydligt att ingen saknas.','「samtliga」は「alla（すべての）」と{同|おな}じ{意味|いみ}ですが、かたい{言葉|ことば}で、おもに{文章|ぶんしょう}やメール、{規則|きそく}で{使|つか}います。{複数形|ふくすうけい}の{名詞|めいし}の{前|まえ}に{置|お}くか、{単独|たんどく}で「samtliga kom（{全員|ぜんいん}が{来|き}た）」のように{使|つか}います。「alla」と{違|ちが}って、{一人|ひとり}も{欠|か}けていないことをはっきり{示|しめ}します。'),
   ex2=('Samtliga var på plats när kursen började.','コースが{始|はじ}まったとき、{全員|ぜんいん}がそろっていました。')),
 inv='SO'),
x('dels','conjunction','B2',
 s('{一|ひと}つには〜、もう{一|ひと}つには〜','Används två gånger för att visa två delar av samma sak: dels det ena, dels det andra.','{二回|にかい}{使|つか}って、{同|おな}じことの{二|ふた}つの{部分|ぶぶん}を{示|しめ}す。','Vi ska dels läsa, dels skriva.','{私|わたし}たちは{読|よ}むことと{書|か}くことの{両方|りょうほう}をします。',
   coll=['dels … dels'],reg='formal',
   expl=('Dels kommer nästan alltid två gånger: dels det ena, dels det andra. Man använder det när man räknar upp två saker som båda gäller, ofta två orsaker eller två delar. Det liknar både … och, men dels … dels är mer formellt och vanligt i texter.','「dels」はほとんどいつも「dels A, dels B」と{二回|にかい}{使|つか}います。どちらも{当|あ}てはまる{二|ふた}つのこと、たとえば{二|ふた}つの{理由|りゆう}や{二|ふた}つの{部分|ぶぶん}を{挙|あ}げるときに{使|つか}います。「både … och（〜も〜も）」に{似|に}ていますが、「dels … dels」のほうがかたく、{文章|ぶんしょう}でよく{使|つか}われます。'),
   ex2=('Hon flyttade dels för jobbet, dels för att hon ville bo nära havet.','{彼女|かのじょ}が{引|ひ}っ{越|こ}したのは、{一|ひと}つには{仕事|しごと}のため、もう{一|ひと}つには{海|うみ}の{近|ちか}くに{住|す}みたかったからです。')),
 inv='SO'),
]
order=['s.helhet.1','innehåll@2','s.struktur.1','s.ingå.1','omfatta','aspekt','s.enskild.1','övrig','samtliga','dels']
passive=set()
def sid(k):
    k,_,n=k.partition('@'); return k if k.startswith('s.') else 's.'+k.replace(' ','-')+'.'+(n or '1')
words=[sid(k)+('*' if k in passive else '') for k in order]
reading=('Ett arbete i grupp',[
 'Kenji, Sara och Ali ska göra ett arbete om hur studenter i Uppsala äter. Arbetet ingår i kursen och ska omfatta tio sidor. Karin har skickat ett mejl till samtliga studenter med alla regler.',
 'Först pratar gruppen om innehållet. – Vi kan dels fråga studenter, dels läsa vad andra har skrivit, säger Sara. Ali vill skriva om pengar, och Kenji vill skriva om hälsa. – Det är två viktiga aspekter, säger Sara. Men hur hänger de ihop?',
 'De bestämmer en struktur: en del om pengar, en del om hälsa och en kort del om miljö. Ali skriver om pengar och Kenji om hälsa. Sara tar hand om de övriga delarna.',
 'Varje enskild student ska också skriva en kort text om sitt eget arbete i gruppen. – Det är bra, säger Kenji. Då ser Karin vad var och en har gjort.',
 'När alla delar är klara, läser de texten tillsammans. Först känns den konstig, men när de flyttar några stycken blir den en helhet. – Nu hänger allt ihop, säger Ali.'],
 [ch('q1','detail','Hur många sidor ska arbetet omfatta?',['Tio sidor','Två sidor','Tjugo sidor','Fem sidor'],'Arbetet ingår i kursen och ska omfatta tio sidor.','10ページです。'),
  ch('q2','detail','Vilka två aspekter vill Ali och Kenji skriva om?',['Pengar och hälsa','Miljö och mat','Hälsa och sport','Pengar och boende'],'Ali vill skriva om pengar, och Kenji vill skriva om hälsa.','お{金|かね}と{健康|けんこう}です。'),
  ch('q3','detail','Vad gör Sara?',['Hon tar hand om de övriga delarna','Hon skriver om pengar','Hon skriver om hälsa','Hon skickar ett mejl till Karin'],'Sara tar hand om de övriga delarna.','サラは{残|のこ}りの{部分|ぶぶん}を{担当|たんとう}します。'),
  tf('q4','inference','Karin vill veta vad varje student har gjort i gruppen.',True,'Då ser Karin vad var och en har gjort.','{一人|ひとり}ひとりが{何|なに}をしたかがわかるようにしています。'),
  tf('q5','usage','Texten blir en helhet redan första gången de läser den.',False,'Först känns den konstig, men när de flyttar några stycken blir den en helhet.','{段落|だんらく}を{動|うご}かしてから、まとまりのある{全体|ぜんたい}になります。')])
conv=('Ni planerar ett arbete i grupp och delar upp det.',
 ['Vilka aspekter av studentlivet tycker du är viktigast?','Hur delar ni upp ett arbete i grupp?','Vad är viktigast för dig: innehållet eller strukturen i en text?','Ska varje enskild student få ett eget betyg för ett arbete i grupp? Varför?'])
module('delar-och-helhet','SWC-KUL-07-01-02','{部分|ぶぶん}と{全体|ぜんたい}',
 'Hur man i en akademisk text talar om delarna i ett arbete och om hur de bildar en helhet: vad något innehåller, vilka sidor en fråga har och hur man räknar upp delar.',
 '{学術的|がくじゅつてき}な{文章|ぶんしょう}で、レポートなどの{部分|ぶぶん}と、それらがどのように{全体|ぜんたい}をつくるかについて{話|はな}す{方法|ほうほう}を{学|まな}びます：{何|なに}が{含|ふく}まれているか、{問題|もんだい}にどんな{側面|そくめん}があるか、{部分|ぶぶん}をどう{挙|あ}げるか。',
 'B1',[prev('m.definiera-och-beskriva')],words,reading,conv,E,4869)
