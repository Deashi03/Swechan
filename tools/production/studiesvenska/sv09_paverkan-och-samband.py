import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from dsl import *
from addsense import set_sense
TAGS[:]=['studiesvenska','samband']
# Betydelser som lärs ut först här (kvalitetskontraktet K5–K7 gäller i den här modulen)
# påverka: exempel 2 och förklaringen skrivs om utan lågtyskan, så att de klarar ordförrådskontrollen här
set_sense('s.påverka.1', examples=[{'sv':'Vädret påverkar mitt humör.','ja':'{天気|てんき}は{私|わたし}の{気分|きぶん}に{影響|えいきょう}します。'},
  {'sv':'Svenskan har påverkats mycket av andra språk.','ja':'スウェーデン{語|ご}はほかの{言語|げんご}から{大|おお}きな{影響|えいきょう}を{受|う}けてきました。'}],
  explanation={'sv':'Påverka betyder att man gör skillnad för något eller någon. Ett språk kan påverka ett annat språk, och reklam kan påverka vad vi köper. Svenskan påverkades av engelskan betyder att engelskan påverkade svenskan.',
               'ja':'「påverka」は、{何|なに}かや{誰|だれ}かに{変化|へんか}をもたらすことです。ある{言語|げんご}がほかの{言語|げんご}に{影響|えいきょう}したり、{広告|こうこく}が{私|わたし}たちの{買|か}うものに{影響|えいきょう}したりします。「Svenskan påverkades av engelskan」は「スウェーデン{語|ご}は{英語|えいご}の{影響|えいきょう}を{受|う}けた」という{意味|いみ}です。'})
set_sense('s.förhållande.3', explanation={
  'sv':'Förhållandet mellan två personer eller saker är hur de hänger ihop och hur det fungerar mellan dem. Man säger att man har ett bra förhållande till någon, eller talar om förhållandet mellan två länder.',
  'ja':'「förhållande」は、{二人|ふたり}の{人|ひと}や{二|ふた}つのものがどのようにつながり、その{間|あいだ}がどうなっているかを{表|あらわ}します。「ett bra förhållande till 〜（〜とよい{関係|かんけい}にある）」や「förhållandet mellan två länder（{二国間|にこくかん}の{関係|かんけい}）」のように{言|い}います。'})
set_sense('s.faktor.2', collocations=['en viktig faktor','flera faktorer','en avgörande faktor'],
  examples=[{'sv':'Vädret är en viktig faktor när man planerar en resa.','ja':'{旅行|りょこう}を{計画|けいかく}するとき、{天気|てんき}は{大切|たいせつ}な{要因|よういん}です。'},
            {'sv':'Många faktorer påverkar hur bra man sover.','ja':'どれだけよく{眠|ねむ}れるかには、{多|おお}くの{要因|よういん}が{影響|えいきょう}します。'}],
  explanation={'sv':'En faktor är en av flera saker som tillsammans bestämmer hur något blir. Om man vill förstå varför något händer letar man ofta efter de viktigaste faktorerna, till exempel pris, tid och väder. En orsak gör att något händer, men en faktor är bara en del av förklaringen.',
               'ja':'「faktor」は、{物事|ものごと}がどうなるかを{一緒|いっしょ}に{決|き}めるいくつかのことのうちの{一|ひと}つです。なぜ{何|なに}かが{起|お}こるのかを{知|し}りたいとき、{値段|ねだん}、{時間|じかん}、{天気|てんき}など、もっとも{大事|だいじ}な{要因|よういん}を{探|さが}します。「orsak（{原因|げんいん}）」は{何|なに}かを{起|お}こすものですが、「faktor」は{説明|せつめい}の{一部|いちぶ}にすぎません。'})
set_sense('s.effekt.2', collocations=['ha effekt','ha god effekt','effekten av'],
  examples=[{'sv':'Medicinen hade god effekt.','ja':'その{薬|くすり}はよく{効|き}きました。'},
            {'sv':'Forskarna studerade effekten av mer motion.','ja':'{研究者|けんきゅうしゃ}たちは、{運動|うんどう}を{増|ふ}やすことの{効果|こうか}を{調|しら}べました。'}],
  explanation={'sv':'Effekten av något är det som händer för att man har gjort det, ofta det man ville uppnå: Medicinen hade god effekt. Man frågar om en ny regel har någon effekt. En följd eller en konsekvens kan man inte alltid planera, men en effekt är ofta det man hoppas på.',
               'ja':'「effekt」は、{何|なに}かをしたことで{起|お}こること、とくに{期待|きたい}していた{結果|けっか}です：「Medicinen hade god effekt（{薬|くすり}がよく{効|き}いた）」。{新|あたら}しい{規則|きそく}に{効果|こうか}があるかどうか、のようにも{使|つか}います。「följd」や「konsekvens」はいつも{計画|けいかく}できるとは{限|かぎ}りませんが、「effekt」はたいてい{望|のぞ}んでいた{結果|けっか}です。'})
set_sense('s.koppling.2', collocations=['en koppling mellan','se en koppling','en tydlig koppling'],
  synonyms=[{'senseId':'s.samband.1','relation':'near'}],
  examples=[{'sv':'Forskarna ser en koppling mellan sömn och hälsa.','ja':'{研究者|けんきゅうしゃ}たちは、{睡眠|すいみん}と{健康|けんこう}のあいだに{関連|かんれん}があると{見|み}ています。'},
            {'sv':'Jag förstår inte kopplingen mellan de två frågorna.','ja':'その{二|ふた}つの{質問|しつもん}にどんなつながりがあるのか、わかりません。'}],
  explanation={'sv':'En koppling är att två saker hänger ihop, ofta så att man kan se det eller förklara det: Hon ser en koppling mellan stress och sömn. Koppling och samband betyder nästan samma sak, men samband används mer när den ena saken ändras när den andra ändras.',
               'ja':'「koppling」は、{二|ふた}つのことがつながっていることで、{目|め}で{見|み}たり{説明|せつめい}したりできることが{多|おお}いです：「Hon ser en koppling mellan stress och sömn（{彼女|かのじょ}はストレスと{睡眠|すいみん}に{関連|かんれん}を{見|み}ている）」。「samband」もほぼ{同|おな}じ{意味|いみ}ですが、{一方|いっぽう}が{変|か}わるともう{一方|いっぽう}も{変|か}わる、という{関係|かんけい}によく{使|つか}います。'})
E=[
v('koppla','1 kopplar kopplade kopplat koppla pp=kopplad','A2',
  s('つなぐ、{接続|せつぞく}する','Sätta ihop två saker så att de sitter ihop, eller så att ström eller vatten kan gå mellan dem.','{二|ふた}つのものをつないで、くっつけたり、{電気|でんき}や{水|みず}が{流|なが}れるようにしたりする。',
    'Hon kopplade datorn till skärmen.','{彼女|かのじょ}はパソコンをモニターにつなぎました。',
    lab='sätta ihop',frame='Hon|datorn',order=1),
  s('（〜と）{結|むす}びつける、{関連|かんれん}づける','Se eller visa att en sak hänger ihop med en annan.','あることがほかのことと{関係|かんけい}があると{考|かんが}えたり、{示|しめ}したりする。',
    'Forskarna kopplar sjukdomen till dålig luft.','{研究者|けんきゅうしゃ}たちは、その{病気|びょうき}を{汚|よご}れた{空気|くうき}と{結|むす}びつけています。',
    ex2=('Kan du koppla det här till det vi läste förra veckan?','これを{先週|せんしゅう}{読|よ}んだことと{関連|かんれん}づけられますか。'),
    coll=['koppla något till något','koppla ihop','vara kopplad till'],
    syn=[('s.koppling.2','related')],
    expl=('Man kopplar en sak till en annan när man ser att de hänger ihop och säger det: Hon kopplar sin trötthet till för lite sömn. På ett seminarium ber läraren ofta studenterna att koppla texten till sina egna erfarenheter. Påverka betyder att en sak ändrar en annan, men koppla betyder bara att man visar att de hänger ihop.',
          '{二|ふた}つのことがつながっていると{気|き}づき、それを{言|い}うとき、「koppla 〜 till 〜（〜を〜と{結|むす}びつける）」を{使|つか}います：「Hon kopplar sin trötthet till för lite sömn（{彼女|かのじょ}は{疲|つか}れを{睡眠不足|すいみんぶそく}と{結|むす}びつけている）」。ゼミでは、{先生|せんせい}がよく{学生|がくせい}に、テキストを{自分|じぶん}の{経験|けいけん}と{結|むす}びつけるように{言|い}います。「påverka」は{一方|いっぽう}がもう{一方|いっぽう}を{変|か}えることですが、「koppla」はつながりがあると{示|しめ}すだけです。'),
    lab='se ett samband',frame='Hon|tröttheten till stressen',lv='B2',order=2),
  inv=('SO',1)),
]
words=['s.påverka.1','s.samband.1','s.faktor.2','s.effekt.2','s.avgörande.1','s.bidra.1','s.förhållande.3','s.koppling.2','s.koppla.2','s.prägla.1']
reading=('Vad påverkar hur man lär sig ett språk?',
 ['På ett seminarium läser gruppen en artikel om hur vuxna lär sig nya språk. Läraren Karin börjar med en fråga: – Vilka faktorer påverkar hur snabbt man lär sig?',
  'Ali tror att åldern är avgörande, eftersom barn ofta lär sig snabbare än vuxna. Men artikeln visar att sambandet inte är så enkelt. Hur mycket man använder språket varje dag har större effekt än hur gammal man är.',
  'Kenji berättar om sitt eget liv. Han bor med två svenska studenter, och det har bidragit mycket till hans svenska. – Jag ser en tydlig koppling mellan hur mycket jag pratar och hur mycket jag lär mig, säger han.',
  'Sara tar upp en annan sak: förhållandet mellan läraren och eleverna. Om eleverna känner sig trygga vågar de prata mer. Hon kopplar det till sin egen skoltid. En snäll lärare som lyssnade präglade hela hennes bild av språk.',
  'Till nästa gång ska alla skriva en kort text. – Räkna inte bara upp faktorer, säger Karin. Förklara också hur de hänger ihop.'],
 [ch('q1','detail','Vad handlar artikeln om?',['Hur vuxna lär sig nya språk','Hur barn lär sig att läsa','Hur man blir lärare','Hur man skriver en bra text'],'På ett seminarium läser gruppen en artikel om hur vuxna lär sig nya språk.','ゼミでは、{大人|おとな}がどのように{新|あたら}しい{言語|げんご}を{学|まな}ぶかについての{論文|ろんぶん}を{読|よ}みます。'),
  ch('q2','detail','Vad har enligt artikeln störst effekt?',['Hur mycket man använder språket varje dag','Hur gammal man är','Hur många böcker man har','Var man bor'],'Hur mycket man använder språket varje dag har större effekt än hur gammal man är.','{年齢|ねんれい}よりも、{毎日|まいにち}どれだけその{言語|げんご}を{使|つか}うかのほうが{大|おお}きな{効果|こうか}があります。'),
  ch('q3','cause','Varför har Kenjis svenska blivit bättre?',['Han bor med två svenska studenter','Han har en snäll lärare','Han läser många artiklar','Han lärde sig svenska som barn'],'Han bor med två svenska studenter, och det har bidragit mycket till hans svenska.','スウェーデン{人|じん}の{学生|がくせい}{二人|ふたり}と{住|す}んでいることが、{彼|かれ}のスウェーデン{語|ご}に{大|おお}きく{役立|やくだ}っています。'),
  tf('q4','usage','När Sara kopplar något till sin skoltid, säger hon att det hänger ihop med det hon själv har varit med om.',True,'Hon kopplar det till sin egen skoltid.','「koppla till」は「〜と{結|むす}びつける」という{意味|いみ}です。サラは、それを{自分|じぶん}の{学校時代|がっこうじだい}と{結|むす}びつけています。'),
  tf('q5','inference','Karin vill att studenterna bara skriver en lista med faktorer.',False,'– Räkna inte bara upp faktorer, säger Karin. Förklara också hur de hänger ihop.','カリンは、{要因|よういん}を{並|なら}べるだけでなく、それらがどうつながっているかも{説明|せつめい}するように{言|い}っています。')])
conv=('Ni pratar om vad som påverkar hur man lär sig.',
 ['Vilka faktorer har varit avgörande när du har lärt dig svenska?','Vem eller vad har präglat ditt sätt att studera?','Ser du något samband mellan hur du mår och hur bra du studerar?','Hur kan du bidra till att ett seminarium blir bra?'])
module('paverkan-och-samband','SWC-KUL-07-02-02','{影響|えいきょう}と{関係|かんけい}',
 'Du lär dig att beskriva hur saker påverkar varandra och hänger ihop, så att du kan diskutera orsaker och faktorer i en artikel eller på ett seminarium.',
 '{物事|ものごと}がどのように{影響|えいきょう}し{合|あ}い、つながっているかを{説明|せつめい}する{言葉|ことば}を{学|まな}びます。{論文|ろんぶん}を{読|よ}んだり、ゼミで{原因|げんいん}や{要因|よういん}について{話|はな}し{合|あ}ったりできるようになります。',
 'B1',[prev('m.orsak-och-foljd')],words,reading,conv,E,4867+9)
