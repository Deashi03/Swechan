import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from gk import *
fix('s.ljudhastighet.1', explanation={
    'sv': 'Ljudhastigheten beror på vad ljudet går igenom. I luft är den ungefär 340 meter per sekund, i vatten ungefär 1 500 och i järn ännu mer. Ljus går mycket fortare än ljud. Därför ser man blixten först och hör ljudet efteråt. Om man räknar sekunderna och delar med tre, vet man ungefär hur många kilometer bort blixten är.',
    'ja': '{音速|おんそく}は、{音|おと}が{何|なに}の{中|なか}を{通|とお}るかによって{変|か}わります。{空気中|くうきちゅう}では{秒速|びょうそく}{約|やく}340メートル、{水中|すいちゅう}では{約|やく}1 500メートル、{鉄|てつ}ではさらに{速|はや}くなります。{光|ひかり}は{音|おと}よりずっと{速|はや}いので、{稲妻|いなずま}が{先|さき}に{見|み}え、{音|おと}はあとで{聞|き}こえます。その{秒数|びょうすう}を{三|さん}で{割|わ}ると、{稲妻|いなずま}までのおよその{距離|きょり}がキロメートルでわかります。'})
fix('s.vakuum.1',
    examples=[{'sv': 'Mellan stjärnorna är det nästan vakuum.', 'ja': '{星|ほし}と{星|ほし}の{間|あいだ}は、ほとんど{真空|しんくう}です。'},
              {'sv': 'Kaffet säljs i vakuum, så det håller länge.', 'ja': 'そのコーヒーは{真空|しんくう}パックで{売|う}られているので、{長持|ながも}ちします。'}],
    explanation={'sv': 'Ett vakuum är ett utrymme där det inte finns någon luft eller något annat ämne. Långt ute mellan stjärnorna är det nästan vakuum. På jorden kan man göra ett vakuum genom att ta bort luften ur en låda med en maskin. Kaffe och kött säljs ofta i vakuum, alltså utan luft runt maten.',
                 'ja': '「vakuum」は、{空気|くうき}もほかの{物質|ぶっしつ}もない{空間|くうかん}のことです。{遠|とお}い{星|ほし}と{星|ほし}の{間|あいだ}は、ほとんど{真空|しんくう}です。{地球|ちきゅう}では、{機械|きかい}で{箱|はこ}から{空気|くうき}を{抜|ぬ}くと{真空|しんくう}をつくれます。コーヒーや{肉|にく}はよく{真空|しんくう}パック、つまり{食品|しょくひん}のまわりに{空気|くうき}がない{状態|じょうたい}で{売|う}られています。'})
fix('s.akustik.1', defSv='Hur ljud låter i ett rum, till exempel om det ekar mycket eller lite.',
    defJa='{部屋|へや}の{中|なか}で{音|おと}がどう{聞|き}こえるか。たとえば、よく{響|ひび}くか、あまり{響|ひび}かないか。',
    examples=[{'sv': 'Teatern har en fantastisk akustik.', 'ja': 'この{劇場|げきじょう}は、{音響|おんきょう}がすばらしいです。'},
              {'sv': 'Klassrummet har dålig akustik, så det är svårt att höra läraren.', 'ja': 'その{教室|きょうしつ}は{音|おと}の{響|ひび}きが{悪|わる}いので、{先生|せんせい}の{声|こえ}が{聞|き}き{取|と}りにくいです。'}])
fix('s.trumhinna.1', explanation={
    'sv': 'Trumhinnan är ett mycket tunt skinn som sitter längst in i hörselgången, mellan den yttre delen av örat och mellanörat. När ljud kommer in rör den sig fram och tillbaka, ungefär som skinnet på en trumma. Det är därför den heter så. Om trumhinnan går sönder, till exempel av ett mycket högt ljud, hör man sämre, men den kan ofta läka av sig själv.',
    'ja': '「trumhinna」は、{外耳|がいじ}と{中耳|ちゅうじ}の{間|あいだ}、{外耳道|がいじどう}のいちばん{奥|おく}にあるとても{薄|うす}い{膜|まく}です。{音|おと}が{入|はい}ってくると、{太鼓|たいこ}の{皮|かわ}のように{前後|ぜんご}に{震|ふる}えます。それでこの{名前|なまえ}がついています。とても{大|おお}きな{音|おと}などで{鼓膜|こまく}が{破|やぶ}れると{聞|き}こえが{悪|わる}くなりますが、{自然|しぜん}に{治|なお}ることも{多|おお}いです。'})
fix('s.tonhöjd.1', examples=[
    {'sv': 'När man spelar på pianot från vänster till höger, blir tonhöjden högre.', 'ja': 'ピアノを{左|ひだり}から{右|みぎ}へ{弾|ひ}いていくと、{音|おと}は{高|たか}くなります。'},
    {'sv': 'Barn har oftast högre tonhöjd på rösten än vuxna.', 'ja': '{子|こ}どもの{声|こえ}は、たいてい{大人|おとな}の{声|こえ}より{高|たか}いです。'}])
reading = ('Från scenen till örat', [
 'Yuki ska på konsert på den nya teatern. På vägen dit blir det åska. Hon ser en blixt och räknar sekunderna tills hon hör åskan. Det tar sex sekunder. Ljudhastigheten i luft är ungefär 340 meter per sekund, så blixten var ungefär två kilometer bort.',
 'På teatern sitter hon bredvid sin kollega Anders, som är fysiklärare. – Allt som spelar på scenen är en ljudkälla, säger han. Pianot och trummorna har delar som svänger och knuffar på luften. Då bildas ljudvågor med förtätningar och förtunningar. I vakuum skulle vi inte höra något, eftersom det inte finns någon luft där.',
 'Teatern har en fin akustik. Väggarna är byggda så att ljudet når alla platser, men utan att det blir ett störande eko. När ljudvågorna når Yukis öra, börjar trumhinnan svänga i samma takt.',
 'Först spelar pianot med hög tonhöjd, sedan en stor trumma med låg. Tonhöjden beror på frekvensen. Mot slutet är musiken så stark att ljudnivån når 100 decibel. – Hur starkt ett ljud är har inget att göra med tonhöjden, säger Anders.',
 'När Yuki kommer hem, är allt tyst. Men hon har fortfarande ljud i öronen. Hon förstår att man ska vara försiktig med höga ljudnivåer, eftersom de kan skada hörseln.'],
 [ch('q1', 'detail', 'Hur långt bort var blixten?', ['Ungefär två kilometer', 'Ungefär sex kilometer', 'Ungefär 340 meter', 'Ungefär en kilometer'],
     'Ljudhastigheten i luft är ungefär 340 meter per sekund, så blixten var ungefär två kilometer bort.', '{音|おと}は6{秒|びょう}で{約|やく}2キロメートル{進|すす}むので、{稲妻|いなずま}は{約|やく}2キロメートル{先|さき}でした。'),
  tf('q2', 'inference', 'Man kan höra ljud i vakuum.', False,
     'I vakuum skulle vi inte höra något, eftersom det inte finns någon luft där.', '{真空|しんくう}には{空気|くうき}がないので、{音|おと}は{伝|つた}わりません。'),
  ch('q3', 'detail', 'Vad händer när ljudvågorna når Yukis öra?', ['Trumhinnan börjar svänga i samma takt', 'Det blir ett eko', 'Ljudnivån blir lägre', 'Tonhöjden ändras'],
     'När ljudvågorna når Yukis öra, börjar trumhinnan svänga i samma takt.', '{音波|おんぱ}が{耳|みみ}に{届|とど}くと、{鼓膜|こまく}が{同|おな}じリズムで{振動|しんどう}し{始|はじ}めます。'),
  ch('q4', 'usage', 'Vilket ord passar? ”Ljudnivån mäts i …”', ['decibel', 'hertz', 'meter', 'kilogram'],
     'Mot slutet är musiken så stark att ljudnivån når 100 decibel.', '{音|おと}の{大|おお}きさの{単位|たんい}は「decibel（デシベル）」です。'),
  tf('q5', 'inference', 'Ett ljud med hög tonhöjd är alltid starkare än ett ljud med låg tonhöjd.', False,
     '– Hur starkt ett ljud är har inget att göra med tonhöjden, säger Anders.', '{音|おと}の{強|つよ}さと{音|おと}の{高|たか}さは{関係|かんけい}がありません。')])
conv = ('Ni pratar om ljud, musik och hörsel.',
 ['Har du räknat sekunderna mellan blixten och åskan? Hur långt bort var den?', 'Vilket rum eller vilken byggnad har den bästa akustiken som du vet?',
  'Hur skyddar du hörseln på en konsert eller på en bullrig plats?', 'Har du hört ett eko i naturen, till exempel i bergen?'])
facts = [
 {'text': 'Ljudhastigheten är ungefär 340 m/s i luft (343 m/s vid 20 °C), ungefär 1 500 m/s i vatten och över 5 000 m/s i stål och järn.', 'source': 'Nationalencyklopedin, uppslaget ”ljudhastighet”', 'checked': '2026-12-02', 'recheck': 'aldrig'},
 {'text': 'Ljudet från åskan går ungefär en kilometer på tre sekunder. Antalet sekunder mellan blixt och knall delat med tre ger ungefär avståndet i kilometer.', 'source': 'SMHI, ”Åska”', 'checked': '2026-12-02', 'recheck': 'aldrig'},
 ('Tonhöjden bestäms av frekvensen och är oberoende av ljudnivån, som mäts i decibel. Långvarig exponering för ljud över 85 dB kan skada hörseln.', 'Nationalencyklopedin, uppslagen ”tonhöjd” och ”decibel”; Arbetsmiljöverket, om buller', 'aldrig'),
]
gk(201, 'ljudets-vag-till-orat', 'Ljudets väg till örat', '{音|おと}が{耳|みみ}に{届|とど}くまで',
   'Lär dig hur ljud uppstår, hur snabbt det rör sig och hur vi hör det, och skillnaden mellan hur högt och hur ljust ett ljud är.',
   '{音|おと}がどのように{生|う}まれ、どれくらいの{速|はや}さで{進|すす}み、どうやって{聞|き}こえるのか、そして{音|おと}の{大|おお}きさと{高|たか}さの{違|ちが}いを{学|まな}びます。',
   'B2', reading, conv, tags=['fysik', 'vågor', 'ljud'], factSources=facts)
