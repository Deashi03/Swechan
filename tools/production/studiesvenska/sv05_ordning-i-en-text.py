import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from dsl import *
from addsense import add_sense, set_label, set_sense
TAGS[:]=['studier','språk']
set_sense('s.därefter.2',examples=[{'sv':'Priset var lågt, och maten var därefter.','ja':'{値段|ねだん}は{安|やす}く、{料理|りょうり}もそれなりでした。'}])
set_sense('s.föregående.1',examples=[{'sv':'Läs det föregående stycket en gång till.','ja':'{前|まえ}の{段落|だんらく}をもう{一度|いちど}{読|よ}んでください。'},{'sv':'Under föregående år steg priserna mycket.','ja':'{前年|ぜんねん}は{物価|ぶっか}が{大|おお}きく{上|あ}がりました。'}],
 explanation={'sv':'Föregående betyder det som kom just före. Man talar om föregående år, föregående sida eller det föregående stycket i en text. Motsatsen är nästa eller följande. Ordet är lite formellt; i vardagen säger man oftare förra, till exempel förra veckan.','ja':'「föregående」は、すぐ{前|まえ}に{来|き}たものという{意味|いみ}です。「föregående år（{前年|ぜんねん}）」「föregående sida（{前|まえ}のページ）」や、{文章|ぶんしょう}の{前|まえ}の{段落|だんらく}について{使|つか}います。{反対|はんたい}は「nästa」や「följande」です。{少|すこ}しかたい{言葉|ことば}で、ふだんは「förra veckan（{先週|せんしゅう}）」のように「förra」をよく{使|つか}います。'})
E=[
x('inledningsvis','adverb','B2',
 s('はじめに、{冒頭|ぼうとう}で','I början av en text, ett tal eller ett möte.','{文章|ぶんしょう}や{話|はなし}、{会議|かいぎ}のはじめに。','Inledningsvis vill jag tacka alla som har kommit.','はじめに、{来|き}てくださった{皆|みな}さんにお{礼|れい}を{申|もう}し{上|あ}げます。',
   reg='formal',
   expl=('Inledningsvis visar att man börjar: det som kommer är den första delen av en text eller ett tal. Ordet är formellt och står ofta först i meningen. I vardagen säger man först eller i början.','「inledningsvis」は、これから{始|はじ}めること、つまり{続|つづ}く{部分|ぶぶん}が{文章|ぶんしょう}や{話|はなし}の{最初|さいしょ}の{部分|ぶぶん}であることを{示|しめ}します。かたい{言葉|ことば}で、よく{文|ぶん}の{最初|さいしょ}に{置|お}きます。ふだんは「först」や「i början」と{言|い}います。'),
   ex2=('Inledningsvis beskriver texten hur staden ser ut.','{文章|ぶんしょう}ははじめに、その{町|まち}の{様子|ようす}を{描写|びょうしゃ}しています。')),
 inv='SO'),
x('avslutningsvis','adverb','B2',
 s('{最後|さいご}に、{締|し}めくくりに','I slutet av en text, ett tal eller ett möte.','{文章|ぶんしょう}や{話|はなし}、{会議|かいぎ}の{終|お}わりに。','Avslutningsvis vill jag säga tack för i dag.','{最後|さいご}に、{今日|きょう}はありがとうございました。',
   reg='formal',
   expl=('Avslutningsvis visar att man snart är klar: det som kommer är det sista i texten eller talet. Slutligen kan vara det sista steget i en lista, men avslutningsvis gäller hela texten eller talet. Ordet är formellt.','「avslutningsvis」は、もうすぐ{終|お}わること、つまり{続|つづ}く{部分|ぶぶん}が{文章|ぶんしょう}や{話|はなし}の{最後|さいご}であることを{示|しめ}します。「slutligen」は{並|なら}べたことの{最後|さいご}の{一|ひと}つにも{使|つか}いますが、「avslutningsvis」は{文章|ぶんしょう}や{話|はなし}{全体|ぜんたい}の{締|し}めくくりに{使|つか}います。かたい{言葉|ことば}です。'),
   ex2=('Avslutningsvis ger texten några råd till nya studenter.','{文章|ぶんしょう}は{最後|さいご}に、{新入生|しんにゅうせい}へのアドバイスをいくつか{挙|あ}げています。')),
 inv='SO'),
x('sammanfattningsvis','adverb','B2',
 s('まとめると、{要|よう}するに','Kort sagt; när man säger det viktigaste av det man har sagt förut.','{短|みじか}く{言|い}えば。それまでに{言|い}ったことの{要点|ようてん}を{述|の}べるときに。','Sammanfattningsvis är resultaten goda.','まとめると、{結果|けっか}は{良好|りょうこう}です。',
   reg='formal',
   expl=('Sammanfattningsvis visar att man säger det viktigaste av allt man har skrivit, med få ord. Det står ofta i början av det sista stycket. Avslutningsvis betyder bara att man slutar, men efter sammanfattningsvis kommer det viktigaste av hela texten, med få ord.','「sammanfattningsvis」は、それまでに{書|か}いたことの{要点|ようてん}を{短|みじか}く{述|の}べることを{示|しめ}します。よく{最後|さいご}の{段落|だんらく}のはじめに{置|お}きます。「avslutningsvis」は{終|お}わることを{示|しめ}すだけですが、「sammanfattningsvis」の{後|あと}には{文章|ぶんしょう}{全体|ぜんたい}の{短|みじか}いまとめが{来|き}ます。'),
   ex2=('Sammanfattningsvis kan man säga att de flesta trivs.','まとめると、ほとんどの{人|ひと}が{満足|まんぞく}していると{言|い}えます。')),
 inv='SO'),
a('följande','indecl','B1',
 s('{次|つぎ}の、{以下|いか}の','Som kommer efter, i en text eller i en lista.','{文章|ぶんしょう}やリストで、このあとに{来|く}る。','Svara på följande frågor.','{次|つぎ}の{質問|しつもん}に{答|こた}えなさい。',lab='som kommer efter',order=1,
   expl=('Följande pekar fram mot det som kommer efter: följande frågor, på följande sätt. Efter följande kommer ofta en lista.','「följande」は、このあとに{来|く}るものを{指|さ}します：「följande frågor（{次|つぎ}の{質問|しつもん}）」「på följande sätt（{次|つぎ}のように）」。「följande」の{後|あと}には、よくリストが{続|つづ}きます。'),
   ex2=('Det fungerar på följande sätt: först trycker du här.','{次|つぎ}のようにします。まずここを{押|お}してください。')),
 s('（{時間|じかん}で）{次|つぎ}の、{翌|よく}〜','Som kommer närmast efter i tid.','{時間|じかん}で、すぐあとに{来|く}る。','Följande dag reste de hem.','{翌日|よくじつ}、{彼|かれ}らは{家|いえ}に{帰|かえ}りました。',lab='nästa i tid',order=2),
 inv='SO'),
a('nuvarande','indecl','B1',
 s('{現在|げんざい}の、{今|いま}の','Som finns eller gäller nu.','{今|いま}ある、{今|いま}{当|あ}てはまる。','Min nuvarande lägenhet är för liten.','{今|いま}のアパートは{狭|せま}すぎます。',
   expl=('Nuvarande betyder det som gäller just nu, inte förut och kanske inte i framtiden: min nuvarande stad, det nuvarande priset. Ordet har samma form före alla substantiv.','「nuvarande」は、{以前|いぜん}でもなく、{将来|しょうらい}でもないかもしれない、{今|いま}{当|あ}てはまるものを{表|あらわ}します：「min nuvarande stad（{今|いま}{住|す}んでいる{町|まち}）」「det nuvarande priset（{現在|げんざい}の{値段|ねだん}）」。どの{名詞|めいし}の{前|まえ}でも{形|かたち}は{変|か}わりません。'),
   ex2=('Det nuvarande priset gäller till maj.','{現在|げんざい}の{価格|かかく}は5{月|がつ}まで{有効|ゆうこう}です。')),
 inv='SO'),
x('ovan','adverb','B2',
 s('{上|うえ}で、{上記|じょうき}で','Längre upp i samma text.','{同|おな}じ{文章|ぶんしょう}の、もっと{上|うえ}のほうで。','Se bilden ovan.','{上|うえ}の{図|ず}を{見|み}てください。',lab='längre upp i texten',
   coll=['se ovan','som nämns ovan','texten ovan'],reg='formal',
   expl=('Ovan pekar bakåt mot något som redan står tidigare i texten: se ovan, som jag skrev ovan. Ordet är formellt och används nästan bara i texter. Motsatsen är nedan. Det finns också ett annat ovan, som betyder att man inte är van vid något.','「ovan」は、{文章|ぶんしょう}のもっと{前|まえ}に{書|か}いてあることを{指|さ}します：「se ovan（{上記|じょうき}{参照|さんしょう}）」「som jag skrev ovan（{上|うえ}で{書|か}いたように）」。かたい{言葉|ことば}で、ほとんど{書|か}き{言葉|ことば}だけで{使|つか}います。{反対|はんたい}は「nedan」です。「{慣|な}れていない」という{意味|いみ}の{別|べつ}の「ovan」もあります。'),
   ex2=('Som jag skrev ovan börjar kursen i augusti.','{上|うえ}で{書|か}いたように、コースは8{月|がつ}に{始|はじ}まります。')),
 key='ovan-adverb',inv='SO'),
x('nedan','adverb','B2',
 s('{下|した}で、{以下|いか}で','Längre ner i samma text.','{同|おな}じ{文章|ぶんしょう}の、もっと{下|した}のほうで。','Läs reglerna nedan.','{下|した}の{規則|きそく}を{読|よ}んでください。',
   coll=['se nedan','listan nedan','som nämns nedan'],reg='formal',
   expl=('Nedan pekar fram mot något som kommer senare i texten: se nedan, listan nedan. Ordet är formellt och används i texter, till exempel i mejl och regler. Motsatsen är ovan. Följande liknar nedan, men följande står före ett substantiv: följande regler.','「nedan」は、{文章|ぶんしょう}のもっと{後|あと}に{来|く}るものを{指|さ}します：「se nedan（{下記|かき}{参照|さんしょう}）」「listan nedan（{下|した}のリスト）」。かたい{言葉|ことば}で、メールや{規則|きそく}などの{書|か}き{言葉|ことば}で{使|つか}います。{反対|はんたい}は「ovan」です。「följande」も{似|に}ていますが、「följande」は「följande regler」のように{名詞|めいし}の{前|まえ}に{置|お}きます。'),
   ex2=('Du hittar alla tider i listan nedan.','すべての{時間|じかん}は{下|した}のリストにあります。')),
 inv='SO'),
]
order=['s.därefter.1','s.slutligen.1','följande','s.föregående.1','nuvarande','inledningsvis','avslutningsvis','sammanfattningsvis','ovan-adverb','nedan']
passive=set()
def sid(k):
    k,_,n=k.partition('@'); return k if k.startswith('s.') else 's.'+k.replace(' ','-')+'.'+(n or '1')
words=[sid(k)+('*' if k in passive else '') for k in order]
reading=('En text med tydlig ordning',[
 'Kenji ska skriva en kort text om sin nuvarande stad, Uppsala. Karin har skickat ett mejl till honom. ”Läs mina råd nedan innan du börjar”, skriver hon.',
 '”Inledningsvis skriver du vilken fråga texten ska svara på. Därefter kommer de olika delarna. Varje del ska bygga på den föregående, så att man kan följa med hela vägen.”',
 '”Slutligen kommer den sista delen. Avslutningsvis kan du ge en egen tanke om framtiden. Men om du skriver sammanfattningsvis, ska det som kommer efter vara kort och bara säga det viktigaste.”',
 'Kenji börjar skriva: ”Min nuvarande stad är Uppsala. I texten svarar jag på följande fråga: varför trivs så många studenter här?” Sedan skriver han om parker, cyklar och billig mat. Han skriver också om vintern, när det är kallt och mörkt.',
 'Till sist skriver han: ”Sammanfattningsvis är Uppsala en bra stad för studenter, av de orsaker som jag har gett ovan.” Karin svarar samma dag: – Bra! Nu har texten en tydlig ordning.'],
 [ch('q1','detail','Vad ska Kenji skriva om?',['Sin nuvarande stad','Sin familj i Japan','En bok han har läst','Sitt första jobb'],'Kenji ska skriva en kort text om sin nuvarande stad, Uppsala.','{今|いま}{住|す}んでいる{町|まち}、ウプサラについて{書|か}きます。'),
  ch('q2','usage','Vad ska komma inledningsvis i texten?',['Vilken fråga texten ska svara på','En egen tanke om framtiden','Det viktigaste av hela texten, kort','Orsakerna till att studenter trivs'],'Inledningsvis skriver du vilken fråga texten ska svara på.','{文章|ぶんしょう}が{答|こた}える{問|と}いを{最初|さいしょ}に{書|か}きます。'),
  ch('q3','usage','Vad ska komma efter ordet sammanfattningsvis?',['Det viktigaste, kort','En ny fråga','Många nya exempel','En lista med alla delar'],'… ska det som kommer efter vara kort och bara säga det viktigaste.','{短|みじか}く、いちばん{大切|たいせつ}なことだけを{書|か}きます。'),
  tf('q4','detail','Kenji skriver bland annat om parker och cyklar.',True,'Sedan skriver han om parker, cyklar och billig mat.','{公園|こうえん}や{自転車|じてんしゃ}について{書|か}いています。'),
  tf('q5','inference','Karin är inte nöjd med Kenjis text.',False,'Bra! Nu har texten en tydlig ordning.','カリンは「よくできた」と{言|い}っています。')])
conv=('Ni berättar för varandra om en dag eller en resa i rätt ordning.',
 ['Berätta om din morgon. Vad gör du först, därefter och slutligen?','Vad tycker du om din nuvarande stad?','Hur börjar du en text eller ett tal på ditt eget språk?','Sammanfattningsvis: vad är det viktigaste du har lärt dig den här veckan?'])
module('ordning-i-en-text','SWC-KUL-07-01-05','{文章|ぶんしょう}の{順序|じゅんじょ}',
 'Hur man visar ordningen i en text: hur man börjar, går vidare och slutar, sammanfattar och visar till andra delar av samma text.',
 '{文章|ぶんしょう}の{順序|じゅんじょ}を{示|しめ}す{方法|ほうほう}を{学|まな}びます：どう{始|はじ}め、どう{進|すす}め、どう{終|お}えるか、どうまとめるか、{同|おな}じ{文章|ぶんしょう}のほかの{部分|ぶぶん}をどう{指|さ}すか。',
 'B2',[prev('m.mangd-och-omfattning')],words,reading,conv,E,4872)
