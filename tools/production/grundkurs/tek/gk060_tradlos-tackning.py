import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from gk import *
fix('s.flaskhals.1',
    examples=[{'sv': 'Den smala bron blev en flaskhals.', 'ja': '{狭|せま}い{橋|はし}がボトルネックになりました。'},
              {'sv': 'Hamnen var för liten och blev en flaskhals för hela handeln.', 'ja': '{港|みなと}が{小|ちい}さすぎて、{貿易|ぼうえき}{全体|ぜんたい}のボトルネックになりました。'}],
    explanation={'sv': 'En flaskhals är egentligen den smala delen högst upp på en flaska. Om man häller ut vatten går det långsamt, eftersom allt måste passera genom den smala halsen. På samma sätt kallar man en smal bro, en liten hamn eller en enda väg för en flaskhals, när all trafik fastnar där.',
                 'ja': '「flaskhals」は、もともと{瓶|びん}のいちばん{上|うえ}の{細|ほそ}い{部分|ぶぶん}です。{水|みず}を{注|そそ}ぐと、すべてが{細|ほそ}い{首|くび}を{通|とお}らなければならないので、ゆっくりしか{出|で}ません。{同|おな}じように、{交通|こうつう}がすべてそこで{止|と}まってしまう{狭|せま}い{橋|はし}、{小|ちい}さな{港|みなと}、{一本|いっぽん}しかない{道|みち}などを「flaskhals」と{呼|よ}びます。'})
fix('s.räckvidd.3', defSv='Hur långt signalen når från en router eller något annat som skickar trådlöst.',
    defJa='ルーターなど、{無線|むせん}で{送|おく}るものの{電波|でんぱ}が、どのくらい{遠|とお}くまで{届|とど}くか。',
    explanation={'sv': 'Om wifit fungerar i vardagsrummet men inte i sovrummet längst bort, når routerns räckvidd inte ända dit. Väggar och golv gör räckvidden kortare, och en extra router kan göra den längre. Räckvidd handlar om hur långt en signal når, inte om hur bra den är på just en plats.',
                 'ja': 'Wi-Fiが{居間|いま}では{使|つか}えるのに、いちばん{奥|おく}の{寝室|しんしつ}では{使|つか}えないなら、ルーターの{電波|でんぱ}がそこまで{届|とど}いていないのです。{壁|かべ}や{床|ゆか}があると{届|とど}く{距離|きょり}は{短|みじか}くなり、ルーターをもう{一台|いちだい}{置|お}くと{長|なが}くなります。「räckvidd」は{電波|でんぱ}がどこまで{届|とど}くかのことで、ある{場所|ばしょ}での{電波|でんぱ}の{良|よ}さのことではありません。'})
fix('s.räckvidd.1', defSv='Hur långt en bil som går på el kan köra innan den behöver mer el.',
    defJa='{電気|でんき}で{走|はし}る{車|くるま}が、{電気|でんき}がなくなるまでにどのくらい{走|はし}れるか。')
fix('s.räckvidd.2', defSv='Hur många personer som ser något på nätet, till exempel en film eller en bild.',
    defJa='{動画|どうが}や{画像|がぞう}など、ネット{上|じょう}のものを{何人|なんにん}が{見|み}るか。')
fix('s.radiovåg.1', defSv='En våg som vi inte kan se eller höra, och som används för radio, tv och mobiler.',
    defJa='{目|め}に{見|み}えず{耳|みみ}にも{聞|き}こえない{波|なみ}で、ラジオ、テレビ、{携帯電話|けいたいでんわ}に{使|つか}われるもの。',
    examples=[{'sv': 'Mobilen skickar och tar emot radiovågor.', 'ja': '{携帯電話|けいたいでんわ}は{電波|でんぱ}を{送|おく}ったり{受|う}け{取|と}ったりします。'},
              {'sv': 'Radiovågorna från sändaren når långt ut på landet.', 'ja': '{送信所|そうしんじょ}からの{電波|でんぱ}は、{田舎|いなか}の{遠|とお}くまで{届|とど}きます。'}],
    explanation={'sv': 'Radiovågor är samma sorts vågor som ljus, men mycket längre. De kan vara från några centimeter till många kilometer långa. Med radiovågor skickar man ljud, bild och information genom luften, till exempel till radio, tv och mobiler. Radiovågor går också genom väggar, men inte lika bra genom berg och metall.',
                 'ja': '「radiovåg（{電波|でんぱ}）」は{光|ひかり}と{同|おな}じ{種類|しゅるい}の{波|なみ}ですが、{波長|はちょう}がずっと{長|なが}く、{数|すう}センチメートルから{何|なん}キロメートルにもなります。{電波|でんぱ}を{使|つか}って、ラジオ、テレビ、{携帯電話|けいたいでんわ}などに{音|おと}や{画像|がぞう}、{情報|じょうほう}を{空気|くうき}{中|ちゅう}に{送|おく}ります。{電波|でんぱ}は{壁|かべ}も{通|とお}りますが、{山|やま}や{金属|きんぞく}はあまり{通|とお}りません。'})
fix('s.förstärkare.1', defSv='Något som tar emot en svag signal och skickar den vidare starkare, till exempel för wifi.',
    defJa='{弱|よわ}い{信号|しんごう}を{受|う}け{取|と}って、{強|つよ}くして{送|おく}り{出|だ}すもの。たとえばWi-Fiに{使|つか}う。')
fix('s.förstärkare.2', defSv='En sak som gör musik och ljud starkare.', defJa='{音楽|おんがく}や{音|おと}を{大|おお}きくするもの。')
fix('s.störning.2', defSv='Något som gör signalen från en router eller en mobil sämre, till exempel en mikrovågsugn som skickar ut radiovågor.',
    defJa='ルーターやスマホの{信号|しんごう}を{弱|よわ}くするもの。たとえば{電波|でんぱ}を{出|だ}す{電子|でんし}レンジ。',
    explanation={'sv': 'Om wifit blir sämre varje gång någon värmer mat i mikrovågsugnen, är det en störning: ugnen skickar ut radiovågor som blandar sig med signalen. Grannarnas nätverk kan också ge störningar, och man kan ofta minska dem genom att flytta routern. Ett hinder är något annat, till exempel en tjock vägg som står i vägen.',
                 'ja': 'だれかが{電子|でんし}レンジで{食|た}べ{物|もの}を{温|あたた}めるたびにWi-Fiが{悪|わる}くなるなら、それは「störning（{干渉|かんしょう}）」です。レンジが{出|だ}す{電波|でんぱ}が{信号|しんごう}に{混|ま}ざるのです。{近所|きんじょ}のネットワークも{干渉|かんしょう}の{原因|げんいん}になり、ルーターを{動|うご}かすと{減|へ}らせることがよくあります。「hinder（{障害物|しょうがいぶつ}）」は{別|べつ}のもので、たとえば{行|い}く{手|て}をふさぐ{厚|あつ}い{壁|かべ}のことです。'})
fix('s.störning.1', examples=[{'sv': 'Grannarna klagade på störningar varje natt.', 'ja': '{近所|きんじょ}の{人|ひと}たちは、{毎晩|まいばん}の{騒音|そうおん}について{苦情|くじょう}を{言|い}いました。'},
                              {'sv': 'Om störningarna fortsätter, måste familjen kanske flytta.', 'ja': '{騒音|そうおん}が{続|つづ}くと、その{家族|かぞく}は{引|ひ}っ{越|こ}さなければならないかもしれません。'}])
fix('s.täckning.2', explanation={
    'sv': 'Om du står i källaren och samtalet bryts, eller om mobilen visar att du inte kan ringa ute i skogen, då har du ingen täckning. I städerna är täckningen oftast bra, men ute på landet och under marken kan den vara dålig. Räckvidd handlar om hur långt en router eller mast når; täckning handlar om att signalen finns just där du är.',
    'ja': '{地下室|ちかしつ}で{通話|つうわ}が{切|き}れたり、{森|もり}の{中|なか}でスマホが{電話|でんわ}をかけられないと{表示|ひょうじ}したりしたら、それは「ingen täckning（{圏外|けんがい}）」です。{町|まち}ではたいてい{電波|でんぱ}が{良|よ}いですが、{田舎|いなか}や{地下|ちか}では{悪|わる}いことがあります。「räckvidd」はルーターや{基地局|きちきょく}の{電波|でんぱ}がどこまで{届|とど}くかで、「täckning」はあなたがいるその{場所|ばしょ}に{電波|でんぱ}があるかどうかです。'})
fix('s.streck.2', defSv='De små strecken på mobilen som visar hur bra kontakt man har med nätet.',
    defJa='ネットにどのくらいよくつながっているかを{示|しめ}す、スマホの{小|ちい}さな{棒|ぼう}。')

reading = ('Var når signalen?', [
 'Mobiler och routrar skickar information med radiovågor. Radiovågor är samma sorts vågor som ljus, men vi kan inte se dem. De går genom luften och även genom väggar. Men varje vägg och varje golv gör signalen lite svagare. Allt som står i vägen för signalen är ett hinder.',
 'Hur långt signalen når kallas räckvidd. En vanlig router räcker ofta för en lägenhet, men inte alltid för ett stort hus med tjocka väggar. Därför är det viktigt var man placerar routern. Den bör stå högt och mitt i bostaden, inte i ett skåp. Om det ändå inte räcker kan man sätta en förstärkare längre bort. Den tar emot den svaga signalen och skickar den vidare starkare.',
 'Ibland är problemet en störning. Andra saker som skickar ut radiovågor kan blanda sig med signalen, till exempel en mikrovågsugn eller grannarnas nätverk. Då blir wifi sämre fast inget står i vägen.',
 'För mobilen talar man om täckning. Man har täckning när signalen från en mobilmast når fram till mobilen. På mobilen visar små streck hur bra täckningen är. I städerna är täckningen oftast bra, men ute på landet och under marken kan den vara dålig.',
 'Även när signalen är stark kan något annat göra internet långsamt. Den del av vägen som är långsammast kallas en flaskhals. Om routern är ny men uppkopplingen till huset är långsam, är det uppkopplingen som är flaskhalsen.'],
 [ch('q1', 'detail', 'Var bör man placera routern, enligt texten?', ['Högt och mitt i bostaden', 'I ett skåp', 'Nära mikrovågsugnen', 'Längst bort i ett hörn'],
     'Den bör stå högt och mitt i bostaden, inte i ett skåp.', 'ルーターは{家|いえ}の{真|ま}ん{中|なか}の{高|たか}いところに{置|お}くのがよく、{戸棚|とだな}の{中|なか}はよくありません。'),
  tf('q2', 'detail', 'Radiovågor kan gå genom väggar.', True,
     'De går genom luften och även genom väggar.', '{電波|でんぱ}は{空気|くうき}{中|ちゅう}だけでなく、{壁|かべ}も{通|とお}ります。'),
  ch('q3', 'usage', 'Vilket ord passar? ”Jag har bara ett … på mobilen, så täckningen är dålig.”', ['streck', 'hinder', 'mobilmast', 'flaskhals'],
     'På mobilen visar små streck hur bra täckningen är.', 'スマホのアンテナ{表示|ひょうじ}（streck）の{数|かず}で{電波|でんぱ}の{強|つよ}さがわかります。'),
  tf('q4', 'inference', 'Wifi kan bli sämre även om ingen vägg står i vägen.', True,
     'Då blir wifi sämre fast inget står i vägen.', 'ほかの{機械|きかい}の{電波|でんぱ}による{干渉|かんしょう}があると、{障害物|しょうがいぶつ}がなくてもWi-Fiが{悪|わる}くなります。'),
  ch('q5', 'inference', 'En familj har en ny router, men internet är ändå långsamt. Vad kan vara flaskhalsen?', ['Uppkopplingen till huset', 'Strecken på mobilen', 'Mobilmasten i staden', 'Radiovågornas färg'],
     'Om routern är ny men uppkopplingen till huset är långsam, är det uppkopplingen som är flaskhalsen.', 'ルーターが{新|あたら}しくても、{家|いえ}までの{回線|かいせん}が{遅|おそ}ければ、そこがボトルネックです。')])
conv = ('Ni pratar om var wifi och mobil fungerar bra eller dåligt där ni bor och reser.',
 ['Var hemma hos dig är wifi sämst? Vad tror du att det beror på?', 'Var har du haft dålig täckning, i Sverige eller i Japan?',
  'Var står routern hemma hos dig? Skulle du kunna placera den bättre?', 'Vad är en flaskhals i din vardag, till exempel på väg till skolan eller jobbet?'])
gk(60, 'tradlos-tackning', 'Trådlös täckning', '{無線|むせん}の{電波|でんぱ}が{届|とど}く{範囲|はんい}',
   'Lär dig förklara hur långt en trådlös signal når, vad som gör den svagare och hur man kan förbättra wifi och mobiltäckning.',
   '{無線|むせん}の{信号|しんごう}がどこまで{届|とど}くか、{何|なに}が{信号|しんごう}を{弱|よわ}くするか、そしてWi-Fiや{携帯|けいたい}の{電波|でんぱ}をどう{良|よ}くできるかを{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['internet', 'nätverk', 'mobil'])
