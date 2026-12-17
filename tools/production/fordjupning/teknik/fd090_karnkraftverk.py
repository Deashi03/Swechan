import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
fix('s.kärnreaktor.1', defSv='Den del av ett kärnkraftverk där atomkärnor delas och värme bildas.',
 explanation={'sv': 'I en kärnreaktor delas atomkärnor under kontroll. Värmen från kärnreaktorn kokar vatten, och ångan driver en turbin som gör el. Man kan styra kedjereaktionen med stavar som tar upp neutroner. Kärnkärnreaktorn har tjocka väggar av stål och betong runt sig, så att strålningen inte kommer ut.',
  'ja': '{原子炉|げんしろ}の{中|なか}では、{原子核|げんしかく}の{分裂|ぶんれつ}が{制御|せいぎょ}された{状態|じょうたい}で{起|お}こります。{原子炉|げんしろ}の{熱|ねつ}で{水|みず}を{沸|わ}かし、その{蒸気|じょうき}でタービンを{回|まわ}して{発電|はつでん}します。{連鎖反応|れんさはんのう}は、{中性子|ちゅうせいし}を{吸収|きゅうしゅう}する{棒|ぼう}で{調整|ちょうせい}できます。{放射線|ほうしゃせん}が{外|そと}に{出|で}ないように、{原子炉|げんしろ}のまわりは{鋼鉄|こうてつ}とコンクリートの{厚|あつ}い{壁|かべ}で{囲|かこ}まれています。'})
fix('s.kärnbränsle.1', explanation={
 'sv': 'Kärnbränsle ser inte ut som vanligt bränsle. Det är små hårda bitar av uran som ligger i långa rör i kärnreaktorn. Bränslet brinner inte, utan värmen kommer från att atomkärnor delas. Efter några år är bränslet använt, men det är fortfarande mycket farligt.',
 'ja': '{核燃料|かくねんりょう}は、ふつうの{燃料|ねんりょう}とは{見|み}た{目|め}が{違|ちが}います。{原子炉|げんしろ}の{中|なか}の{長|なが}い{管|くだ}に{入|はい}った、ウランの{小|ちい}さな{硬|かた}いかたまりです。{燃料|ねんりょう}は{燃|も}えるのではなく、{原子核|げんしかく}が{分裂|ぶんれつ}することで{熱|ねつ}が{出|で}ます。{数年|すうねん}で{燃料|ねんりょう}は{使|つか}い{終|お}わりますが、それでもとても{危険|きけん}です。'})
fix('s.kontrollrum.1', defSv='Ett rum med skärmar och datorer, där man styr och följer en stor maskin, till exempel ett kraftverk.')
fix('s.kärnavfall.1', defSv='Använt bränsle och annat farligt, radioaktivt material från kärnkraftverk, som man inte kan använda längre.')
fix('s.slutförvar.1', examples=[
 {'sv': 'Slutförvaret byggs ungefär 500 meter ner i berget.', 'ja': '{最終処分場|さいしゅうしょぶんじょう}は、{岩盤|がんばん}の{約|やく}500メートルの{深|ふか}さにつくられます。'},
 {'sv': 'I slutförvaret ska kärnavfallet ligga i kapslar av koppar.', 'ja': '{最終処分場|さいしゅうしょぶんじょう}では、{核廃棄物|かくはいきぶつ}は{銅|どう}の{容器|ようき}に{入|い}れて{置|お}かれます。'}],
 explanation={'sv': 'Ett slutförvar är en plats där kärnavfall ska ligga kvar för alltid, utan att någon behöver ta hand om det. I Sverige bygger man sedan 2025 ett slutförvar i berget vid kusten norr om Stockholm. Kärnavfallet läggs i kapslar av koppar, med lera runt omkring, ungefär 500 meter ner i berget.',
  'ja': '{最終処分場|さいしゅうしょぶんじょう}は、{誰|だれ}も{管理|かんり}しなくても{核廃棄物|かくはいきぶつ}が{永久|えいきゅう}に{置|お}かれたままになる{場所|ばしょ}です。スウェーデンでは2025{年|ねん}から、ストックホルムの{北|きた}の{海岸|かいがん}の{岩盤|がんばん}に{最終処分場|さいしゅうしょぶんじょう}を{建設|けんせつ}しています。{核廃棄物|かくはいきぶつ}は{銅|どう}の{容器|ようき}に{入|い}れられ、まわりを{粘土|ねんど}で{囲|かこ}んで、{約|やく}500メートルの{深|ふか}さの{岩盤|がんばん}に{置|お}かれます。'})
reading = ('El från atomkärnor', [
 'Ett kärnkraftverk gör el på ungefär samma sätt som många andra kraftverk: värme kokar vatten, och ångan driver en turbin som är kopplad till en generator. Skillnaden är var värmen kommer ifrån. I ett kärnkraftverk bildas den i en kärnreaktor, där atomkärnor delas.',
 'Kärnbränslet består av små hårda bitar av uran som ligger i långa rör av metall. Bränslet brinner inte, utan värmen kommer från att atomkärnor delas. Man styr kärnreaktorn med stavar som kan bromsa den. Allt följs noga från ett kontrollrum, där personalen sitter vid skärmar hela tiden.',
 'Ett kärnkraftverk behöver mycket kylvatten. De svenska kärnkraftverken ligger vid havet och tar sitt kylvatten därifrån. Vattnet blir några grader varmare och släpps sedan tillbaka ut i havet. Om man inte kan kyla kärnreaktorn kan bränslet bli så varmt att det smälter. Det kallas härdsmälta och är den farligaste olyckan som kan hända. Det hände till exempel i Japan 2011, efter den stora tsunamin.',
 'Vid en sådan olycka kan radioaktiva ämnen komma ut i luften, och då kan människor få farlig strålning. Därför har kärnreaktorn tjocka väggar av stål och betong. De som bor nära ett svenskt kärnkraftverk har fått jodtabletter hemskickade. De ska bara ta dem om myndigheterna säger det.',
 'När bränslet är använt blir det kärnavfall, som är farligt i ungefär 100 000 år. I Sverige ska det läggas i ett slutförvar ungefär 500 meter ner i berget vid kusten norr om Stockholm. Där ska det ligga i kapslar av koppar, med lera runt omkring.'],
 [ch('q1', 'detail', 'Var bildas värmen i ett kärnkraftverk?', ['I kärnreaktorn', 'I turbinen', 'I kontrollrummet', 'I kylvattnet'],
     'I ett kärnkraftverk bildas den i en kärnreaktor, där atomkärnor delas.', '{原子力発電所|げんしりょくはつでんしょ}では、{原子核|げんしかく}が{分裂|ぶんれつ}する{原子炉|げんしろ}で{熱|ねつ}が{生|う}まれます。'),
  tf('q2', 'detail', 'De svenska kärnkraftverken tar sitt kylvatten från havet.', True,
     'De svenska kärnkraftverken ligger vid havet och tar sitt kylvatten därifrån.', 'スウェーデンの{原子力発電所|げんしりょくはつでんしょ}は{海|うみ}のそばにあり、{冷却水|れいきゃくすい}を{海|うみ}から{取|と}っています。'),
  ch('q3', 'usage', 'Vad kallas det när bränslet i kärnreaktorn blir så varmt att det smälter?', ['Härdsmälta', 'Slutförvar', 'Kärnavfall', 'Kylvatten'],
     'Det kallas härdsmälta och är den farligaste olyckan som kan hända.', '{燃料|ねんりょう}が{溶|と}けることを「härdsmälta（メルトダウン）」と{言|い}い、いちばん{危険|きけん}な{事故|じこ}です。'),
  tf('q4', 'inference', 'Man ska ta jodtabletterna så fort man har fått dem hemskickade.', False,
     'De ska bara ta dem om myndigheterna säger det.', 'ヨウ{素剤|そざい}は、{当局|とうきょく}から{指示|しじ}があったときだけ{飲|の}みます。'),
  ch('q5', 'inference', 'Varför läggs kärnavfallet djupt ner i berget?', ['Det är farligt under mycket lång tid', 'Det ska användas som kylvatten', 'Det ska användas igen snart', 'Det är för tungt att flytta'],
     'När bränslet är använt blir det kärnavfall, som är farligt i ungefär 100 000 år.', '{核廃棄物|かくはいきぶつ}は{約|やく}10{万年|まんねん}も{危険|きけん}なので、{岩盤|がんばん}の{深|ふか}いところに{置|お}きます。')])
conv = ('Ni pratar om kärnkraft i Sverige och i Japan.',
 ['Vad vet du om kärnkraft i Japan?', 'Skulle du vilja bo nära ett kärnkraftverk? Varför eller varför inte?',
  'Vad tycker du att man ska göra med kärnavfallet?', 'Behöver världen mer eller mindre kärnkraft, tycker du?'])
fd(90, 'karnkraftverk', 'Kärnkraftverk', '{原子力発電所|げんしりょくはつでんしょ}',
   'Lär dig förklara hur ett kärnkraftverk gör el, vilka risker det finns och hur man skyddar människor och tar hand om det använda bränslet.',
   '{原子力発電所|げんしりょくはつでんしょ}がどのように{電気|でんき}を{作|つく}るか、どんな{危険|きけん}があるか、そして{人々|ひとびと}を{守|まも}り{使用済|しようず}み{燃料|ねんりょう}をどう{扱|あつか}うかを{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['energi', 'kärnkraft'])
