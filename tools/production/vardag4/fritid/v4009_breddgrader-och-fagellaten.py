import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v4 import *
fix('s.longitud.1', explanation={
    'sv': 'Longituden går från 0 grader vid nollmeridianen till 180 grader på andra sidan jorden. Platser öster om nollmeridianen har östlig longitud och platser väster om den har västlig longitud. Om man vet longituden och hur långt norr eller söder om ekvatorn en plats ligger, vet man exakt var den ligger. Ett vanligare ord i vardagen är längdgrad.',
    'ja': '{経度|けいど}は{本初子午線|ほんしょしごせん}の0{度|ど}から、{地球|ちきゅう}の{反対側|はんたいがわ}の180{度|ど}まであります。{本初子午線|ほんしょしごせん}より{東|ひがし}は「östlig longitud（{東経|とうけい}）」、{西|にし}は「västlig longitud（{西経|せいけい}）」です。ある{場所|ばしょ}の{経度|けいど}と、{赤道|せきどう}からどれだけ{北|きた}か{南|みなみ}かがわかれば、その{場所|ばしょ}が{正確|せいかく}にどこにあるかがわかります。ふだんの{会話|かいわ}では「längdgrad」という{言葉|ことば}もよく{使|つか}われます。'})
fix('s.vändkrets.1', explanation={
    'sv': 'Det finns två vändkretsar. De ligger ungefär 23,4 grader norr och söder om ekvatorn. Den norra heter Kräftans vändkrets och den södra Stenbockens vändkrets. Mellan vändkretsarna ligger de tropiska delarna av jorden. Bara där kan solen stå rakt ovanför oss.',
    'ja': '{回帰線|かいきせん}は{二本|にほん}あり、{赤道|せきどう}の{北|きた}と{南|みなみ}、{約|やく}23.4{度|ど}のところにあります。{北|きた}のものは「Kräftans vändkrets（{北回帰線|きたかいきせん}）」、{南|みなみ}のものは「Stenbockens vändkrets（{南回帰線|みなみかいきせん}）」と{言|い}います。{二|ふた}つの{回帰線|かいきせん}の{間|あいだ}が{地球|ちきゅう}の{熱帯|ねったい}の{地域|ちいき}です。{太陽|たいよう}が{真上|まうえ}に{来|く}るのはこの{地域|ちいき}だけです。'})
fix('s.breddgrad.1',
    defSv='Hur långt norr eller söder om ekvatorn en plats ligger, mätt i grader. Också en tänkt linje runt jorden där alla platser ligger lika långt från ekvatorn.',
    defJa='ある{場所|ばしょ}が{赤道|せきどう}からどれだけ{北|きた}または{南|みなみ}にあるかを、{度|ど}で{表|あらわ}したもの。また、{赤道|せきどう}から{同|おな}じ{距離|きょり}にある{場所|ばしょ}を{結|むす}んだ、{地球|ちきゅう}を{一周|いっしゅう}する{想像上|そうぞうじょう}の{線|せん}。',
    explanation={
    'sv': 'Breddgraden visar hur långt norr eller söder om ekvatorn en plats ligger. Man kan säga att en stad ligger på 60 grader nordlig bredd, eller på den 60:e breddgraden. Ordet används också om själva linjen: breddgraderna går runt jorden åt samma håll som ekvatorn.',
    'ja': '「breddgrad」は、ある{場所|ばしょ}が{赤道|せきどう}からどれだけ{北|きた}か{南|みなみ}かを{表|あらわ}します。「60 grader nordlig bredd（{北緯|ほくい}60{度|ど}）」や「den 60:e breddgraden（{北緯|ほくい}60{度線|どせん}）」のように{言|い}います。{線|せん}そのもの、つまり{赤道|せきどう}と{平行|へいこう}に{地球|ちきゅう}を{回|まわ}る{緯線|いせん}の{意味|いみ}でも{使|つか}います。'},
    synonyms=[{'senseId': 's.latitud.1', 'relation': 'near'}])
fix('s.kraxa.1',
    defSv='Om vissa stora svarta eller grå fåglar: låta med ett hårt och fult ljud.',
    defJa='カラスのような{大|おお}きな{黒|くろ}や{灰色|はいいろ}の{鳥|とり}について：{硬|かた}くてきれいではない{声|こえ}で{鳴|な}く。',
    examples=[{'sv': 'De svarta fåglarna kraxade i träden.', 'ja': '{黒|くろ}い{鳥|とり}たちが{木|き}の{上|うえ}でカーカー{鳴|な}いていました。'}],
    frame={'subject': 'Fågeln'})
reading = ('En helg i skärgården', [
 'Kenji är på besök hos sin vän Johan i Stockholms skärgård. Johan är lantmätare och arbetar med att mäta mark och göra kartor. På helgerna seglar han gärna.',
 'På lördag morgon går de ner till båten. På bryggan kuttrar några duvor, och i vassen snattrar änderna. Johan tar fram ett sjökort och visar Kenji var de ska segla.',
 '– Till sjöss mäter man avstånd i sjömil, säger han. En sjömil är 1 852 meter. Ön där vi ska sova ligger ungefär tolv sjömil härifrån. Han pekar på linjerna på kortet. – Här ser du breddgraderna och längdgraderna. Vi är strax norr om den 59:e breddgraden.',
 'Kenji tänker på Japan. Tokyo ligger på ungefär 140 grader östlig longitud, och nästan hela Japan ligger norr om den norra vändkretsen. – Men ändå är det mycket varmare hemma på sommaren, säger han och skrattar.',
 'På kvällen lägger de till vid ön. Uppe i de höga träden kraxar stora svarta fåglar. Sent på natten, när allt är tyst, hör Kenji en uggla som hoar i skogen. Det låter nästan som ett ord.'],
 [ch('q1', 'detail', 'Vad arbetar Johan med?', ['Han mäter mark och gör kartor.', 'Han säljer båtar.', 'Han arbetar med fåglar.', 'Han är lärare i Japan.'],
     'Johan är lantmätare och arbetar med att mäta mark och göra kartor.', 'ヨハンは{測量士|そくりょうし}で、{土地|とち}を{測|はか}って{地図|ちず}を{作|つく}る{仕事|しごと}をしています。'),
  tf('q2', 'detail', 'Ön ligger ungefär tolv kilometer från bryggan.', False,
     'Ön där vi ska sova ligger ungefär tolv sjömil härifrån.', '{距離|きょり}は12キロではなく、12{海里|かいり}（{約|やく}22キロ）です。'),
  ch('q3', 'usage', 'Vilket ljud gör änderna i vassen?', ['De snattrar.', 'De hoar.', 'De kuttrar.', 'De kraxar.'],
     'På bryggan kuttrar några duvor, och i vassen snattrar änderna.', 'カモの{鳴|な}き{声|ごえ}は「snattra」です。「kuttra」はハト、「hoa」はフクロウ、「kraxa」はカラスなどに{使|つか}います。'),
  tf('q4', 'inference', 'Kenji tycker att det är varmare i Japan än i Sverige på sommaren.', True,
     '– Men ändå är det mycket varmare hemma på sommaren, säger han och skrattar.', 'ケンジは「それでも{日本|にほん}の{夏|なつ}のほうがずっと{暑|あつ}い」と{言|い}っています。'),
  ch('q5', 'inference', 'När hör Kenji ugglan?', ['När det är tyst sent på natten', 'På morgonen vid bryggan', 'När de seglar', 'När Johan visar sjökortet'],
     'Sent på natten, när allt är tyst, hör Kenji en uggla som hoar i skogen.', '{夜遅|よるおそ}く、{静|しず}かになってから、フクロウの{声|こえ}が{聞|き}こえます。')])
conv = ('Ni pratar om kartor, resor till sjöss och om fåglar.',
 ['Har du seglat eller åkt båt i en skärgård?', 'På vilken breddgrad ligger staden där du kommer ifrån, ungefär?',
  'Vilka fåglar hör man där du bor? Hur låter de?', 'Vad heter fåglarnas läten på japanska?'])
v4(9, 'breddgrader-och-fagellaten', 'Breddgrader och fågelläten', '{緯度|いど}と{鳥|とり}の{鳴|な}き{声|ごえ}',
   'Lär dig förstå hur man beskriver var en plats ligger och hur långt det är till sjöss, och vad fåglarnas olika ljud heter.',
   '{場所|ばしょ}の{位置|いち}や{海|うみ}での{距離|きょり}の{言|い}い{方|かた}と、{鳥|とり}のいろいろな{鳴|な}き{声|ごえ}の{名前|なまえ}がわかるようになります。',
   'B2', reading, conv, tags=['vardag', 'fritid', 'natur'])
