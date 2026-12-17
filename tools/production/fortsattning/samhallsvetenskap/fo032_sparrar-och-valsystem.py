import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fo import *
fix('s.ersättare.1', explanation={
    'sv': 'En ersättare hoppar in när någon som har fått en plats är sjuk, är ledig för att ta hand om ett litet barn eller slutar. Ersättarna kommer från samma parti och står på samma lista. Ordet används också på arbetsplatser och i föreningar.',
    'ja': '「ersättare」は、{選|えら}ばれた{人|ひと}が{病気|びょうき}や{育児休業|いくじきゅうぎょう}、{辞職|じしょく}などでいないとき、{代|か}わりに{入|はい}る{人|ひと}です。{同|おな}じ{党|とう}の{同|おな}じ{名簿|めいぼ}から{出|で}ます。{職場|しょくば}や{協会|きょうかい}でも{使|つか}う{言葉|ことば}です。'})
fix('s.spärr.3', defSv='Något i en dator, en app eller ett system som gör att man inte kan göra vissa saker.',
    defJa='コンピューターやアプリ、システムの{中|なか}で、ある{操作|そうさ}ができないようにする{仕組|しく}み。',
    examples=[{'sv': 'Appen har spärrar mot farliga frågor.', 'ja': 'そのアプリには、{危険|きけん}な{質問|しつもん}を{防|ふせ}ぐ{制限|せいげん}があります。'},
              {'sv': 'Banken satte en spärr på kortet efter de konstiga köpen.', 'ja': 'おかしな{買|か}い{物|もの}があったあと、{銀行|ぎんこう}はカードを{止|と}めました。'}])
reading = ('Hur röster blir platser', [
 'Ett valsystem är de regler som bestämmer hur rösterna blir till mandat. Sverige har ett proportionellt valsystem. Det betyder att ett parti som får 20 procent av rösterna också ska få ungefär 20 procent av platserna. Även små partier kan alltså få plats i riksdagen.',
 'I andra länder, till exempel Storbritannien, har man majoritetsval i enmansvalkretsar. I varje valkrets finns det bara en plats, och den kandidat som får flest röster vinner den. De andra rösterna i valkretsen ger inga platser alls. Därför blir det ofta färre och större partier i sådana länder.',
 'I Sverige fördelas först 310 valkretsmandat mellan partierna i varje valkrets. Men då blir mandatfördelningen i hela landet inte alltid helt rättvis. Därför finns det också 39 utjämningsmandat. De går till partier som har fått för få mandat jämfört med sina röster i hela landet.',
 'Sverige har också en spärr. Ett parti måste få minst fyra procent av rösterna i hela landet för att få mandat i riksdagen, eller minst tolv procent i en valkrets. Spärren finns för att det inte ska bli alltför många små partier. Före varje val talar man därför mycket om partier som ligger nära fyra procent.',
 'De personer som blir invalda har sitt uppdrag i fyra år. Men en politiker kan bli sjuk eller sluta. Då tar en ersättare från samma parti platsen. På så sätt har partiet alltid lika många personer i riksdagen.'],
 [ch('q1', 'detail', 'Hur många utjämningsmandat finns det i riksdagen?', ['39', '310', '349', '4'],
     'Därför finns det också 39 utjämningsmandat.', 'スウェーデン{議会|ぎかい}には39の{調整議席|ちょうせいぎせき}があります。'),
  tf('q2', 'detail', 'I en enmansvalkrets kan flera kandidater vinna en plats.', False,
     'I varje valkrets finns det bara en plats, och den kandidat som får flest röster vinner den.', '{小選挙区|しょうせんきょく}には{議席|ぎせき}が{一|ひと}つしかなく、{最|もっと}も{多|おお}く{票|ひょう}を{得|え}た{一人|ひとり}だけが{当選|とうせん}します。'),
  ch('q3', 'usage', 'Vilket ord passar? Partiet fick bara tre procent och hamnade under …', ['spärren', 'mandatfördelningen', 'valsystemet', 'ersättaren'],
     'Ett parti måste få minst fyra procent av rösterna i hela landet för att få mandat i riksdagen, eller minst tolv procent i en valkrets.', '4パーセントに{届|とど}かない{党|とう}は「hamnar under spärren（{阻止条項|そしじょうこう}の{基準|きじゅん}を{下回|したまわ}る）」と{言|い}います。'),
  tf('q4', 'inference', 'Ett litet parti har lättare att få platser i Sverige än i Storbritannien.', True,
     'Även små partier kan alltså få plats i riksdagen.', 'スウェーデンは{比例代表制|ひれいだいひょうせい}なので、{小選挙区|しょうせんきょく}のイギリスより{小|ちい}さな{党|とう}も{議席|ぎせき}を{得|え}やすいです。'),
  ch('q5', 'inference', 'Vad händer när en invald politiker slutar?', ['En ersättare från samma parti tar platsen', 'Det blir ett nytt val', 'Partiet förlorar platsen', 'Ett annat parti får platsen'],
     'Då tar en ersättare från samma parti platsen.', '{同|おな}じ{党|とう}の{代理|だいり}の{人|ひと}がその{席|せき}を{引|ひ}き{継|つ}ぐので、{党|とう}の{議席|ぎせき}の{数|かず}は{変|か}わりません。')])
conv = ('Ni jämför valsystemet i Sverige med valsystemet i Japan.',
 ['Japan har både enmansvalkretsar och proportionella val. Hur fungerar det?', 'Vilka fördelar och nackdelar har en spärr på fyra procent?',
  'Vilket valsystem tycker du är mest rättvist? Varför?', 'Skulle du rösta på ett litet parti som ligger nära spärren?'])
fo(32, 'sparrar-och-valsystem', 'Spärrar och valsystem', '{阻止条項|そしじょうこう}と{選挙制度|せんきょせいど}',
   'Lär dig jämföra olika valsystem och förklara hur rösterna i Sverige blir platser i riksdagen.',
   'さまざまな{選挙制度|せんきょせいど}を{比|くら}べ、スウェーデンで{票|ひょう}がどのように{議会|ぎかい}の{議席|ぎせき}になるかを{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['samhälle', 'val'])
