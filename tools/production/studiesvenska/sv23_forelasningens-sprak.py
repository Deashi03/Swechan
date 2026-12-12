import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from dsl import *
from addsense import add_sense, set_label, set_sense
TAGS[:]=['universitet','undervisning']

# återkomma.2 is 'happen again'; the lecture sense 'come back to a topic' (SO: återkomma till en fråga) was missing.
add_sense('e.återkomma',3,s('（{話題|わだい}に）{戻|もど}る、あとで{改|あらた}めて{取|と}り{上|あ}げる','Ta upp något igen senare, till exempel en fråga på en lektion eller i en text.','{授業|じゅぎょう}や{文章|ぶんしょう}などで、ある{問題|もんだい}をあとでもう{一度|いちど}{取|と}り{上|あ}げる。',
  'Den frågan återkommer jag till nästa vecka.','その{問題|もんだい}には{来週|らいしゅう}また{戻|もど}ります。',
  lab='ta upp igen',lv='B2',order=3,tags=['universitet','undervisning'],frame='Hon|',
  coll=['återkomma till något','återkomma till en fråga','som jag återkommer till'],
  ex2=('I slutet av boken återkommer hon till samma tanke.','{本|ほん}の{終|お}わりで、{彼女|かのじょ}は{同|おな}じ{考|かんが}えにまた{戻|もど}っています。'),
  expl=('Den som återkommer till något tar upp det igen senare. En lärare som säger Det återkommer jag till lovar att prata mer om saken längre fram. Man återkommer alltid till något. Utan till betyder ordet oftast att man hör av sig igen: Jag återkommer i morgon.',
        '「återkomma till」は、あることをあとでもう{一度|いちど}{取|と}り{上|あ}げることです。{先生|せんせい}が「Det återkommer jag till（それについてはあとで{話|はな}します）」と{言|い}えば、あとでもっと{話|はな}すと{約束|やくそく}しています。いつも「till」といっしょに{使|つか}います。「till」がないときは、たいてい「また{連絡|れんらく}する」という{意味|いみ}です：「Jag återkommer i morgon（{明日|あした}また{連絡|れんらく}します）」。')))

# Senses moved forward to Studiesvenska: rewritten only where the strict vocabulary check stopped them (same meaning).
set_sense('s.föreläsning.1',usageNote={'sv':'På svenska universitet börjar föreläsningar ofta kvart över, även om det står till exempel 10–12.',
  'ja':'スウェーデンの{大学|だいがく}では、「10–12」と{書|か}いてあっても、{講義|こうぎ}は15{分|ふん}{過|す}ぎに{始|はじ}まることがよくあります。'})
set_sense('s.avsnitt.1',defSv='En av delarna i något som visas på tv i flera delar.',defJa='テレビで{何回|なんかい}かに{分|わ}けて{放送|ほうそう}されるものの{一回分|いっかいぶん}。')
set_sense('s.avsnitt.2',explanation={'sv':'Längre texter delas in i avsnitt. En vetenskaplig artikel har till exempel ett avsnitt om metod och ett annat om resultat. I en föreläsning kan också kursens olika delar kallas avsnitt.',
  'ja':'{長|なが}い{文章|ぶんしょう}はいくつかの「avsnitt」に{分|わ}けられます。たとえば{学術論文|がくじゅつろんぶん}には、{方法|ほうほう}の{節|せつ}や{結果|けっか}の{節|せつ}があります。{講義|こうぎ}では、{講座|こうざ}のいろいろな{部分|ぶぶん}も「avsnitt」と{呼|よ}ばれることがあります。'})
set_sense('s.översikt.1',defSv='En bild eller text som visar det viktigaste av allt på en gång, utan att gå in på små saker.')
set_sense('s.ta-upp-kropp.1',defSv='Om kroppen: få in mat eller vatten i blodet.',defJa='{体|からだ}が{食|た}べ{物|もの}や{水|みず}を{血液|けつえき}に{取|と}り{込|こ}む。')
set_sense('s.ta-upp-kropp.4',defSv='Lyfta upp något, till exempel från marken.',defJa='{地面|じめん}などから{何|なに}かを{持|も}ち{上|あ}げる。',
  examples=[{'sv':'Hon tog upp boken från marken.','ja':'{彼女|かのじょ}は{地面|じめん}から{本|ほん}を{拾|ひろ}い{上|あ}げました。'}])
set_sense('s.ta-upp-kropp.5',examples=[{'sv':'Bordet tar upp halva rummet.','ja':'テーブルが{部屋|へや}の{半分|はんぶん}を{占|し}めています。'}])
set_sense('s.beröra.3',defSv='Ta upp ett ämne eller säga något om det, ofta utan att gå djupt in i det.',
  examples=[{'sv':'Boken berör frågor om pengar och arbete.','ja':'その{本|ほん}は、お{金|かね}と{仕事|しごと}の{問題|もんだい}に{触|ふ}れています。'},
            {'sv':'Läraren berörde frågan bara kort i slutet.','ja':'{先生|せんせい}は{最後|さいご}に{少|すこ}しだけその{問題|もんだい}に{触|ふ}れました。'}],
  explanation={'sv':'När en text berör ett ämne tar den upp det, men den behöver inte förklara allt. Man säger ofta att något bara berörs. Ordet kan också betyda att man rör vid något eller att något får en att känna något starkt; sammanhanget visar vilket.',
    'ja':'{文章|ぶんしょう}がある{話題|わだい}に「beröra」すると、それを{取|と}り{上|あ}げますが、すべてを{説明|せつめい}するとは{限|かぎ}りません。「bara berörs（{少|すこ}し{触|ふ}れられるだけ）」とよく{言|い}います。この{言葉|ことば}は「{物|もの}に{触|ふ}れる」や「{強|つよ}く{心|こころ}を{動|うご}かす」という{意味|いみ}にもなるので、{文脈|ぶんみゃく}で{判断|はんだん}します。'})
set_sense('s.fokusera.1',defSv='Tänka bara på en sak och inte på något annat.',defJa='{一|ひと}つのことだけを{考|かんが}え、ほかのことは{考|かんが}えない。')
set_sense('s.fokusera.2',defSv='Ställa in så att en bild blir skarp, till exempel när man tar ett foto.',defJa='{写真|しゃしん}を{撮|と}るときなどに、{像|ぞう}がはっきりするように{調整|ちょうせい}する。',
  examples=[{'sv':'Mobilen fokuserar själv på ansiktet.','ja':'スマートフォンが{自動|じどう}で{顔|かお}にピントを{合|あ}わせます。'}])
set_sense('s.fokus.1',defSv='Det som man tänker mest på just nu.',defJa='{今|いま}いちばん{注意|ちゅうい}を{向|む}けているもの。')
set_sense('s.fokus.2',defSv='Det läge där en bild blir skarp när man tar ett foto.',defJa='{写真|しゃしん}を{撮|と}るとき、{像|ぞう}がはっきり{写|うつ}る{状態|じょうたい}。')

E=[
a('övergripande','indecl','B2',
  s('{全体的|ぜんたいてき}な、{包括的|ほうかつてき}な','Som gäller helheten och inte de enskilda delarna.','{個々|ここ}の{部分|ぶぶん}ではなく、{全体|ぜんたい}にかかわる。',
    'Först får ni en övergripande bild av ämnet.','まず、このテーマの{全体像|ぜんたいぞう}をつかんでもらいます。',
    coll=['ett övergripande syfte','ett övergripande mål','en övergripande bild'],
    ex2=('Det övergripande målet är att alla ska kunna skriva en egen text.','{全体|ぜんたい}の{目標|もくひょう}は、{全員|ぜんいん}が{自分|じぶん}で{文章|ぶんしょう}を{書|か}けるようになることです。'),
    expl=('Något övergripande gäller hela saken, inte bara en del. En kurs har ett övergripande syfte och flera mindre mål för varje del. Generell betyder i stället att något gäller i de flesta fall, och allmän att det gäller för alla.',
          '「övergripande」なものは、{一部|いちぶ}だけでなく{全体|ぜんたい}にかかわります。{講座|こうざ}には{全体|ぜんたい}の{目的|もくてき}が{一|ひと}つあり、それぞれの{部分|ぶぶん}にはもっと{小|ちい}さな{目標|もくひょう}があります。「generell」はほとんどの{場合|ばあい}に{当|あ}てはまること、「allmän」はすべての{人|ひと}に{当|あ}てはまることを{表|あらわ}します。')),
  inv='SO'),
]
order=['s.föreläsning.1','s.avsnitt.2','s.översikt.1','övergripande','s.ta-upp-kropp.2','s.beröra.3','s.presentera.2','s.fokusera.1','s.fokus.1','s.återkomma.3']
passive=set()
words=[(k if k.startswith('s.') else 's.'+k.replace(' ','-')+'.1')+('*' if k in passive else '') for k in order]
reading=('Den första föreläsningen',[
 'Kenji sitter i ett stort rum med hundra andra studenter. Det är kursens första föreläsning, och Karin står längst fram.',
 '– I dag ska jag ge er en översikt över kursen, säger Karin. Det övergripande syftet är att ni ska förstå hur språk förändras. Kursen har fyra avsnitt. I dag ska jag ta upp det första: hur ord kommer in i ett språk från andra språk.',
 'Hon presenterar många exempel på en stor bild. Där finns engelska ord som har kommit in i svenskan, men också japanska ord som sushi. Kenji blir glad när han ser dem.',
 'Karin berör också frågan om varför vissa nya ord stannar kvar i språket och andra försvinner. – Det återkommer jag till nästa vecka, säger hon. I dag vill jag att ni fokuserar på var orden kommer ifrån.',
 'Efter föreläsningen säger Sara att det var svårt att hålla fokus i två timmar. Kenji håller med, men han har skrivit två hela sidor.'],
 [ch('q1','detail','Vad ger Karin studenterna i början av föreläsningen?',['En översikt över kursen','En lista med ord','En uppgift till nästa vecka','En bok om språk'],'– I dag ska jag ge er en översikt över kursen, säger Karin.','{講座|こうざ}の{概要|がいよう}を{説明|せつめい}します。'),
  ch('q2','detail','Hur många avsnitt har kursen?',['Fyra','Två','Tre','Fem'],'Kursen har fyra avsnitt.','{講座|こうざ}は{四|よっ}つの{部分|ぶぶん}に{分|わ}かれています。'),
  ch('q3','usage','Vad gör Karin med frågan om varför vissa nya ord försvinner?',['Hon säger något kort om den och tar upp den igen senare','Hon förklarar den noggrant i två timmar','Hon ger den som uppgift till studenterna','Hon säger att den inte är viktig'],'– Det återkommer jag till nästa vecka, säger hon.','{少|すこ}し{触|ふ}れるだけで、{来週|らいしゅう}また{取|と}り{上|あ}げます。'),
  tf('q4','detail','Karin vill att studenterna i dag fokuserar på var orden kommer ifrån.',True,'I dag vill jag att ni fokuserar på var orden kommer ifrån.','{今日|きょう}は{言葉|ことば}がどこから{来|き}たかに{集中|しゅうちゅう}してほしいと{言|い}っています。'),
  tf('q5','inference','Sara tyckte att det var lätt att lyssna hela tiden.',False,'Efter föreläsningen säger Sara att det var svårt att hålla fokus i två timmar.','サラは、2{時間|じかん}{集中|しゅうちゅう}し{続|つづ}けるのは{大変|たいへん}だったと{言|い}っています。')])
conv=('Ni pratar om hur det är att lyssna på en föreläsning.',
 ['Hur länge kan du hålla fokus när du lyssnar på en föreläsning?','Vad är bra med en översikt i början av en föreläsning?','Vad gör du när läraren bara berör något som du vill veta mer om?','Vilka ord i ditt språk kommer från andra språk?'])
module('forelasningens-sprak','SWC-KUL-07-04-02','{講義|こうぎ}の{言葉|ことば}',
 'Hur en lärare talar i en föreläsning: hur hon ger en bild av hela kursen och dess delar, säger vad som är i centrum i dag, bara nämner en fråga eller lovar att komma tillbaka till den senare.',
 '{講義|こうぎ}で{先生|せんせい}がどのように{話|はな}すかを{学|まな}びます。{講座|こうざ}{全体|ぜんたい}とその{部分|ぶぶん}をどう{示|しめ}すか、{今日|きょう}の{中心|ちゅうしん}は{何|なに}か、ある{問題|もんだい}に{少|すこ}しだけ{触|ふ}れたり、あとで{戻|もど}ると{約束|やくそく}したりする{言|い}い{方|かた}がわかります。',
 'B2',[prev('m.instruktioner-i-uppgifter')],words,reading,conv,E,4867+23)
