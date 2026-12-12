import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from dsl import *
from addsense import add_sense, set_label, set_sense
TAGS[:]=['universitet','undervisning']

# Senses moved forward to Studiesvenska: rewritten only where the strict vocabulary check stopped them (same meaning).
# Confusable words that the learner does not know yet are linked with synonyms instead of being named in the note (K5).
set_sense('s.kunskap.1',examples=[{'sv':'Kunskap är mer än att bara tycka något.','ja':'{知識|ちしき}は、ただ{何|なに}かをそう{思|おも}うこと{以上|いじょう}のものです。'}],
  explanation={'sv':'Kunskap är det man vet och förstår. Man får kunskap genom att läsa, lyssna och studera. Det man bara tycker, utan goda skäl, är inte kunskap.',
    'ja':'「kunskap（{知識|ちしき}）」は、{知|し}っていて{理解|りかい}していることです。{読|よ}んだり{聞|き}いたり{勉強|べんきょう}したりして{知識|ちしき}を{得|え}ます。{十分|じゅうぶん}な{理由|りゆう}なしにただそう{思|おも}うことは、{知識|ちしき}ではありません。'})
set_sense('s.förmåga.1',usageNote={'sv':'Efter förmåga kommer ofta att och ett verb: förmågan att läsa, förmågan att lyssna.',
  'ja':'「förmåga」の{後|あと}には、よく「att＋{動詞|どうし}」が{来|き}ます：förmågan att läsa（{読|よ}む{力|ちから}）、förmågan att lyssna（{聞|き}く{力|ちから}）。'})
set_sense('s.upplevelse.1',explanation={'sv':'En upplevelse är något man är med om och känner själv: en resa, en konsert eller en stark känsla. Två personer kan ha helt olika upplevelser av samma sak. Verbet är uppleva.',
  'ja':'「upplevelse」は、{自分|じぶん}が{実際|じっさい}に{出会|であ}い、{感|かん}じたことです。{旅行|りょこう}、コンサート、{強|つよ}い{感情|かんじょう}などに{使|つか}います。{同|おな}じことでも、{二人|ふたり}の{体験|たいけん}はまったく{違|ちが}うことがあります。{動詞|どうし}は「uppleva」です。'})
set_sense('s.uppleva.2',usageNote={'sv':'”Jag upplever att …” är ett vanligt och mjukt sätt att beskriva ett problem utan att säga att någon har gjort fel.',
  'ja':'「Jag upplever att …（〜のように{感|かん}じます）」は、だれかが{悪|わる}いと{言|い}わずに{問題|もんだい}を{伝|つた}えるときによく{使|つか}う、やわらかい{言|い}い{方|かた}です。'})
set_sense('s.praktisk.1',examples=[{'sv':'Väskan är liten men praktisk.','ja':'そのかばんは{小|ちい}さいけれど{便利|べんり}です。'}])
set_sense('s.praktisk.2',defSv='Som gäller att göra saker med händerna eller i verkligheten, inte bara att läsa och tänka.')
set_sense('s.förståelse.1',defSv='När man förstår hur någon har det och varför hen gör som hen gör.',defJa='{相手|あいて}の{状況|じょうきょう}や、なぜそうするのかをわかってあげること。')
set_sense('s.förståelse.2',
  examples=[{'sv':'Kursen gav mig en bättre förståelse av svensk historia.','ja':'その{講座|こうざ}で、スウェーデンの{歴史|れきし}をよりよく{理解|りかい}できるようになりました。'},
            {'sv':'Efter lektionen blev hennes förståelse av texten djupare.','ja':'{授業|じゅぎょう}のあと、{彼女|かのじょ}のその{文章|ぶんしょう}への{理解|りかい}は{深|ふか}まりました。'}],
  collocations=['en bättre förståelse av','en djup förståelse','förståelse för hur …'],
  explanation={'sv':'Förståelse är när man förstår hur något fungerar eller hänger ihop, inte bara vad det heter. En kurs kan ge en djupare förståelse av ett ämne. I den andra betydelsen, förståelse för någon, förstår man hur en annan människa känner.',
    'ja':'「förståelse」は、{名前|なまえ}を{知|し}っているだけでなく、ものがどう{働|はたら}き、どうつながっているかがわかることです。{講座|こうざ}によって、あるテーマへの{理解|りかい}が{深|ふか}まることがあります。もう{一|ひと}つの{意味|いみ}の「förståelse för någon」は、ほかの{人|ひと}の{気持|きも}ちがわかることです。'})
set_sense('s.praktik.2',
  examples=[{'sv':'Det är stor skillnad mellan teori och praktik.','ja':'{理論|りろん}と{実践|じっせん}には{大|おお}きな{違|ちが}いがあります。'},
            {'sv':'I praktiken är det svårare än man tror.','ja':'{実際|じっさい}には、{思|おも}っているより{難|むずか}しいです。'}],
  collocations=['teori och praktik','i praktiken','sätta något i praktiken'],
  explanation={'sv':'Praktik är det man gör i verkligheten, och motsatsen är teori. Man säger att något fungerar i teorin men inte i praktiken. I praktiken betyder ofta när man faktiskt gör det. Ordet betyder också en tid då man arbetar för att lära sig ett yrke.',
    'ja':'「praktik」は{実際|じっさい}に{行|おこな}うことで、{反対|はんたい}は「teori（{理論|りろん}）」です。「{理論|りろん}ではうまくいくが、{実際|じっさい}にはうまくいかない」のように{言|い}います。「i praktiken」は、よく「{実際|じっさい}にやってみると」という{意味|いみ}です。{職業|しょくぎょう}を{学|まな}ぶために{働|はたら}く{実習|じっしゅう}{期間|きかん}という{意味|いみ}もあります。'})
set_sense('s.insikt.1',usageNote={'sv':'Den som får en insikt blir medveten om något som hen inte har tänkt på förut.',
  'ja':'「insikt」を{得|え}た{人|ひと}は、それまで{考|かんが}えていなかったことを{意識|いしき}する（medveten）ようになります。'},
  synonyms=[{'senseId':'s.inse.1','relation':'related'},{'senseId':'s.tankeväckande.1','relation':'related'},{'senseId':'s.tankeställare.1','relation':'related'}])

E=[]
from vocfix import link
link('s.praktik.2', 's.praktisk.2', relation='near')  # K5: the picture is declared confusable with praktisk (blind test round 2)

order=['s.kunskap.1','s.förmåga.1','s.erfarenhet.1','s.upplevelse.1','s.uppleva.2','s.praktik.2','s.praktisk.2','s.förståelse.2','s.insikt.1','s.medveten.1']
passive=set()
words=[(k if k.startswith('s.') else 's.'+k.replace(' ','-')+'.1')+('*' if k in passive else '') for k in order]
reading=('Vad har jag lärt mig?',[
 'Efter fem veckor ska Kenji skriva en kort text om vad han har lärt sig på kursen. Karin vill veta både vilka kunskaper han har fått och vilka förmågor som har blivit bättre.',
 'Kenji har lång erfarenhet av att läsa på japanska, men att läsa vetenskapliga texter på svenska var en ny upplevelse. Först upplevde han texterna som mycket svåra. Han förstod orden, men inte vad forskarna ville säga.',
 'Kursen hade både teori och praktik. I en praktisk del av kursen fick studenterna själva göra en liten undersökning. Då fick Kenji en bättre förståelse av vad en metod är.',
 'Men den viktigaste insikten var en annan: man lär sig mycket av att diskutera med andra. I Japan var Kenji ofta tyst på lektionerna. Nu är han medveten om att hans tankar också är viktiga för gruppen.',
 'Karin skriver tillbaka: – Det märks att du har tänkt mycket. Bra jobbat!'],
 [ch('q1','detail','Vad vill Karin veta?',['Vilka kunskaper och förmågor Kenji har fått','Hur många böcker Kenji har läst','Vad Kenji ska göra i sommar','Vilka som var med i hans grupp'],'Karin vill veta både vilka kunskaper han har fått och vilka förmågor som har blivit bättre.','カリンは、ケンジがどんな{知識|ちしき}を{得|え}て、どんな{能力|のうりょく}が{伸|の}びたかを{知|し}りたいと{思|おも}っています。'),
  ch('q2','detail','Vad var en ny upplevelse för Kenji?',['Att läsa vetenskapliga texter på svenska','Att läsa på japanska','Att bo i Uppsala','Att skriva mejl till läraren'],'… men att läsa vetenskapliga texter på svenska var en ny upplevelse.','スウェーデン{語|ご}で{学術的|がくじゅつてき}な{文章|ぶんしょう}を{読|よ}むことが、{新|あたら}しい{体験|たいけん}でした。'),
  ch('q3','cause','Vad gav Kenji en bättre förståelse av vad en metod är?',['Att själv göra en liten undersökning','Att läsa en bok om metoder','En föreläsning av Karin','Att prata med Sara'],'I en praktisk del av kursen fick studenterna själva göra en liten undersökning.','{自分|じぶん}で{小|ちい}さな{調査|ちょうさ}をしたことで、{方法|ほうほう}とは{何|なに}かがよくわかりました。'),
  tf('q4','detail','Kenji förstod genast vad forskarna ville säga.',False,'Han förstod orden, men inte vad forskarna ville säga.','{言葉|ことば}はわかりましたが、{研究者|けんきゅうしゃ}が{言|い}いたいことはわかりませんでした。'),
  tf('q5','inference','Kenji vet nu att det är bra om han säger vad han tänker i gruppen.',True,'Nu är han medveten om att hans tankar också är viktiga för gruppen.','{自分|じぶん}の{考|かんが}えもグループにとって{大切|たいせつ}だと{気|き}づいています。')])
conv=('Ni pratar om vad man lär sig när man studerar.',
 ['Vilken förmåga vill du bli bättre på?','Vad är skillnaden mellan kunskap och erfarenhet?','Har du fått någon viktig insikt när du har studerat?','Lär du dig bäst av teori eller av praktik?'])
module('kunskap-och-formaga','SWC-KUL-07-04-06','{知識|ちしき}と{能力|のうりょく}',
 'Hur man talar och skriver om sitt eget lärande: skillnaden mellan det man vet, det man kan göra och det man har varit med om, hur teori och praktik hänger ihop och hur man beskriver vad man har förstått.',
 '{自分|じぶん}の{学|まな}びについて{話|はな}したり{書|か}いたりする{方法|ほうほう}を{学|まな}びます。{知|し}っていること、できること、{経験|けいけん}したことの{違|ちが}い、{理論|りろん}と{実践|じっせん}のつながり、そして{自分|じぶん}が{理解|りかい}したことの{表|あらわ}し{方|かた}がわかります。',
 'B1',[prev('m.lasa-kurslitteratur')],words,reading,conv,E,4867+27)
