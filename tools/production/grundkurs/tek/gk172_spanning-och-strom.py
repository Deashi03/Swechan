import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from gk import *
fix('s.ström.2', examples=[{'sv': 'Det går ingen ström när lampan inte lyser.', 'ja': 'ランプがついていないときは、{電流|でんりゅう}は{流|なが}れていません。'}])
fix('s.spänning.1', examples=[
    {'sv': 'Spänningen i husets el är mycket högre än i ett batteri.', 'ja': '{家|いえ}の{電気|でんき}の{電圧|でんあつ}は、{電池|でんち}よりずっと{高|たか}いです。'},
    {'sv': 'Hög spänning kan vara livsfarlig.', 'ja': '{高|たか}い{電圧|でんあつ}は{命|いのち}にかかわることがあります。'}],
    explanation={
    'sv': 'Spänning beskriver hur hårt ett batteri eller elen i väggen trycker på elektronerna. Man kan jämföra med vatten i en slang: ju högre tryck, desto mer vatten rinner. Hög spänning kan vara farlig. Ordet spänning betyder också att något är spännande, till exempel i en film.',
    'ja': '{電圧|でんあつ}は、{電池|でんち}や{壁|かべ}の{電気|でんき}が{電子|でんし}をどれだけ{強|つよ}く{押|お}すかを{表|あらわ}します。ホースの{中|なか}の{水|みず}にたとえると、{水圧|すいあつ}が{高|たか}いほど{水|みず}がたくさん{流|なが}れます。{高|たか}い{電圧|でんあつ}は{危険|きけん}なことがあります。「spänning」には、{映画|えいが}などの「はらはらする{緊張感|きんちょうかん}」という{意味|いみ}もあります。'})
fix('s.spänning.2', examples=[
    {'sv': 'Filmen var full av spänning.', 'ja': 'その{映画|えいが}ははらはらする{場面|ばめん}でいっぱいでした。'},
    {'sv': 'Spänningen blir större för varje kapitel.', 'ja': '{章|しょう}が{進|すす}むごとに、はらはらする{気持|きも}ちが{高|たか}まっていきます。'}])
fix('s.spänning.3', defSv='Ett läge där människor eller grupper inte litar på varandra och där det snart kan bli bråk.',
    defJa='{人|ひと}や{集団|しゅうだん}が{互|たが}いを{信用|しんよう}せず、すぐにでも{争|あらそ}いが{起|お}こりそうな{状態|じょうたい}。')
fix('s.volt.1', examples=[{'sv': 'I Sverige har elen i väggen 230 volt.', 'ja': 'スウェーデンでは、{家庭|かてい}の{壁|かべ}のコンセントの{電気|でんき}は230ボルトです。'}])
fix('s.ampere.1', defSv='Enhet för elektrisk ström, alltså hur mycket ström som går genom en sladd eller en tråd. Förkortas A.',
    defJa='コードや{線|せん}を{流|なが}れる{電流|でんりゅう}の{大|おお}きさを{表|あらわ}す{単位|たんい}。Aと{略|りゃく}す。',
    examples=[{'sv': 'Strömmen genom lampan är mindre än en ampere.', 'ja': 'ランプを{流|なが}れる{電流|でんりゅう}は1アンペアより{小|ちい}さいです。'}])
fix('s.watt.1', defSv='Enhet för effekt, alltså hur mycket energi en maskin använder eller ger varje sekund. Förkortas W.',
    examples=[{'sv': 'Lampan använder bara 8 watt.', 'ja': 'このランプは8ワットしか{使|つか}いません。'}])
fix('s.jordat-uttag.1', defSv='Ett uttag med två små metallbitar på sidorna, som leder bort strömmen om en maskin får ett fel.',
    explanation={
    'sv': 'Ett jordat uttag känner man igen på de två blanka metallbitarna i kanterna. Om en maskin av metall får ett fel, leder metallbitarna bort strömmen så att man inte får en stöt. Tvättmaskin, kylskåp och mikrovågsugn har stickkontakter med jord och ska sitta i jordade uttag. Ett uttag utan jord saknar metallbitarna och finns ofta i sovrum i äldre hus.',
    'ja': 'アース{付|つ}きコンセントは、{両端|りょうはし}にある{二枚|にまい}の{光|ひか}る{金属|きんぞく}の{板|いた}で{見分|みわ}けられます。{金属|きんぞく}のケースの{機械|きかい}が{故障|こしょう}しても、この{板|いた}が{電気|でんき}を{逃|に}がすので{感電|かんでん}しません。{洗濯機|せんたくき}、{冷蔵庫|れいぞうこ}、{電子|でんし}レンジはアース{付|つ}きのプラグなので、アース{付|つ}きコンセントにつなぎます。アースのないコンセントには{板|いた}がなく、{古|ふる}い{家|いえ}の{寝室|しんしつ}によくあります。'})
fix('s.strömförande.1', examples=[
    {'sv': 'Rör inte sladden – den kan vara strömförande.', 'ja': 'コードに{触|さわ}らないで。{電気|でんき}が{来|き}ているかもしれません。'},
    {'sv': 'Stäng av strömmen först, så att trådarna i väggen inte är strömförande.', 'ja': '{壁|かべ}の{中|なか}の{線|せん}に{電気|でんき}が{来|こ}ないように、まず{電気|でんき}を{切|き}ってください。'}],
    explanation={
    'sv': 'En strömförande tråd har spänning just nu, även om ingen lampa lyser och ingenting låter. Därför kontrollerar den som arbetar med el alltid med en mätare att trådarna inte är strömförande innan arbetet börjar. Ordet står ofta på skyltar och i bruksanvisningar. Motsatsen är strömlös.',
    'ja': '{電気|でんき}が{来|き}ている{線|せん}は、ランプがついていなくても、{音|おと}がしなくても、{今|いま}{電圧|でんあつ}がかかっています。そのため{電気|でんき}の{仕事|しごと}をする{人|ひと}は{作業|さぎょう}の{前|まえ}に{必|かなら}ず{測定器|そくていき}で、{線|せん}に{電気|でんき}が{来|き}ていないことを{確|たし}かめます。この{言葉|ことば}は{標識|ひょうしき}や{説明書|せつめいしょ}によく{出|で}てきます。{反対|はんたい}は「strömlös（{電気|でんき}が{来|き}ていない）」です。'})
fix('s.propp.3', defSv='Vardagligt ord för blodpropp: en klump av blod som stoppar blodet på ett ställe i kroppen.',
    defJa='{体|からだ}のある{場所|ばしょ}で{血|ち}の{流|なが}れを{止|と}める{血|ち}のかたまり（blodpropp）の{話|はな}し{言葉|ことば}。')

reading = ('El i ett vanligt hem', [
 'Elektrisk ström är elektroner som rör sig genom en tråd. För att strömmen ska gå behövs en spänning, något som trycker på elektronerna. Man kan jämföra med vatten i en slang: spänningen är trycket, och strömmen är hur mycket vatten som rinner.',
 'Spänning mäts i volt. Ett vanligt batteri har 1,5 volt, men i ett svenskt hem har uttagen i väggen 230 volt. Det räcker för att ge en livsfarlig stöt. Ström mäts i ampere, och effekt mäts i watt. Effekten säger hur mycket energi en maskin använder varje sekund. Man räknar ut den så här: spänning gånger ström. En ugn på 2 000 watt tar alltså nästan 9 ampere.',
 'Många uttag är jordade. Ett jordat uttag har två blanka metallbitar på sidorna. Om en maskin av metall får ett fel, leder de bort strömmen så att man inte får en stöt. Därför ska till exempel tvättmaskinen sitta i ett jordat uttag.',
 'Varje del av huset har en säkring, ofta på 10 eller 16 ampere. Om för mycket ström går genom trådarna stänger säkringen av strömmen, så att trådarna inte blir för varma och börjar brinna. I äldre hus kallas säkringen ofta för propp. Folk säger att ”proppen har gått”.',
 'Innan man byter en lampa eller rör vid trådarna i väggen ska man stänga av strömmen. En tråd kan vara strömförande även om ingenting lyser.'],
 [ch('q1', 'detail', 'Vilken spänning har uttagen i ett svenskt hem?', ['230 volt', '1,5 volt', '10 volt', '2 000 volt'],
     'Ett vanligt batteri har 1,5 volt, men i ett svenskt hem har uttagen i väggen 230 volt.', 'スウェーデンの{家庭|かてい}のコンセントは230ボルトです。'),
  tf('q2', 'detail', 'Effekt mäts i ampere.', False,
     'Ström mäts i ampere, och effekt mäts i watt.', '{電流|でんりゅう}の{単位|たんい}はアンペアで、{電力|でんりょく}の{単位|たんい}はワットです。'),
  ch('q3', 'usage', 'Vilket ord passar? ”Tråden kan vara … även om lampan inte lyser.”', ['strömförande', 'jordad', 'ampere', 'propp'],
     'En tråd kan vara strömförande även om ingenting lyser.', '{何|なに}も{光|ひか}っていなくても、{線|せん}に{電気|でんき}が{来|き}ていることがあります。'),
  tf('q4', 'inference', 'Om man sätter på en ugn på 2 000 watt och en annan maskin på 2 000 watt på samma säkring på 10 ampere kan säkringen gå.', True,
     'En ugn på 2 000 watt tar alltså nästan 9 ampere.', '2000ワットで{約|やく}9アンペアなので、{二|ふた}つで{約|やく}17アンペアになり、10アンペアのヒューズを{超|こ}えます。'),
  ch('q5', 'inference', 'Varför stänger säkringen av strömmen?', ['Så att trådarna inte blir för varma', 'Så att spänningen blir högre', 'Så att lampan lyser bättre', 'Så att uttaget blir jordat'],
     'Om för mycket ström går genom trådarna stänger säkringen av strömmen, så att trådarna inte blir för varma och börjar brinna.', '{電流|でんりゅう}が{流|なが}れすぎると{線|せん}が{熱|あつ}くなって{燃|も}えるおそれがあるので、ヒューズが{電気|でんき}を{止|と}めます。')])
conv = ('Ni pratar om el och elsäkerhet hemma.',
 ['Vilken spänning har uttagen i Japan? Vet du varför den är annorlunda?', 'Har proppen gått hemma hos dig någon gång? Vad gjorde du då?',
  'Vilka maskiner i ditt hem tror du använder flest watt?', 'Vad skulle du göra om du såg en sladd som var trasig?'])
gk(172, 'spanning-och-strom', 'Spänning och ström', '{電圧|でんあつ}と{電流|でんりゅう}',
   'Lär dig förklara vad spänning, ström och effekt är, hur de mäts och hur elen i ett hem skyddas mot fel.',
   '{電圧|でんあつ}、{電流|でんりゅう}、{電力|でんりょく}とは{何|なに}か、どのように{測|はか}るか、そして{家庭|かてい}の{電気|でんき}が{故障|こしょう}からどう{守|まも}られているかを{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['el', 'fysik', 'teknik'],
   factSources=[('I ett svenskt hem har uttagen i väggen 230 volt, och säkringarna är ofta på 10 eller 16 ampere.', 'Elsäkerhetsverket (elsakerhetsverket.se); SS-EN 60038', 'aldrig')])
