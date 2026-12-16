import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
fix('s.polermedel.1', explanation={
 'sv': 'Polermedel innehåller mycket fina korn som slipar bort små repor och smuts, så att ytan blir blank. Det finns polermedel för bilar, silver, metall och sten. Polermedel är mycket finare än sandpapper och tar bara bort ett mycket tunt lager.',
 'ja': 'つや{出|だ}し{剤|ざい}にはとても{細|こま}かい{粒|つぶ}が{入|はい}っていて、{小|ちい}さな{傷|きず}や{汚|よご}れを{削|けず}り{取|と}り、{表面|ひょうめん}をぴかぴかにします。{車|くるま}{用|よう}、{銀|ぎん}{用|よう}、{金属|きんぞく}{用|よう}、{石|いし}{用|よう}などがあります。{紙|かみ}やすりよりずっと{細|こま}かく、ごく{薄|うす}い{層|そう}しか{削|けず}りません。'})
fix('s.svetsaggregat.1', explanation={
 'sv': 'Ett svetsaggregat gör om vanlig ström från ett eluttag till den starka ström som behövs för att svetsa. På maskinen ställer man in hur stark strömmen ska vara och hur fort svetstråden ska matas fram. I vardagligt tal säger man ofta bara svets: ”Kan jag låna din svets?”',
 'ja': '{溶接機|ようせつき}は、コンセントからのふつうの{電気|でんき}を、{溶接|ようせつ}に{必要|ひつよう}な{強|つよ}い{電流|でんりゅう}に{変|か}えます。{機械|きかい}で{電流|でんりゅう}の{強|つよ}さや、{溶接|ようせつ}ワイヤーを{送|おく}り{出|だ}す{速|はや}さを{調整|ちょうせい}します。{日常会話|にちじょうかいわ}では「svets」とだけ{言|い}うことがよくあります。「Kan jag låna din svets?（{溶接機|ようせつき}を{貸|か}してくれる？）」'})
fix('s.ljusbåge.1', explanation={
 'sv': 'När man svetsar med el går strömmen från elektroden till metallen, och i det smala mellanrummet mellan dem uppstår en ljusbåge. Den är flera tusen grader varm och ger ljus som är farligt för ögonen, så man får aldrig titta på den utan svetshjälm. En gnista finns bara ett kort ögonblick, men ljusbågen brinner så länge strömmen går.',
 'ja': '{電気|でんき}で{溶接|ようせつ}するとき、{電流|でんりゅう}は{溶接棒|ようせつぼう}から{金属|きんぞく}へ{流|なが}れ、その{間|あいだ}のわずかなすき{間|ま}にアークが{生|しょう}じます。アークは{数千度|すうせんど}もの{高温|こうおん}で、{目|め}に{危険|きけん}な{光|ひかり}を{出|だ}すので、{溶接|ようせつ}{用|よう}ヘルメットなしで{見|み}てはいけません。{火花|ひばな}は{一瞬|いっしゅん}で{消|き}えますが、アークは{電流|でんりゅう}が{流|なが}れている{間|あいだ}ずっと{続|つづ}きます。'})
reading = ('Från svetsfog till blank yta', [
 'Att svetsa betyder att man sätter ihop två bitar metall genom att smälta dem med mycket stark värme. När metallen svalnar har bitarna blivit en enda. Man svetsar nästan överallt där man arbetar med metall: på varv, i bilfabriker och när man bygger broar och räcken. I många fabriker svetsar robotar, men det behövs fortfarande många svetsare.',
 'Den vanligaste metoden använder el. Strömmen kommer från ett svetsaggregat, en maskin där man ställer in hur stark strömmen ska vara. Strömmen går genom en elektrod, en stav eller tråd av metall, till de bitar som ska svetsas ihop. Mellan elektroden och metallen bildas en ljusbåge, ett mycket starkt och varmt ljus som smälter metallen på några sekunder.',
 'Det kan vara farligt att svetsa. Ljusbågen ger ljus som skadar ögonen, så svetsaren måste alltid ha en hjälm med mörkt glas. Det sprutar också gnistor, som kan sätta eld på kläder och saker som brinner lätt. Därför har man kläder som tål värme och håller arbetsplatsen fri från papper och trä.',
 'När man har svetsat är ytan ofta ojämn och mörk. Först slipar man bort det värsta. Sedan kan man använda stålull, en liten boll av mycket tunna ståltrådar, för att ta bort rost och smuts.',
 'Ska ytan bli riktigt fin måste man polera den. Man gnider polermedel, en kräm med mycket fina korn, på ytan med en trasa eller en maskin. Kornen tar bort små repor, och till slut blir metallen blank och speglar ljuset.'],
 [ch('q1', 'detail', 'Var bildas ljusbågen?', ['Mellan elektroden och metallen', 'Inne i svetsaggregatet', 'I svetsarens hjälm', 'I polermedlet'],
     'Mellan elektroden och metallen bildas en ljusbåge, ett mycket starkt och varmt ljus som smälter metallen på några sekunder.', 'アークは{溶接棒|ようせつぼう}と{金属|きんぞく}の{間|あいだ}にでき、{数秒|すうびょう}で{金属|きんぞく}を{溶|と}かします。'),
  tf('q2', 'detail', 'Svetsaren behöver inte skydda ögonen.', False,
     'Ljusbågen ger ljus som skadar ögonen, så svetsaren måste alltid ha en hjälm med mörkt glas.', 'アークの{光|ひかり}は{目|め}を{傷|いた}めるので、{溶接工|ようせつこう}はいつも{暗|くら}いガラスのついたヘルメットをかぶります。'),
  ch('q3', 'usage', 'Vilket ord passar? Han … bilen tills den glänste.', ['polerade', 'svetsade', 'tippade', 'murade'],
     'Ska ytan bli riktigt fin måste man polera den.', '「polera」は、つやが{出|で}るまで{表面|ひょうめん}をこすることです。'),
  tf('q4', 'inference', 'Gnistorna som sprutar när man svetsar kan orsaka en brand.', True,
     'Det sprutar också gnistor, som kan sätta eld på kläder och saker som brinner lätt.', '{溶接|ようせつ}の{火花|ひばな}は、{服|ふく}や{燃|も}えやすいものに{火|ひ}をつけることがあります。'),
  ch('q5', 'inference', 'Varför använder man polermedel för att få en blank yta?', ['Det tar bort små repor', 'Det gör metallen varmare', 'Det sätter ihop bitarna', 'Det leder ström'],
     'Kornen tar bort små repor, och till slut blir metallen blank och speglar ljuset.', 'つや{出|だ}し{剤|ざい}の{細|こま}かい{粒|つぶ}が{小|ちい}さな{傷|きず}を{取|と}り{除|のぞ}くので、{金属|きんぞく}がぴかぴかになります。')])
conv = ('Ni pratar om att arbeta med metall och med händerna.',
 ['Har du sett någon svetsa? Var?', 'Vilka saker av metall har du hemma som har svetsats?',
  'Skulle du vilja arbeta som svetsare? Varför eller varför inte?', 'Vad polerar du hemma, och hur gör du det?'])
fd(86, 'svetsa-och-polera-metall', 'Att svetsa och polera metall', '{金属|きんぞく}の{溶接|ようせつ}と{研磨|けんま}',
   'Lär dig förklara hur man svetsar ihop metall med el, hur man skyddar sig och hur man gör en svetsad yta slät och blank.',
   '{電気|でんき}で{金属|きんぞく}を{溶接|ようせつ}する{方法|ほうほう}、{身|み}を{守|まも}る{方法|ほうほう}、そして{溶接|ようせつ}した{表面|ひょうめん}をなめらかでぴかぴかにする{方法|ほうほう}を{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['verktyg', 'metall'])
