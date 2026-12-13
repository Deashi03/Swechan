import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from gk import *
fix('s.saklig.1', explanation={
    'sv': 'Saklig betyder att man pratar om själva saken, alltså om fakta och om vad som har hänt, och inte låter känslor eller tankar om personen styra. Saklig kritik handlar om ett arbete eller om vad någon har gjort, inte om vem någon är. Man säger ofta att man ska kritisera sakligt eller hålla tonen saklig.',
    'ja': 'saklig は、{気持|きも}ちやその{人|ひと}についての{考|かんが}えに{左右|さゆう}されず、{事実|じじつ}や{起|お}きたことなど、{物事|ものごと}そのものについて{話|はな}すことです。{客観的|きゃっかんてき}な{批判|ひはん}は、{仕事|しごと}やその{人|ひと}がしたことについてであり、その{人|ひと}がどんな{人|ひと}かについてではありません。「{客観的|きゃっかんてき}に{批判|ひはん}する」「{客観的|きゃっかんてき}な{口調|くちょう}を{保|たも}つ」とよく{言|い}います。'})
fix('s.opartisk.1', explanation={
    'sv': 'Den som är opartisk tar inte parti för någon när två sidor inte tycker lika. En lärare som ska lösa ett bråk mellan två elever ska till exempel vara opartisk, och den som ska hjälpa två sidor att komma överens måste vara opartisk för att båda ska lita på hen. Om man är vän med den ena sidan kan det vara svårt att vara opartisk.',
    'ja': '「opartisk」な{人|ひと}は、{二|ふた}つの{側|がわ}の{意見|いけん}が{合|あ}わないとき、{誰|だれ}の{味方|みかた}もしません。たとえば{二人|ふたり}の{生徒|せいと}のけんかを{解決|かいけつ}する{先生|せんせい}は{公平|こうへい}でなければならず、{両方|りょうほう}の{合意|ごうい}を{助|たす}ける{人|ひと}も、{両方|りょうほう}から{信頼|しんらい}されるために{中立|ちゅうりつ}でなければなりません。{一方|いっぽう}と{友達|ともだち}だと、{中立|ちゅうりつ}でいるのは{難|むずか}しいことがあります。'})
fix('s.fri-press.1', explanation={
    'sv': 'Med fri press menar man att journalister kan skriva vad de vill, utan att staten bestämmer vad som får stå i tidningarna. En fri press granskar makthavarna och berättar för medborgarna när något är fel. Därför är fri press en viktig del av en demokrati.',
    'ja': '「fri press」とは、{国|くに}が{新聞|しんぶん}の{内容|ないよう}を{決|き}めることなく、{記者|きしゃ}が{自由|じゆう}に{書|か}けることです。{自由|じゆう}な{報道|ほうどう}は{権力者|けんりょくしゃ}をチェックし、{問題|もんだい}があれば{国民|こくみん}に{伝|つた}えます。そのため、{報道|ほうどう}の{自由|じゆう}は{民主主義|みんしゅしゅぎ}の{大切|たいせつ}な{一部|いちぶ}です。'})
fix('s.allmän-handling.1', examples=[
    {'sv': 'Brev till en myndighet är oftast allmänna handlingar.', 'ja': '{役所|やくしょ}への{手紙|てがみ}は、たいてい{公文書|こうぶんしょ}になります。'},
    {'sv': 'Journalisten bad att få läsa allmänna handlingar från kommunen.', 'ja': 'ジャーナリストは{市|し}の{公文書|こうぶんしょ}を{読|よ}ませてほしいと{頼|たの}みました。'}],
    explanation={
    'sv': 'En allmän handling kan vara ett brev, ett mejl eller en bild som finns hos en myndighet. Enligt offentlighetsprincipen får alla läsa allmänna handlingar. Men en del är hemliga, och då får myndigheten säga nej.',
    'ja': '「allmän handling」は、{役所|やくしょ}にある{手紙|てがみ}、メール、{画像|がぞう}などのことです。{情報公開|じょうほうこうかい}の{原則|げんそく}により、{誰|だれ}でも{公文書|こうぶんしょ}を{読|よ}めます。ただし{秘密|ひみつ}のものもあり、その{場合|ばあい}{役所|やくしょ}は{断|ことわ}ることができます。'})
fix('s.insyn.1', explanation={
    'sv': 'Insyn betyder att andra, som inte själva är med, kan se vad som händer. Man har insyn i något. I Sverige ger offentlighetsprincipen medborgarna insyn i myndigheterna. Ordet kan också betyda att andra kan se in i ens hus: Vi har mycket insyn från grannarna.',
    'ja': '「insyn」は、{関係|かんけい}していない{人|ひと}が、{中|なか}で{起|お}きていることを{見|み}られることです。「ha insyn i ～（～を{見|み}られる、～の{状況|じょうきょう}がわかる）」の{形|かたち}で{使|つか}います。スウェーデンでは、{情報公開|じょうほうこうかい}の{原則|げんそく}によって、{国民|こくみん}は{役所|やくしょ}の{中|なか}を{知|し}ることができます。{家|いえ}の{中|なか}が{外|そと}から{見|み}えることにも{使|つか}います：「Vi har mycket insyn från grannarna（{隣|となり}の{人|ひと}から{家|いえ}の{中|なか}がよく{見|み}える）」。'})
fix('s.öppenhet.1', examples=[
    {'sv': 'Öppenhet är viktigt i en relation.', 'ja': '{隠|かく}しごとのないことは{関係|かんけい}において{大切|たいせつ}です。'},
    {'sv': 'Efter alla hemligheter behövs mer öppenhet mellan dem.', 'ja': 'たくさんの{秘密|ひみつ}があった{後|あと}なので、2{人|ふたり}の{間|あいだ}にはもっと{隠|かく}しごとのなさが{必要|ひつよう}です。'}],
    explanation={
    'sv': 'Öppenhet betyder att man inte har hemligheter och att man berättar även om saker som är svåra. När någon inte har sagt sanningen kan öppenhet hjälpa, eftersom den andra då inte behöver undra vad man gömmer. I Sverige ses öppenhet ofta som viktigt, både i relationer och på arbetsplatser.',
    'ja': '「öppenhet」は、{秘密|ひみつ}を{持|も}たず、{言|い}いにくいことでも{話|はな}すことです。{誰|だれ}かが{本当|ほんとう}のことを{言|い}わなかった{後|あと}は、{相手|あいて}が{何|なに}を{隠|かく}しているのかと{心配|しんぱい}しなくてすむので、{率直|そっちょく}さが{役|やく}に{立|た}ちます。スウェーデンでは、{人間関係|にんげんかんけい}でも{職場|しょくば}でも、{率直|そっちょく}さが{大切|たいせつ}だと{考|かんが}えられることが{多|おお}いです。'})

reading = ('Att se vad makten gör', [
 'I en demokrati ska folket kunna se vad staten gör. Det kallas insyn. I Sverige ger offentlighetsprincipen alla rätt att läsa myndigheternas papper och dokument. Ett sådant dokument kallas en allmän handling. Man behöver inte säga vem man är eller varför man vill läsa det. Vissa uppgifter är ändå hemliga, till exempel om en persons sjukdom.',
 'En tjänsteman på en myndighet ska vara saklig och opartisk. Det står i en av grundlagarna. Tjänstemannen ska alltså titta på fakta och behandla alla lika, vem man än är och vad man än tycker.',
 'Journalister har också en viktig roll. En fri press får granska makthavarna och skriva om dem utan censur. Med hjälp av allmänna handlingar kan en journalist till exempel ta reda på hur en kommun har använt sina pengar.',
 'Öppenhet gör det svårare att gömma korruption. Om en tjänsteman tar emot pengar för att hjälpa någon före andra, finns det ofta spår i brev och mejl. När sådant blir känt kan tjänstemannen förlora sitt arbete och dömas i domstol.',
 'Insyn och öppenhet bygger därför förtroende. Den som vet att andra kan se vad man gör, gör oftare rätt. Och medborgare som kan se hur besluten fattas har lättare att lita på staten.'],
 [ch('q1', 'detail', 'Vad måste man säga när man vill läsa en allmän handling?', ['Ingenting om vem man är eller varför', 'Sitt namn', 'Varför man vill läsa den', 'Var man arbetar'],
     'Man behöver inte säga vem man är eller varför man vill läsa det.', '{自分|じぶん}が{誰|だれ}か、なぜ{読|よ}みたいのかを{言|い}う{必要|ひつよう}はありません。'),
  tf('q2', 'detail', 'Alla uppgifter hos en myndighet får läsas av alla.', False,
     'Vissa uppgifter är ändå hemliga, till exempel om en persons sjukdom.', '{人|ひと}の{病気|びょうき}に{関|かん}する{情報|じょうほう}など、{秘密|ひみつ}のものもあります。'),
  ch('q3', 'usage', 'Vad betyder det att en tjänsteman är opartisk?', ['Hon behandlar alla lika', 'Hon arbetar för ett parti', 'Hon tar emot pengar', 'Hon skriver i en tidning'],
     'Tjänstemannen ska alltså titta på fakta och behandla alla lika, vem man än är och vad man än tycker.', '{公平|こうへい}な{公務員|こうむいん}は、{相手|あいて}が{誰|だれ}でも、どんな{意見|いけん}を{持|も}っていても、みんなを{同|おな}じように{扱|あつか}います。'),
  ch('q4', 'inference', 'Hur kan offentlighetsprincipen hjälpa en journalist?', ['Hon kan läsa dokument om hur en kommun har använt sina pengar', 'Hon kan bestämma vad tjänstemännen ska göra', 'Hon kan döma någon i domstol', 'Hon slipper censur bara i radio'],
     'Med hjälp av allmänna handlingar kan en journalist till exempel ta reda på hur en kommun har använt sina pengar.', '{公文書|こうぶんしょ}を{使|つか}えば、{記者|きしゃ}は{市町村|しちょうそん}がお{金|かね}をどう{使|つか}ったかを{調|しら}べられます。'),
  tf('q5', 'inference', 'Enligt texten gör öppenhet det lättare att upptäcka korruption.', True,
     'Öppenhet gör det svårare att gömma korruption.', '{隠|かく}しごとがないと、{汚職|おしょく}を{隠|かく}すのが{難|むずか}しくなります。')])
conv = ('Ni pratar om hur medborgare kan se vad staten och kommunen gör.',
 ['Kan man läsa myndigheters dokument i Japan på samma sätt som i Sverige?', 'Vad skulle du vilja veta om din kommun eller ditt universitet?',
  'Hur kan journalister granska makthavarna i ditt land?', 'Varför är det viktigt att en tjänsteman är opartisk?'])
gk(142, 'oppenhet-och-granskning-av-makten', 'Öppenhet och granskning av makten', '{情報公開|じょうほうこうかい}と{権力|けんりょく}のチェック',
   'Lär dig förklara hur medborgare och journalister i Sverige kan se vad myndigheterna gör, och varför öppenhet gör det svårare att missbruka makt.',
   'スウェーデンで{市民|しみん}や{記者|きしゃ}が{役所|やくしょ}の{仕事|しごと}をどうやって{知|し}ることができるのか、そして{情報公開|じょうほうこうかい}がなぜ{権力|けんりょく}の{乱用|らんよう}を{防|ふせ}ぐのかを{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['demokrati', 'myndigheter', 'medier'],
   factSources=[('Var och en har rätt att ta del av allmänna handlingar, om de inte är hemliga enligt lag.', 'Tryckfrihetsförordningen 2 kap. 1–2 §§ (riksdagen.se)', 'årligen'),
                ('En myndighet får inte fråga vem den är som vill läsa en allmän handling eller varför, om det inte behövs för att pröva sekretess.', 'Tryckfrihetsförordningen 2 kap. 18 § (riksdagen.se)', 'årligen'),
                ('Myndigheterna ska iaktta saklighet och opartiskhet.', 'Regeringsformen 1 kap. 9 § (riksdagen.se)', 'årligen')])
