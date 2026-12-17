import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from gk import *
fix('s.jordfelsbrytare.1', defSv='Ett skydd i elcentralen som slår av strömmen på en bråkdel av en sekund om ström går åt fel håll, till exempel genom en människa.',
    defJa='{電気|でんき}が{人|ひと}の{体|からだ}などを{通|とお}って{違|ちが}う{方|ほう}へ{流|なが}れたとき、{一瞬|いっしゅん}で{電気|でんき}を{切|き}る{分電盤|ぶんでんばん}の{安全装置|あんぜんそうち}。',
    examples=[{'sv': 'Jordfelsbrytaren löste ut när radion föll ner i handfatet.', 'ja': 'ラジオが{洗面台|せんめんだい}に{落|お}ちたとき、{漏電遮断器|ろうでんしゃだんき}が{落|お}ちました。'},
              {'sv': 'Vi lät en hantverkare sätta in en jordfelsbrytare i det gamla huset.', 'ja': '{古|ふる}い{家|いえ}に、{職人|しょくにん}に{漏電遮断器|ろうでんしゃだんき}を{付|つ}けてもらいました。'}],
    explanation={
    'sv': 'En jordfelsbrytare skyddar människor. Den märker om lite ström försvinner åt fel håll, till exempel genom kroppen ner i golvet, och bryter strömmen direkt. En säkring skyddar i stället trådarna mot för hög ström. På jordfelsbrytaren finns en testknapp som man bör trycka på ett par gånger om året.',
    'ja': '{漏電遮断器|ろうでんしゃだんき}は{人|ひと}を{守|まも}ります。{体|からだ}を{通|とお}って{床|ゆか}へ{流|なが}れるなど、{電気|でんき}が{少|すこ}しでも{違|ちが}う{方|ほう}へ{逃|に}げると、すぐに{電気|でんき}を{切|き}ります。ヒューズ（säkring）は、{大|おお}きすぎる{電流|でんりゅう}から{電線|でんせん}を{守|まも}るものです。{漏電遮断器|ろうでんしゃだんき}にはテストボタンがあり、{年|ねん}に{数回|すうかい}{押|お}してみるとよいとされています。'})
fix('s.lösa-ut.2', explanation={
    'sv': 'Om du kopplar in för många maskiner på en gång eller om ström går åt fel håll, löser säkringen eller jordfelsbrytaren ut och lamporna slocknar. Det är skyddet som fungerar, inte ett fel i sig. Om en gammal propp har gått, säger man i stället att proppen har gått. Att lösa ut en bokstav i matematik är ett helt annat ord med samma form.',
    'ja': '{一度|いちど}にたくさんの{機械|きかい}をつないだり、{漏電|ろうでん}したりすると、ヒューズや{漏電遮断器|ろうでんしゃだんき}が「lösa ut」して{電気|でんき}が{消|き}えます。これは{安全装置|あんぜんそうち}が{働|はたら}いたということで、{故障|こしょう}そのものではありません。{古|ふる}いねじ{込|こ}み{式|しき}のヒューズなら「proppen har gått」と{言|い}います。{数学|すうがく}で{式|しき}をある{文字|もじ}について{解|と}く「lösa ut」は、{形|かたち}が{同|おな}じでもまったく{別|べつ}の{意味|いみ}です。'})
fix('s.lösa-ut.1', defSv='Skriva om en regel med bokstäver, till exempel s = v · t, så att en viss bokstav står ensam på ena sidan.',
    defJa='s = v · tのような{文字|もじ}を{使|つか}った{式|しき}を、ある{文字|もじ}が{片側|かたがわ}に{一|ひと}つだけになるように{書|か}き{直|なお}す。')
fix('s.lösa-ut.3', defSv='Betala för och hämta något som väntar på en, till exempel medicin eller något som man har köpt på nätet.',
    defJa='{薬|くすり}やネットで{買|か}ったものなど、{自分|じぶん}を{待|ま}っているものをお{金|かね}を{払|はら}って{受|う}け{取|と}る。',
    examples=[{'sv': 'Hon löste ut medicinen på vägen hem.', 'ja': '{彼女|かのじょ}は{帰|かえ}り{道|みち}に{薬|くすり}を{受|う}け{取|と}りました。'}])
fix('s.elinstallation.1', defSv='Arbete med de trådar, uttag och knappar för el som sitter fast i ett hus, eller själva trådarna och uttagen.',
    defJa='{家|いえ}に{固定|こてい}された{電線|でんせん}、コンセント、スイッチの{工事|こうじ}。また、その{電線|でんせん}やコンセントそのもの。',
    examples=[{'sv': 'Nya uttag är en elinstallation som man inte får göra själv.', 'ja': '{新|あたら}しいコンセントの{設置|せっち}は、{自分|じぶん}でしてはいけない{電気工事|でんきこうじ}です。'},
              {'sv': 'Elinstallationen i huset är från 1960-talet.', 'ja': 'この{家|いえ}の{電気設備|でんきせつび}は1960{年代|ねんだい}のものです。'}],
    explanation={
    'sv': 'Elinstallation är det som sitter fast i väggar, tak och golv: trådar, uttag, knappar för ljuset och elcentral. I Sverige får man bara göra enkla saker själv, som att byta en säkring. Allt annat ska ett registrerat företag göra. Att koppla in en lampa med stickkontakt räknas inte som elinstallation.',
    'ja': '「elinstallation」は、{壁|かべ}や{天井|てんじょう}、{床|ゆか}に{固定|こてい}されているもの、つまり{電線|でんせん}、コンセント、{照明|しょうめい}のスイッチ、{分電盤|ぶんでんばん}のことです。スウェーデンでは、{自分|じぶん}でしてよいのはヒューズの{交換|こうかん}のような{簡単|かんたん}なことだけです。それ{以外|いがい}は{登録|とうろく}された{会社|かいしゃ}がします。プラグ{付|つ}きのランプをコンセントにつなぐのは{電気工事|でんきこうじ}には{入|はい}りません。'})
fix('s.behörig.1', examples=[
    {'sv': 'Ta alltid hjälp av en behörig hantverkare.', 'ja': 'いつも{資格|しかく}のある{職人|しょくにん}に{頼|たの}んでください。'},
    {'sv': 'Är han behörig att göra det här arbetet?', 'ja': '{彼|かれ}はこの{仕事|しごと}をする{資格|しかく}がありますか。'}],
    explanation={
    'sv': 'Behörig betyder att man har lärt sig ett visst arbete och har lov att göra det. Till exempel får bara en behörig person göra vissa arbeten med el hemma, eftersom det annars kan vara farligt.',
    'ja': '「behörig」は、ある{仕事|しごと}を{学|まな}んでいて、それをする{許可|きょか}があるという{意味|いみ}です。{例|たと}えば{家|いえ}の{電気工事|でんきこうじ}の{一部|いちぶ}は、{危険|きけん}なので{資格|しかく}のある{人|ひと}しかできません。'},
    usageNote={
    'sv': 'En hantverkare kan vara duktig på sitt arbete men ändå inte vara behörig. Behörig säger att personen har rätt utbildning och har lov att göra arbetet.',
    'ja': '{腕|うで}のよい{職人|しょくにん}でも、behörig でないことがあります。behörig は、その{人|ひと}が{必要|ひつよう}な{教育|きょういく}を{受|う}けていて、その{仕事|しごと}をしてよいことを{言|い}います。'})
fix('s.motstånd.1', examples=[
    {'sv': 'Folket gjorde motstånd mot de nya ledarna.', 'ja': '{人々|ひとびと}は{新|あたら}しい{支配者|しはいしゃ}に{抵抗|ていこう}しました。'},
    {'sv': 'Förslaget om nya skatter mötte stort motstånd.', 'ja': '{新|あたら}しい{税金|ぜいきん}の{案|あん}は{強|つよ}い{反対|はんたい}にあいました。'}])
fix('s.motstånd.2', defSv='En liten del i en elektrisk sak som gör det svårare för strömmen att gå.')
fix('s.motstånd.3', defSv='Det som gör en rörelse tyngre, till exempel när det är tungt att cykla eller när det blåser emot.')
fix('s.resistans.1', usageNote={
    'sv': 'Resistans och motstånd betyder samma sak i fysik, men ett motstånd kan också vara en liten del i till exempel en radio.',
    'ja': '{物理|ぶつり}では「resistans」と「motstånd」は{同|おな}じ{意味|いみ}ですが、「motstånd」はラジオなどの{中|なか}の{小|ちい}さな{部品|ぶひん}（{抵抗器|ていこうき}）も{指|さ}します。'})
fix('s.multimeter.1', defSv='En liten mätare som kan mäta spänning, ström och resistans.',
    explanation={
    'sv': 'En multimeter har en vridknapp där man väljer vad man vill mäta, och två sladdar med spetsar som man håller mot det man mäter. Den används av elektriker och av alla som lagar elektriska saker. I Japan kallas den ofta tester. En vanlig mätare, till exempel mätaren för el i huset, mäter bara en sak.',
    'ja': 'マルチメーターには{何|なに}を{測|はか}るかを{選|えら}ぶダイヤルがあり、{先|さき}のとがった{二本|にほん}のコードを{測|はか}りたいところに{当|あ}てます。{電気工事士|でんきこうじし}や、{電気製品|でんきせいひん}を{修理|しゅうり}する{人|ひと}が{使|つか}います。{日本|にほん}ではよく「テスター」と{呼|よ}ばれます。{家|いえ}の{電気|でんき}メーターのような{普通|ふつう}の「mätare」は、{一|ひと}つのものしか{測|はか}りません。'})

reading = ('När strömmen går', [
 'En kväll blir det plötsligt mörkt i Alis lägenhet. Han går ut i hallen och öppnar elcentralen. Säkringarna ser hela ut, men jordfelsbrytaren har löst ut. Den slår av strömmen på en bråkdel av en sekund om ström går åt fel håll, till exempel genom en människa.',
 'Ali slår på jordfelsbrytaren igen, men efter en minut löser den ut en gång till. Han drar ut stickkontakten till en gammal skarvsladd på balkongen, och nu håller strömmen. Felet finns alltså i sladden eller i det som sitter i den.',
 'Nästa dag kommer en elektriker. Hon tar fram en multimeter, en liten mätare som kan mäta spänning, ström och resistans. Resistans är hur svårt det är för strömmen att gå genom något. Mellan de två trådarna i en sladd ska resistansen vara mycket hög, eftersom ström inte ska kunna gå mellan dem. I den gamla skarvsladden är den låg. Sladden har blivit blöt och skadad.',
 'Ali frågar om han själv kan sätta in ett nytt uttag på balkongen. – Nej, det är en elinstallation, säger elektrikern. Den ska göras av en behörig elektriker. Man får göra enkla saker själv, som att byta en säkring.',
 'Till sist berättar hon att ordet motstånd har två betydelser. Det kan betyda samma sak som resistans. Men ett motstånd är också en liten del i till exempel en radio, som gör det svårare för strömmen att gå.'],
 [ch('q1', 'detail', 'Vad har löst ut i Alis elcentral?', ['Jordfelsbrytaren', 'Alla säkringar', 'Multimetern', 'Uttaget'],
     'Säkringarna ser hela ut, men jordfelsbrytaren har löst ut.', 'ヒューズは{大丈夫|だいじょうぶ}そうでしたが、{漏電遮断器|ろうでんしゃだんき}が{落|お}ちていました。'),
  tf('q2', 'detail', 'En multimeter kan bara mäta spänning.', False,
     'Hon tar fram en multimeter, en liten mätare som kan mäta spänning, ström och resistans.', 'マルチメーターは{電圧|でんあつ}、{電流|でんりゅう}、{抵抗|ていこう}を{測|はか}ることができます。'),
  ch('q3', 'usage', 'Vilket ord passar? ”Får jag sätta in uttaget själv?” ”Nej, det måste en … elektriker göra.”', ['behörig', 'strömförande', 'jordad', 'skadad'],
     'Den ska göras av en behörig elektriker.', '{新|あたら}しいコンセントの{設置|せっち}は、{資格|しかく}のある{電気工事士|でんきこうじし}がしなければなりません。'),
  tf('q4', 'inference', 'Strömmen håller när den gamla skarvsladden inte sitter i uttaget.', True,
     'Han drar ut stickkontakten till en gammal skarvsladd på balkongen, och nu håller strömmen.', '{延長|えんちょう}コードのプラグを{抜|ぬ}くと、{電気|でんき}は{消|き}えなくなりました。{原因|げんいん}はコードにあります。'),
  ch('q5', 'inference', 'Vad visar den låga resistansen mellan trådarna?', ['Att sladden är skadad', 'Att sladden är ny', 'Att uttaget är jordat', 'Att säkringen är för stor'],
     'Mellan de två trådarna i en sladd ska resistansen vara mycket hög, eftersom ström inte ska kunna gå mellan dem.', '{二本|にほん}の{線|せん}の{間|あいだ}の{抵抗|ていこう}は{本来|ほんらい}とても{大|おお}きいはずなので、{低|ひく}いのはコードが{傷|いた}んでいるしるしです。')])
conv = ('Ni pratar om el hemma och om vad man får göra själv.',
 ['Vet du var elcentralen sitter där du bor? Hur ser den ut?', 'Har strömmen gått hemma hos dig? Vad hade hänt?',
  'Vad gör man själv och vad ber man en hantverkare om i Japan?', 'Använder du skarvsladdar hemma? Var och till vad?'])
gk(178, 'elsakerhet-hemma', 'Elsäkerhet hemma', '{家庭|かてい}の{電気|でんき}の{安全|あんぜん}',
   'Lär dig förklara hur elen i en bostad skyddar människor, hur man hittar ett fel och vad man får göra själv.',
   '{住|す}まいの{電気|でんき}が{人|ひと}をどのように{守|まも}るか、{故障|こしょう}をどう{見|み}つけるか、そして{自分|じぶん}でしてよいことは{何|なに}かを{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['el', 'säkerhet', 'teknik'],
   factSources=[('I Sverige får man själv göra enkla saker, som att byta en säkring, men nya uttag och annan elinstallation ska göras av ett registrerat elinstallationsföretag.', 'Elsäkerhetsverket (elsakerhetsverket.se), ”Vad får jag göra själv?”', 'årligen')])
