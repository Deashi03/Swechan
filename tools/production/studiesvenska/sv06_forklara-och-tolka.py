import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from dsl import *
from addsense import add_sense, set_label, set_sense
TAGS[:]=['studier','språk']
set_sense('s.tolka.2',frame={'subject':'Läraren','complement':'texten'})
set_sense('s.tolkning.2',defSv='När någon säger på ett annat språk vad en annan person säger.')
set_sense('s.föreställning.1',examples=[{'sv':'Hans föreställning om Sverige var helt fel.','ja':'{彼|かれ}のスウェーデンのイメージはまったく{間違|まちが}っていました。'},{'sv':'Många har en föreställning om livet på landet som inte stämmer.','ja':'{田舎|いなか}の{生活|せいかつ}について、{事実|じじつ}と{違|ちが}うイメージを{持|も}っている{人|ひと}が{多|おお}いです。'}],
 explanation={'sv':'En föreställning är den bild eller idé man har om hur något är eller kommer att bli, till exempel ens föreställning om ett land, ett jobb eller vuxenlivet. Ofta stämmer föreställningen inte helt med verkligheten. Ordet kan också betyda något man ser på en teater, men här gäller det tankar.','ja':'「föreställning」は、ある{国|くに}・{仕事|しごと}・{大人|おとな}の{生活|せいかつ}などが、どうであるか、どうなるかについて{持|も}っているイメージや{考|かんが}えです。{実際|じっさい}とはあまり{一致|いっち}しないことがよくあります。{劇|げき}の「{公演|こうえん}」という{意味|いみ}もありますが、ここでは{考|かんが}えの{意味|いみ}です。'},
 usageNote={'sv':'En föreställning är bilden man har i huvudet, ofta av ett land, ett jobb eller en grupp. Verbet föreställa sig och uttrycket se framför sig beskriver att man gör en sådan bild.','ja':'föreställning は、たとえば{国|くに}、{仕事|しごと}、ある{集団|しゅうだん}について{頭|あたま}の{中|なか}にあるイメージです。{動詞|どうし}の föreställa sig と{表現|ひょうげん}の se framför sig は、そういうイメージを{作|つく}ることを{表|あらわ}します。'})
set_sense('s.föreställning.1',synonyms=[{'senseId':'s.fantasi.1','relation':'related'},{'senseId':'s.fantasifull.1','relation':'related'},{'senseId':'s.fantisera.1','relation':'related'}])
set_sense('s.föreställning.2',examples=[{'sv':'Föreställningen börjar klockan sju.','ja':'{公演|こうえん}は{七時|しちじ}に{始|はじ}まります。'},{'sv':'Kvällens föreställning var mycket bra.','ja':'{今夜|こんや}の{公演|こうえん}はとてもよかったです。'}])
set_sense('s.utgångspunkt.1',examples=[{'sv':'Vår utgångspunkt är att alla ska få säga vad de tycker.','ja':'わたしたちの{出発点|しゅっぱつてん}は、{全員|ぜんいん}が{自分|じぶん}の{考|かんが}えを{言|い}えるということです。'},{'sv':'Diskussionen tog sin utgångspunkt i en kort film.','ja':'その{話|はな}し{合|あ}いは、{短|みじか}い{映画|えいが}を{出発点|しゅっぱつてん}にしました。'}])
set_sense('s.utifrån.2',usageNote={'sv':'I den här betydelsen står ordet före ett substantiv, som en preposition: utifrån sina egna kunskaper.','ja':'この{意味|いみ}では{名詞|めいし}の{前|まえ}に{置|お}き、{前置詞|ぜんちし}のように{使|つか}います：「utifrån sina egna kunskaper（{自分|じぶん}の{知識|ちしき}をもとに）」。'})
set_sense('s.utifrån.1',examples=[{'sv':'Hon ser på familjen utifrån.','ja':'{彼女|かのじょ}はその{家族|かぞく}を{外|そと}から{見|み}ています。'}])
set_sense('s.utifrån.2',explanation={'sv':'Utifrån säger här vad man bygger på eller börjar från: utifrån frågorna, utifrån sin egen bakgrund. Det man gör utifrån något har det som utgångspunkt.','ja':'ここでの「utifrån」は、{何|なに}をもとにしているか、{何|なに}から{始|はじ}めるかを{表|あらわ}します：「utifrån frågorna（{質問|しつもん}をもとに）」「utifrån sin egen bakgrund（{自分|じぶん}の{背景|はいけい}から）」。{何|なに}かを「utifrån」{行|おこな}うときは、それが{出発点|しゅっぱつてん}になっています。'})
E=[
n('förklaring','en förklaringen förklaringar förklaringarna','B1',
 s('{説明|せつめい}','Det man säger eller skriver för att göra något lätt att förstå, eller för att visa varför något har hänt.','{何|なに}かをわかりやすくするため、または{何|なに}かが{起|お}こった{理由|りゆう}を{示|しめ}すために{言|い}ったり{書|か}いたりすること。','Läraren gav en tydlig förklaring.','{先生|せんせい}はわかりやすい{説明|せつめい}をしました。',lab='som gör något lätt att förstå',order=1,
   expl=('En förklaring gör något lätt att förstå eller säger varför något har hänt. Man ger en förklaring till något, och man kan söka en förklaring när något är konstigt.','「förklaring」は、{何|なに}かをわかりやすくしたり、{何|なに}かが{起|お}こった{理由|りゆう}を{述|の}べたりするものです。「ge en förklaring till något（〜について{説明|せつめい}する）」と{言|い}い、おかしなことがあるときは{説明|せつめい}を{探|さが}します。'),
   ex2=('Det finns ingen enkel förklaring till problemet.','その{問題|もんだい}には{簡単|かんたん}な{説明|せつめい}がありません。')),
 s('（{公式|こうしき}の）{声明|せいめい}、{宣言|せんげん}','Det som en ledare eller en myndighet säger officiellt till alla.','{指導者|しどうしゃ}や{役所|やくしょ}が、{公式|こうしき}にみんなに{向|む}けて{言|い}うこと。','Landets ledare läste upp en förklaring i radio.','{国|くに}の{指導者|しどうしゃ}がラジオで{声明|せいめい}を{読|よ}み{上|あ}げました。',lab='officiellt',order=2,lv='B2'),
 inv=('SO',1)),
]
order=['förklaring','s.tolka.2','s.tolkning.1','s.innebörd.1','s.uppfatta.1','s.uppfattning.1','s.föreställning.1','s.perspektiv.1','s.utgångspunkt.1','s.utifrån.2']
passive=set()
def sid(k):
    k,_,n=k.partition('@'); return k if k.startswith('s.') else 's.'+k.replace(' ','-')+'.'+(n or '1')
words=[sid(k)+('*' if k in passive else '') for k in order]
reading=('Samma text, olika tolkningar',[
 'I dag läser gruppen en kort berättelse om en man som går ut i skogen och aldrig kommer tillbaka. Karin frågar: – Hur tolkar ni slutet?',
 'Sara tror att mannen vill vara fri. Ali har en annan uppfattning: – Jag uppfattar honom som mycket ensam. Han är ledsen, inte fri. Han har ingen familj och inga vänner i berättelsen.',
 'Kenji läser texten utifrån sin egen bakgrund. – I Japan finns en föreställning om att naturen är en plats där man kan hitta lugn, säger han. Ur det perspektivet är slutet lyckligt.',
 'Karin säger att alla tre tolkningar är möjliga. – Det viktiga är att ni ger en förklaring till er tolkning och visar vad i texten ni har som utgångspunkt.',
 'Till sist frågar Kenji om ordet skog har en djupare innebörd i berättelsen. – Bra fråga, säger Karin. Det kan vi tala om nästa gång. Kenji skriver ner frågan så att han inte glömmer den.'],
 [ch('q1','detail','Vad händer med mannen i berättelsen?',['Han går ut i skogen och kommer aldrig tillbaka','Han flyttar till Japan','Han hittar en vän i skogen','Han blir sjuk och åker hem'],'… en man som går ut i skogen och aldrig kommer tillbaka.','{男|おとこ}は{森|もり}に{入|はい}り、{二度|にど}と{戻|もど}ってきません。'),
  ch('q2','detail','Hur uppfattar Ali mannen?',['Som ensam och ledsen','Som fri och glad','Som arg','Som lugn'],'Jag uppfattar honom som mycket ensam. Han är ledsen, inte fri.','アリは、{男|おとこ}をとても{孤独|こどく}で{悲|かな}しい{人|ひと}だと{受|う}け{取|と}っています。'),
  ch('q3','cause','Varför tycker Kenji att slutet är lyckligt?',['Han ser naturen som en plats där man hittar lugn','Mannen kommer tillbaka','Karin har sagt det','Mannen får en ny vän'],'I Japan finns en föreställning om att naturen är en plats där man kan hitta lugn.','{日本|にほん}では、{自然|しぜん}は{心|こころ}の{落|お}ち{着|つ}きを{見|み}つける{場所|ばしょ}だという{考|かんが}えがあるからです。'),
  tf('q4','inference','Karin tycker att bara en tolkning är rätt.',False,'Karin säger att alla tre tolkningar är möjliga.','カリンは、{三|みっ}つの{解釈|かいしゃく}はどれもありうると{言|い}っています。'),
  tf('q5','usage','Karin vill att studenterna visar vad i texten deras tolkning bygger på.',True,'… visar vad i texten ni har som utgångspunkt.','{解釈|かいしゃく}の{出発点|しゅっぱつてん}となる{部分|ぶぶん}を{示|しめ}してほしいと{言|い}っています。')])
conv=('Ni tolkar en berättelse, en film eller en bild tillsammans.',
 ['Har du läst en bok eller sett en film som man kan tolka på olika sätt?','Vilken föreställning om Sverige hade du innan du började lära dig svenska?','Hur kan ditt eget perspektiv påverka hur du uppfattar en text?','Vad är en bra utgångspunkt när man ska förklara något svårt?'])
module('forklara-och-tolka','SWC-KUL-07-01-06','{説明|せつめい}と{解釈|かいしゃく}',
 'Hur man talar om att förstå och tolka en text: vad den betyder, hur olika läsare uppfattar den, och hur man förklarar och motiverar sin tolkning.',
 '{文章|ぶんしょう}を{理解|りかい}し{解釈|かいしゃく}することについて{話|はな}す{方法|ほうほう}を{学|まな}びます：{文章|ぶんしょう}が{何|なに}を{意味|いみ}するか、{読|よ}む{人|ひと}によってどう{受|う}け{取|と}り{方|かた}が{違|ちが}うか、{自分|じぶん}の{解釈|かいしゃく}をどう{説明|せつめい}し{根拠|こんきょ}づけるか。',
 'B1',[prev('m.ordning-i-en-text')],words,reading,conv,E,4873)
