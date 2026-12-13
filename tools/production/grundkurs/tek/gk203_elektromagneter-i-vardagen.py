import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from gk import *
fix('s.elektromagnet.1', explanation={
    'sv': 'En elektromagnet kan man slå på och stänga av. Ju större strömmen är och ju fler varv tråden har, desto starkare blir magneten. Elektromagneter finns i högtalare, i motorer och i maskiner som lyfter gammalt järn.',
    'ja': '{電磁石|でんじしゃく}は、オンとオフを{切|き}り{替|か}えることができます。{電流|でんりゅう}が{大|おお}きいほど、また{巻|ま}き{数|すう}が{多|おお}いほど、{磁石|じしゃく}は{強|つよ}くなります。{電磁石|でんじしゃく}はスピーカーやモーター、{古|ふる}い{鉄|てつ}を{持|も}ち{上|あ}げる{機械|きかい}などに{使|つか}われています。'})
fix('s.relä.1', defSv='En brytare som styrs av en elektromagnet: en liten ström i en spole slår på eller av en större ström.',
    examples=[{'sv': 'Reläet klickar när tvättmaskinen börjar.', 'ja': '{洗濯機|せんたくき}が{動|うご}き{出|だ}すとき、リレーがカチッと{鳴|な}ります。'},
              {'sv': 'I äldre bilar hör man reläet klicka när blinkersen är på.', 'ja': '{古|ふる}い{車|くるま}では、ウインカーを{出|だ}すとリレーがカチカチ{鳴|な}るのが{聞|き}こえます。'}],
    explanation={
    'sv': 'Ett relä gör att en svag signal kan slå på en stark maskin. När ström går genom spolen drar elektromagneten till sig en liten arm av metall, och kontakterna sluts, så att det klickar. Reläer finns i bilar, tvättmaskiner och elcentraler. En vanlig brytare slår man på med handen, men ett relä slås till av ström.',
    'ja': 'リレーを{使|つか}うと、{弱|よわ}い{信号|しんごう}で{強|つよ}い{機械|きかい}を{動|うご}かすことができます。コイルに{電流|でんりゅう}が{流|なが}れると{電磁石|でんじしゃく}が{小|ちい}さな{金属|きんぞく}のアームを{引|ひ}きつけ、カチッという{音|おと}とともに{接点|せってん}がつながります。リレーは{車|くるま}、{洗濯機|せんたくき}、{分電盤|ぶんでんばん}などに{入|はい}っています。{普通|ふつう}のスイッチは{手|て}で{入|い}れますが、リレーは{電流|でんりゅう}で{入|はい}ります。'})
fix('s.lyftmagnet.1', defSv='En stor elektromagnet på en kran som lyfter tunga saker av järn, till exempel gamla bilar.',
    defJa='クレーンにつけて、{古|ふる}い{車|くるま}など{重|おも}い{鉄|てつ}の{物|もの}を{持|も}ち{上|あ}げる{大|おお}きな{電磁石|でんじしゃく}。',
    examples=[{'sv': 'Lyftmagneten släpper järnet när strömmen bryts.', 'ja': '{電気|でんき}が{切|き}れると、リフティングマグネットは{鉄|てつ}を{落|お}とします。'},
              {'sv': 'I hamnen flyttar man tunga delar av järn med lyftmagneter.', 'ja': '{港|みなと}では、リフティングマグネットで{重|おも}い{鉄|てつ}の{部品|ぶひん}を{運|はこ}びます。'}],
    explanation={
    'sv': 'Där man tar hand om gamla bilar och annat järn hänger ofta en stor, rund lyftmagnet i en kran. När föraren slår på strömmen fastnar järnet på magneten, och när strömmen bryts faller det av. Det fungerar bara med järn, inte med aluminium eller plast. En lyftmagnet är alltså en elektromagnet i jättestorlek.',
    'ja': '{古|ふる}い{車|くるま}などの{鉄|てつ}くずを{扱|あつか}う{場所|ばしょ}では、{大|おお}きくて{丸|まる}いリフティングマグネットがクレーンに{下|さ}がっています。{運転手|うんてんしゅ}が{電気|でんき}を{入|い}れると{鉄|てつ}が{磁石|じしゃく}にくっつき、{電気|でんき}を{切|き}ると{落|お}ちます。{鉄|てつ}にしか{効|き}かず、アルミニウムやプラスチックはくっつきません。つまり、リフティングマグネットは{巨大|きょだい}な{電磁石|でんじしゃく}です。'})
fix('s.metalldetektor.1', defSv='En maskin som piper när det finns metall under marken.')
fix('s.hörslinga.1', defSv='En lång tråd runt ett rum som skickar ljud utan sladd till hörapparater med hjälp av ett magnetfält.',
    defJa='{部屋|へや}のまわりに{張|は}られた{長|なが}い{線|せん}で、{磁場|じば}を{使|つか}って{音|おと}を{補聴器|ほちょうき}に{無線|むせん}で{送|おく}るしくみ。',
    examples=[{'sv': 'Kyrkan har hörslinga, så Ingrid hör prästen bra.', 'ja': '{教会|きょうかい}には{磁気|じき}ループがあるので、イングリッドには{牧師|ぼくし}の{声|こえ}がよく{聞|き}こえます。'},
              {'sv': 'Fråga i kassan om det finns hörslinga på teatern.', 'ja': '{劇場|げきじょう}に{磁気|じき}ループがあるかどうか、{受付|うけつけ}で{聞|き}いてください。'}],
    explanation={
    'sv': 'En hörslinga är en lång tråd som ligger runt rummet, ofta i golvet. Ljudet från mikrofonen blir ett magnetfält som ändras hela tiden, och en liten spole i hörapparaten tar emot det. Då hör personen ljudet direkt i örat, utan buller från rummet. En skylt med ett öra visar att det finns hörslinga.',
    'ja': '{磁気|じき}ループは、{部屋|へや}のまわり、{多|おお}くは{床|ゆか}に{敷|し}かれた{長|なが}い{線|せん}です。マイクの{音|おと}が{絶|た}えず{変|か}わる{磁場|じば}になり、{補聴器|ほちょうき}の{中|なか}の{小|ちい}さなコイルがそれを{受|う}け{取|と}ります。すると{部屋|へや}の{雑音|ざつおん}なしに、{音|おと}が{直接|ちょくせつ}{耳|みみ}に{届|とど}きます。{耳|みみ}の{絵|え}のある{表示|ひょうじ}は、{磁気|じき}ループがあることを{示|しめ}しています。'})
fix('s.induktion.2', explanation={
    'sv': 'Induktion upptäcktes på 1800-talet. När en magnet rör sig inne i en spole, eller när en spole rör sig nära en magnet, ändras magnetfältet och det börjar gå en ström. Nästan all el i världen görs med induktion, när stora spolar och magneter snurrar i förhållande till varandra.',
    'ja': '{電磁誘導|でんじゆうどう}は１９{世紀|せいき}に{発見|はっけん}されました。コイルの{中|なか}で{磁石|じしゃく}を{動|うご}かしたり、{磁石|じしゃく}の{近|ちか}くでコイルを{動|うご}かしたりすると、{磁場|じば}が{変化|へんか}して{電流|でんりゅう}が{流|なが}れ{始|はじ}めます。{世界|せかい}の{電気|でんき}のほとんどは、{大|おお}きなコイルと{磁石|じしゃく}を{互|たが}いに{回転|かいてん}させる{電磁誘導|でんじゆうどう}で{作|つく}られています。'})

reading = ('Magneter som går på ström', [
 'När det går ström genom en tråd bildas ett magnetfält runt tråden. Om man lindar tråden i många varv runt en bit järn får man en elektromagnet. Den är bara magnetisk när strömmen är på. Därför kan man slå på och stänga av den, och det gör den användbar.',
 'Många dörrar har ett magnetlås. En elektromagnet håller dörren stängd. När man håller sin tagg mot låset bryts strömmen en kort stund, och dörren går att öppna. En lyftmagnet fungerar på samma sätt, fast i jättestorlek: kranen lyfter gamla bilar så länge strömmen är på och släpper dem när strömmen bryts.',
 'I ett relä styr en liten ström en större ström. Strömmen i en spole drar till sig en liten arm av metall, och då sluts kontakterna. Det är därför det klickar i en tvättmaskin när den börjar.',
 'Det fungerar också åt andra hållet. Om magnetfältet runt en spole ändras, börjar det gå en ström i spolen. Det kallas induktion. Vid trådlös laddning finns det en spole både i plattan och i mobilen. En hörslinga i en kyrka eller på en teater skickar ljud till en liten spole i hörapparaten. Och en metalldetektor märker metall under marken med hjälp av ett magnetfält som ändras hela tiden.'],
 [ch('q1', 'detail', 'När är en elektromagnet magnetisk?', ['När strömmen är på', 'Alltid', 'När den är kall', 'När den saknar järn'],
     'Den är bara magnetisk när strömmen är på.', '{電磁石|でんじしゃく}は、{電流|でんりゅう}が{流|なが}れているときだけ{磁石|じしゃく}になります。'),
  tf('q2', 'detail', 'Lyftmagneten släpper bilarna när strömmen slås på.', False,
     'En lyftmagnet fungerar på samma sätt, fast i jättestorlek: kranen lyfter gamla bilar så länge strömmen är på och släpper dem när strömmen bryts.', 'リフティングマグネットは、{電気|でんき}が{切|き}れたときに{車|くるま}を{離|はな}します。'),
  ch('q3', 'usage', 'Vilket ord passar? ”Jag hör hur reläet … när tvättmaskinen börjar.”', ['klickar', 'glöder', 'flimrar', 'lindar'],
     'Det är därför det klickar i en tvättmaskin när den börjar.', 'リレーの{接点|せってん}がつながるとき、カチッと{鳴|な}ります。'),
  tf('q4', 'inference', 'Om strömmen till ett magnetlås bryts kan dörren öppnas.', True,
     'När man håller sin tagg mot låset bryts strömmen en kort stund, och dörren går att öppna.', '{電磁|でんじ}ロックは{電気|でんき}の{力|ちから}で{閉|し}まっているので、{電気|でんき}が{切|き}れると{開|ひら}けられます。'),
  ch('q5', 'inference', 'Vad har trådlös laddning och en hörslinga gemensamt?', ['Båda använder induktion', 'Båda behöver en lyftmagnet', 'Båda har ett magnetlås', 'Båda fungerar utan magnetfält'],
     'Vid trådlös laddning finns det en spole både i plattan och i mobilen.', 'ワイヤレス{充電|じゅうでん}も{磁気|じき}ループも、{磁場|じば}の{変化|へんか}でコイルに{電流|でんりゅう}を{生|う}む{電磁誘導|でんじゆうどう}を{使|つか}っています。')])
conv = ('Ni pratar om magneter och teknik som ni använder varje dag.',
 ['Har din port eller ditt jobb ett magnetlås? Hur öppnar du det?', 'Använder du trådlös laddning? Vad tycker du om den?',
  'Har du sett en hörslinga eller en skylt med ett öra? Var?', 'Skulle du vilja leta efter gamla saker med en metalldetektor? Var?'])
gk(203, 'elektromagneter-i-vardagen', 'Elektromagneter i vardagen', '{身|み}の{回|まわ}りの{電磁石|でんじしゃく}',
   'Lär dig förklara hur en magnet kan styras med ström, och hur samma idé finns i lås, kranar och laddning utan sladd.',
   '{電流|でんりゅう}で{磁石|じしゃく}を{制御|せいぎょ}するしくみと、その{考|かんが}え{方|かた}が{鍵|かぎ}やクレーン、ワイヤレス{充電|じゅうでん}にどう{使|つか}われているかを{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['el', 'fysik', 'teknik'])
