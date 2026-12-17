import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v2 import *

SCALE_SV = ' Orden går från svagt till starkt: hängig och loj (lite trött, utan lust), trötthet och dödstrött (mycket trött efter en lång dag), kraftlös och orkeslös (utan kraft och ork, ofta en tid), slutkörd och utmattad (helt slut efter lång tid). Den som är utmattad länge kan behöva vård. Svaghet är när kroppen saknar kraft, och gå på knäna säger man när man knappt kan orka med det man måste göra.'
SCALE_JA = 'これらの{言葉|ことば}を{弱|よわ}いものから{強|つよ}いものへ{並|なら}べると、hängig と loj（{少|すこ}し{疲|つか}れて、やる{気|き}がない）、trötthet と dödstrött（{長|なが}い{一日|いちにち}のあとでとても{疲|つか}れている）、kraftlös と orkeslös（しばらく{力|ちから}や{気力|きりょく}がない）、slutkörd と utmattad（{長|なが}い{間|あいだ}がんばって、すっかり{疲|つか}れ{果|は}てた）となります。utmattad の{状態|じょうたい}が{長|なが}く{続|つづ}くと、{治療|ちりょう}が{必要|ひつよう}になることもあります。svaghet は{体|からだ}に{力|ちから}がないこと、gå på knäna は、しなければならないことにほとんど{耐|た}えられない（orka med）ときに{使|つか}います。'

def note(sid, sv, ja):
    syn = {'synonyms': [{'senseId': 's.utmattning.1', 'relation': 'near'}]}
    fix(sid, **syn, usageNote={'sv': sv + SCALE_SV, 'ja': ja + SCALE_JA})

note('s.slutkörd.1', 'Slutkörd är starkare än dödstrött.', '「slutkörd」は「dödstrött」より{強|つよ}い{言葉|ことば}です。')
note('s.hängig.1', 'Hängig handlar om att man kanske håller på att bli sjuk.', '「hängig」は、{病気|びょうき}になりかけているかもしれないときに{使|つか}います。')
note('s.loj.1', 'Loj handlar mest om att man rör sig långsamt och saknar lust.', '「loj」は{主|おも}に、{動|うご}きがのろく、やる{気|き}がないことを{言|い}います。')
note('s.orkeslös.1', 'Orkeslös betyder att orken är slut.', '「orkeslös」は、{気力|きりょく}（ork）がなくなったことです。')
note('s.utmattad.1', 'Utmattad är lite mer formellt än slutkörd och används ofta efter lång stress.',
     '「utmattad」は「slutkörd」より{少|すこ}し{改|あらた}まった{言葉|ことば}で、{長|なが}いストレスのあとによく{使|つか}います。')
fix('s.slutkörd.1', explanation={'sv': 'Slutkörd betyder att man har använt upp alla sina krafter, ungefär som en bil som har kört tills bensinen är slut. Man blir slutkörd efter en lång och jobbig period, till exempel många prov, mycket jobb eller för lite tid att sova. Ordet är vardagligt och starkare än bara trött.',
 'ja': '「slutkörd」は、ガソリンがなくなるまで{走|はし}った{車|くるま}のように、{力|ちから}を{全部|ぜんぶ}{使|つか}い{果|は}たした{状態|じょうたい}です。{試験|しけん}が{続|つづ}いたり、{仕事|しごと}が{多|おお}かったり、{寝|ね}る{時間|じかん}が{少|すく}なかったりと、{長|なが}く{大変|たいへん}な{時期|じき}のあとに{使|つか}います。くだけた{言葉|ことば}で、ただの「trött（{疲|つか}れた）」より{強|つよ}い{意味|いみ}です。'})
fix('s.utmattad.1', examples=[{'sv': 'Alla var utmattade efter loppet.', 'ja': 'レースのあと、みんな{疲労困憊|ひろうこんぱい}していました。'},
 {'sv': 'Efter tre nätter utan att sova var de utmattade.', 'ja': '3{晩|ばん}{眠|ねむ}らなかったあと、{彼|かれ}らは{疲労困憊|ひろうこんぱい}していました。'}],
 explanation={'sv': 'Utmattad betyder mycket mer än trött. Man har ingen kraft kvar alls, i kroppen eller i huvudet. Man kan vara utmattad efter ett maraton, men också efter att ha varit stressad länge. Då kan det ta lång tid att få tillbaka orken, och det räcker inte att sova en natt.',
 'ja': '「utmattad」は「trött（{疲|つか}れた）」よりずっと{強|つよ}い{意味|いみ}です。{体|からだ}にも{頭|あたま}にも、もう{力|ちから}がまったく{残|のこ}っていません。マラソンのあとにも、{長|なが}くストレスを{抱|かか}えたあとにもなります。{後者|こうしゃ}の{場合|ばあい}、{気力|きりょく}が{戻|もど}るまで{長|なが}くかかり、ひと{晩|ばん}{眠|ねむ}るだけでは{足|た}りません。'})

reading = ('Alltid trött', [
 'Sara går i nian. Hela hösten har hon känt en stark trötthet. Varje kväll säger hon att hon är dödstrött.',
 'Först tror hon att hon bara är hängig och håller på att bli förkyld. Men förkylningen kommer aldrig. Hon är loj och har ingen ork att träffa sina vänner.',
 '– Jag orkar med skolan, men inte träningen längre, säger hon till mamma. Benen känns kraftlösa när jag springer.',
 'Mamma tar henne till läkaren. Sara berättar att hon är orkeslös och har en svaghet i hela kroppen. Läkaren säger att det kan vara järnbrist, och att det är vanligt hos unga tjejer.',
 'Mamma själv är också slutkörd. Hon jobbar på ett sjukhus där personalen går på knäna. Hennes kollega har varit hemma i flera månader för att hon blev utmattad. – Jag får inte bli lika utmattad, säger mamma.',
 'Sara får järntabletter och äter mer bönor och kött. Efter några veckor har hon fått tillbaka orken och kan träna igen.'],
 [ch('q1', 'detail', 'Vad tror Sara först?', ['Att hon håller på att bli förkyld', 'Att hon har järnbrist', 'Att hon är utmattad', 'Att hon har feber'],
     'Först tror hon att hon bara är hängig och håller på att bli förkyld.', '{最初|さいしょ}は、ただだるくて{風邪|かぜ}をひきかけていると{思|おも}いました。'),
  ch('q2', 'detail', 'Vad orkar Sara inte med längre?', ['Träningen', 'Skolan', 'Maten', 'Sina vänner på telefon'],
     '– Jag orkar med skolan, men inte träningen längre, säger hon till mamma.', '{学校|がっこう}はこなせますが、トレーニングはもう{無理|むり}です。'),
  tf('q3', 'detail', 'Läkaren säger att järnbrist är ovanligt hos unga tjejer.', False,
     'Läkaren säger att det kan vara järnbrist, och att det är vanligt hos unga tjejer.', '{若|わか}い{女|おんな}の{子|こ}にはよくあると{言|い}っています。'),
  ch('q4', 'usage', 'Vad betyder det att personalen går på knäna?', ['De är så trötta att de knappt orkar med jobbet', 'De har ont i knäna', 'De sitter på golvet', 'De har semester'],
     'Hon jobbar på ett sjukhus där personalen går på knäna.', '「gå på knäna」は、{疲|つか}れすぎて{仕事|しごと}をほとんどこなせない{状態|じょうたい}を{表|あらわ}します。'),
  tf('q5', 'inference', 'Järntabletterna hjälper Sara.', True,
     'Efter några veckor har hon fått tillbaka orken och kan träna igen.', '{数週間|すうしゅうかん}{後|ご}には{元気|げんき}が{戻|もど}り、またトレーニングができるようになりました。'),
 ])
conv = ('Ni pratar om trötthet och om vad man kan göra när man inte orkar.',
 ['När känner du dig mest trött under året?', 'Vad gör du när du känner dig hängig?',
  'Vilka jobb tror du gör folk slutkörda?', 'Hur tar man hand om sig själv efter en stressig period?'])
v2(144, 'trotthet-och-svaghet', 'Trötthet och svaghet', '{疲|つか}れと{脱力感|だつりょくかん}',
   'Lär dig beskriva hur trött eller svag du känner dig, från lite hängig till helt utmattad, till exempel hos läkaren.',
   '{少|すこ}しだるい{状態|じょうたい}からすっかり{疲|つか}れ{果|は}てた{状態|じょうたい}まで、どのくらい{疲|つか}れているか、{力|ちから}が{入|はい}らないかを、{例|たと}えば{医者|いしゃ}に{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['hälsa', 'kroppen', 'trötthet'],
   factSources=[('Järnbrist är vanligt hos dem som har mens och kan göra att man blir trött och orkeslös. Den behandlas med järntabletter och mat med mycket järn.', '1177.se: Järnbrist och blodbrist', 'aldrig')])
