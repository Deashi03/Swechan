import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from dsl import *
from addsense import add_sense, set_label, set_sense
TAGS[:]=['universitet','undervisning']

# Senses moved forward to Studiesvenska: rewritten only where the strict vocabulary check stopped them (same meaning).
# Confusable words that the learner does not know yet are linked with synonyms instead of being named in the note (K5).
set_sense('s.seminarium.1',
  examples=[{'sv':'På seminariet diskuterade vi boken som vi hade läst.','ja':'ゼミでは、{読|よ}んできた{本|ほん}について{話|はな}し{合|あ}いました。'},
            {'sv':'Hon kunde inte vara med på seminariet och fick skriva en text i stället.','ja':'{彼女|かのじょ}はゼミに{出|で}られなかったので、{代|か}わりにレポートを{書|か}かなければなりませんでした。'}],
  explanation={'sv':'På en föreläsning lyssnar man mest, men på ett seminarium ska alla vara med och prata. Man har läst något före och diskuterar det i en grupp på kanske tio till tjugo personer. Ofta måste man vara med på alla seminarier för att klara kursen.',
    'ja':'{講義|こうぎ}ではおもに{聞|き}くだけですが、ゼミでは{全員|ぜんいん}が{話|はな}し{合|あ}いに{参加|さんか}します。{前|まえ}もって{何|なに}かを{読|よ}んでおき、10{人|にん}から20{人|にん}ぐらいのグループで{話|はな}し{合|あ}います。{講座|こうざ}に{合格|ごうかく}するには、すべてのゼミに{出|で}なければならないことがよくあります。'})
set_sense('s.ståndpunkt.1',explanation={'sv':'Ordet är lite formellt och används ofta om viktiga frågor, till exempel på möten. Man kan förklara, ändra eller hålla fast vid sin ståndpunkt. Det man tycker blir en ståndpunkt när man står för det och kan förklara varför.',
  'ja':'{少|すこ}し{改|あらた}まった{言葉|ことば}で、たとえば{会議|かいぎ}など、{大切|たいせつ}な{問題|もんだい}についてよく{使|つか}います。{自分|じぶん}の{立場|たちば}を{説明|せつめい}したり、{変|か}えたり、{守|まも}ったりできます。{自分|じぶん}の{考|かんが}えは、それを{支持|しじ}して{理由|りゆう}を{説明|せつめい}できるとき、{立場|たちば}になります。'},
  synonyms=[{'senseId':'s.anse.1','relation':'related'}])
set_sense('s.instämma.1',usageNote={'sv':'Man kan vara överens utan att säga något, men den som instämmer säger det. Hålla med betyder samma sak men är vardagligare.',
  'ja':'「vara överens（{意見|いけん}が{一致|いっち}している）」は{何|なに}も{言|い}わなくても{成|な}り{立|た}ちますが、「instämma」は{口|くち}に{出|だ}して{言|い}うことです。「hålla med」は{同|おな}じ{意味|いみ}ですが、もっとくだけた{言|い}い{方|かた}です。'},
  synonyms=[{'senseId':'s.medhåll.1','relation':'related'},{'senseId':'s.ha-en-poäng.1','relation':'related'},{'senseId':'s.det-ligger-något-i-det.1','relation':'related'},{'senseId':'s.medge.1','relation':'related'}])
set_sense('s.invända.1',usageNote={'sv':'Säga emot är vardagligare och kan låta mer som ett bråk.',
  'ja':'「säga emot（{言|い}い{返|かえ}す）」はもっとくだけた{言|い}い{方|かた}で、けんかのように{聞|き}こえることもあります。'},
  synonyms=[{'senseId':'s.invändning.1','relation':'related'}])
set_sense('s.motargument.1',explanation={'sv':'En bra text som argumenterar för något tar upp motargument, alltså det som de som inte håller med skulle säga. Sedan svarar man på dem. Det visar att man har tänkt på saken från flera håll, och det gör ens egen tanke starkare.',
  'ja':'よい{論証文|ろんしょうぶん}は、{反論|はんろん}、つまり{賛成|さんせい}しない{人|ひと}が{言|い}いそうなことを{取|と}り{上|あ}げます。そしてそれに{答|こた}えます。いろいろな{方向|ほうこう}から{考|かんが}えたことが{示|しめ}され、{自分|じぶん}の{考|かんが}えがより{強|つよ}くなります。'})
set_sense('s.resonera.1',
  examples=[{'sv':'Eleverna resonerar om varför det blir kallare på vintern.','ja':'{生徒|せいと}たちは、なぜ{冬|ふゆ}は{寒|さむ}くなるのかについて{考|かんが}えを{述|の}べ{合|あ}っています。'},
            {'sv':'Vi resonerade länge med varandra innan vi bestämde oss.','ja':'{私|わたし}たちは{決|き}める{前|まえ}に、{長|なが}い{間|あいだ}{話|はな}し{合|あ}って{考|かんが}えました。'}],
  explanation={'sv':'Att resonera betyder att man tänker högt och steg för steg. Man säger till exempel: om det här stämmer, så måste det andra också stämma. I skolan ska eleverna ofta resonera, alltså inte bara ge ett svar utan också förklara hur de har tänkt. Man resonerar om något eller med någon.',
    'ja':'「resonera」は、{一歩|いっぽ}ずつ{筋道|すじみち}を{立|た}てて{考|かんが}え、それを{言葉|ことば}にすることです。たとえば「これが{正|ただ}しいなら、あれも{正|ただ}しいはずだ」のように{考|かんが}えを{進|すす}めます。{学校|がっこう}では、{答|こた}えだけでなく、どう{考|かんが}えたのかも{説明|せつめい}するように{求|もと}められることがよくあります。「resonera om＋{事柄|ことがら}」「resonera med＋{人|ひと}」の{形|かたち}で{使|つか}います。'})
set_sense('s.reflektera.1',usageNote={'sv':'Reflektera är vanligt i skolan och på jobbet. Man reflekterar ofta efter en kurs eller ett arbete.',
  'ja':'「reflektera」は{学校|がっこう}や{職場|しょくば}でよく{使|つか}います。{講座|こうざ}や{仕事|しごと}のあとに{振|ふ}り{返|かえ}ることがよくあります。'},
  synonyms=[{'senseId':'s.reflektion.1','relation':'related'},{'senseId':'s.eftertanke.1','relation':'related'},{'senseId':'s.eftertänksam.1','relation':'related'},{'senseId':'s.begrunda.1','relation':'near'}])
set_sense('s.inlägg.2',
  examples=[{'sv':'Hon gjorde ett kort inlägg i diskussionen.','ja':'{彼女|かのじょ}は{話|はな}し{合|あ}いで{短|みじか}く{発言|はつげん}しました。'},
            {'sv':'– Tack för ditt inlägg, sa läraren.','ja':'「{発言|はつげん}ありがとう」と{先生|せんせい}は{言|い}いました。'}],
  collocations=['göra ett inlägg','ett kort inlägg','ett inlägg i diskussionen'],
  explanation={'sv':'Ett inlägg är det som en person säger när det är hens tur i en diskussion, till exempel på ett seminarium eller ett möte. Man gör ett inlägg. Ett inlägg på nätet är något annat: en text eller en bild som man lägger ut.',
    'ja':'「inlägg」は、ゼミや{会議|かいぎ}などの{話|はな}し{合|あ}いで、{自分|じぶん}の{番|ばん}のときに{言|い}うことです。「göra ett inlägg（{発言|はつげん}する）」と{言|い}います。ネットの「inlägg」は{別|べつ}の{意味|いみ}で、{載|の}せる{文章|ぶんしょう}や{写真|しゃしん}のことです。'})
set_sense('s.inlägg.3',defSv='En mjuk del som man lägger i skon, så att den blir skönare att gå i.',
  examples=[{'sv':'Jag köpte nya inlägg till mina skor.','ja':'{靴|くつ}{用|よう}の{新|あたら}しい{中敷|なかじ}きを{買|か}いました。'}])

E=[]
order=['s.seminarium.1','s.diskutera.1','s.synpunkt.1','s.ståndpunkt.1','s.instämma.1','s.invända.1','s.motargument.1','s.resonera.1','s.reflektera.1','s.inlägg.2']
passive=set()
words=[(k if k.startswith('s.') else 's.'+k.replace(' ','-')+'.1')+('*' if k in passive else '') for k in order]
reading=('Runt bordet',[
 'På torsdag har Kenji sitt första seminarium. Tio studenter sitter runt ett bord med Karin. Alla har läst samma artikel om unga och sociala medier, och nu ska de diskutera den.',
 'Först vill Karin höra deras synpunkter på artikeln. Ali tycker att texten är bra. Hans ståndpunkt är att sociala medier gör unga mer ensamma. – Jag instämmer, säger en annan student.',
 'Men Sara invänder. – Många unga får nya vänner på nätet, säger hon. Det är ett viktigt motargument, och artikeln tar inte upp det.',
 'Karin vill att de ska resonera i stället för att bara säga vad de tycker. – Om Ali har rätt, vad skulle vi då se hos unga i dag? frågar hon. Alla tänker en stund.',
 'Kenji är tyst länge. Till slut gör han ett kort inlägg: han berättar om sin bror i Japan, som har vänner i hela världen. Efter seminariet ska alla skriva några rader och reflektera över vad de har lärt sig.'],
 [ch('q1','detail','Vad har studenterna gjort före seminariet?',['Läst samma artikel','Skrivit en egen text','Lyssnat på en föreläsning','Pratat med unga på nätet'],'Alla har läst samma artikel om unga och sociala medier, och nu ska de diskutera den.','{全員|ぜんいん}が{同|おな}じ{記事|きじ}を{読|よ}んできました。'),
  ch('q2','detail','Vilken ståndpunkt har Ali?',['Att sociala medier gör unga mer ensamma','Att unga får nya vänner på nätet','Att artikeln är dålig','Att unga ska läsa mer'],'Hans ståndpunkt är att sociala medier gör unga mer ensamma.','アリは、ソーシャルメディアのせいで{若者|わかもの}がより{孤独|こどく}になると{考|かんが}えています。'),
  ch('q3','usage','Vad gör Sara när hon invänder?',['Hon säger något emot det som Ali har sagt','Hon säger att hon tycker som Ali','Hon ställer en fråga till Karin','Hon läser upp artikeln'],'Men Sara invänder. – Många unga får nya vänner på nätet, säger hon.','サラはアリの{意見|いけん}に{反論|はんろん}しています。'),
  tf('q4','detail','Karin vill att studenterna bara säger vad de tycker.',False,'Karin vill att de ska resonera i stället för att bara säga vad de tycker.','カリンは、{意見|いけん}を{言|い}うだけでなく、{筋道|すじみち}を{立|た}てて{考|かんが}えてほしいと{思|おも}っています。'),
  tf('q5','inference','Kenji säger inte så mycket på seminariet.',True,'Kenji är tyst länge. Till slut gör han ett kort inlägg …','ケンジは{長|なが}い{間|あいだ}{黙|だま}っていて、{最後|さいご}に{短|みじか}く{発言|はつげん}するだけです。')])
conv=('Ni pratar om hur det är att vara med på ett seminarium.',
 ['Är det lätt eller svårt för dig att göra ett inlägg i en grupp?','Hur kan man invända mot någon på ett vänligt sätt?','Varför är det bra att tänka på motargument?','Vad brukar du reflektera över efter en lektion?'])
module('seminariet','SWC-KUL-07-04-03','ゼミ',
 'Hur man är med i ett seminarium: hur man säger vad man tycker, håller med eller säger emot, tänker på vad andra kan säga mot ens egen tanke och förklarar hur man har tänkt.',
 'ゼミに{参加|さんか}する{方法|ほうほう}を{学|まな}びます。{自分|じぶん}の{意見|いけん}を{言|い}う、{賛成|さんせい}したり{反論|はんろん}したりする、{自分|じぶん}の{考|かんが}えへの{反論|はんろん}を{予想|よそう}する、そして{考|かんが}えの{筋道|すじみち}を{説明|せつめい}する{言|い}い{方|かた}がわかります。',
 'B2',[prev('m.forelasningens-sprak')],words,reading,conv,E,4867+24)
