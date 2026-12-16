import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
fix('s.mätgivare.1', explanation={'sv': 'En mätgivare sitter ofta där man inte ser den: i ett rör, i en ventilationskanal eller på en vägg i källaren. Den mäter en enda sak hela tiden och skickar värdet till en skärm, en dator eller ett styrsystem. Ordet används mest av tekniker. I vardagen säger man oftare sensor.',
 'ja': '{測定|そくてい}センサーは、{管|かん}の{中|なか}、{換気|かんき}ダクトの{中|なか}、{地下室|ちかしつ}の{壁|かべ}など、{目|め}に{見|み}えない{所|ところ}によくあります。{一|ひと}つのものをずっと{測|はか}り{続|つづ}け、その{値|あたい}を{画面|がめん}やコンピューター、{制御|せいぎょ}システムに{送|おく}ります。この{言葉|ことば}は{主|おも}に{技術者|ぎじゅつしゃ}が{使|つか}います。ふだんは「sensor」と{言|い}うことが{多|おお}いです。'})
fix('s.signal.2', examples=[
 {'sv': 'Mätgivaren skickar en signal till datorn varje sekund.', 'ja': 'センサーは{毎秒|まいびょう}、コンピューターに{信号|しんごう}を{送|おく}ります。'},
 {'sv': 'Signalen från fjärrkontrollen når inte fram genom väggen.', 'ja': 'リモコンの{信号|しんごう}は{壁|かべ}を{通|とお}って{届|とど}きません。'}],
 explanation={'sv': 'En signal i tekniken är information som går genom en sladd eller genom luften, till exempel från en mätgivare till en dator eller från en mobilmast till telefonen. Man säger att signalen är stark eller svag, och att den går fram eller inte. En mätgivare är själva saken som mäter, medan signalen är det som den skickar iväg.',
 'ja': '{技術|ぎじゅつ}でいう「signal」は、センサーからコンピューターへ、{基地局|きちきょく}から{電話|でんわ}へというように、{線|せん}や{空気中|くうきちゅう}を{通|とお}って{伝|つた}わる{情報|じょうほう}のことです。{信号|しんごう}が{強|つよ}い・{弱|よわ}い、{届|とど}く・{届|とど}かないと{言|い}います。「mätgivare」は{測|はか}る{物|もの}そのもので、「signal」はそれが{送|おく}り{出|だ}すものです。'})
fix('s.mätområde.1', defSv='Det spann mellan det lägsta och det högsta värdet som en mätare eller en mätgivare kan mäta rätt.')
fix('s.logga.1', frame={'subject': 'Mätgivaren', 'complement': 'temperaturen'})
fix('s.börvärde.1', explanation={'sv': 'Börvärdet är målet, alltså det värde som det bör vara. Mätvärdet är det som mätgivaren faktiskt mäter just nu. Om man vill ha 21 grader och det är 19 grader, är börvärdet 21 och mätvärdet 19. Ordet används mest av tekniker; hemma säger man oftare att man ställer in temperaturen.',
 'ja': '「börvärde」は{目標|もくひょう}、つまり「そうあるべき{値|あたい}」です。「mätvärde」はセンサーが{今|いま}{実際|じっさい}に{測|はか}っている{値|あたい}です。21{度|ど}にしたいのに19{度|ど}なら、{目標値|もくひょうち}は21で{測定値|そくていち}は19です。この{言葉|ことば}は{主|おも}に{技術者|ぎじゅつしゃ}が{使|つか}い、{家|いえ}では「{温度|おんど}を{設定|せってい}する」と{言|い}うほうが{普通|ふつう}です。'})
fix('s.ställdon.1', explanation={'sv': 'Ställdonet är reglerkretsens händer. Mätgivaren mäter, en dator bestämmer och ställdonet gör själva arbetet, till exempel vrider en ventil. En ventil är delen som släpper igenom vatten eller luft, medan ställdonet är det som rör på ventilen.',
 'ja': 'アクチュエーターは{制御|せいぎょ}ループの「{手|て}」です。センサーが{測|はか}り、コンピューターが{決|き}め、アクチュエーターが{弁|べん}を{回|まわ}すなどの{実際|じっさい}の{仕事|しごと}をします。「ventil」は{水|みず}や{空気|くうき}を{通|とお}す{部品|ぶひん}で、「ställdon」はその{弁|べん}を{動|うご}かすものです。'})
reading = ('Mät, jämför, ändra', [
 'Många apparater omkring oss sköter sig själva. Värmen i huset, temperaturen i frysen och farten i bilen kan hållas jämn utan att någon behöver göra något. Bakom detta finns ofta en reglerkrets.',
 'En reglerkrets består av tre delar. Först mäter en mätgivare hur det är just nu, till exempel temperaturen i ett rum. Mätgivaren skickar värdet som en signal till en liten dator. Datorn jämför värdet med börvärdet, alltså det värde man vill ha. Om det är för kallt skickar datorn en signal till ett ställdon, som öppnar en ventil så att mer varmt vatten kommer in i elementen. Sedan mäter mätgivaren igen, och allt börjar om.',
 'Varje mätgivare har ett mätområde. En mätgivare som är gjord för att mäta temperaturen i ett rum kan inte mäta temperaturen i en ugn. Om värdet hamnar utanför mätområdet blir mätningen fel. Många system loggar också sina värden med tid och datum. Då kan en tekniker i efterhand se vad som hände, till exempel om temperaturen i en frys har varit för hög under natten.',
 'Ett exempel som de flesta känner till är farthållaren i en bil. Föraren väljer en hastighet, och bilen mäter hela tiden hur fort den kör. I en uppförsbacke saktar bilen ner, och då ger farthållaren mer gas. Här är det inte föraren utan reglerkretsen som styr motorn.',
 'Det som gör en reglerkrets automatisk är att den aldrig slutar mäta. En människa kan glömma att vrida på värmen, men reglerkretsen jämför och ändrar om och om igen, dygnet runt.'],
 [ch('q1', 'detail', 'Vad gör ställdonet i en reglerkrets för värme?', ['Det öppnar en ventil', 'Det mäter temperaturen', 'Det jämför med börvärdet', 'Det loggar värden'],
     'Om det är för kallt skickar datorn en signal till ett ställdon, som öppnar en ventil så att mer varmt vatten kommer in i elementen.', '{寒|さむ}すぎると、コンピューターがアクチュエーターに{信号|しんごう}を{送|おく}り、{弁|べん}を{開|あ}けて{温|あたた}かい{水|みず}をもっとラジエーターに{入|い}れます。'),
  tf('q2', 'detail', 'En mätgivare för temperaturen i ett rum kan också mäta temperaturen i en ugn.', False,
     'En mätgivare som är gjord för att mäta temperaturen i ett rum kan inte mäta temperaturen i en ugn.', '{部屋|へや}の{温度|おんど}を{測|はか}るためのセンサーで、オーブンの{温度|おんど}は{測|はか}れません。'),
  ch('q3', 'usage', 'Vad kallas det värde som man vill att reglerkretsen ska hålla?', ['Börvärde', 'Mätområde', 'Signal', 'Ställdon'],
     'Datorn jämför värdet med börvärdet, alltså det värde man vill ha.', 'コンピューターはその{値|あたい}を、{目標値|もくひょうち}つまり{望|のぞ}む{値|あたい}と{比|くら}べます。'),
  ch('q4', 'inference', 'Varför är det bra att ett system loggar sina värden?', ['Man kan i efterhand se vad som hände', 'Mätgivaren mäter då snabbare', 'Mätområdet blir större', 'Bilen kör fortare'],
     'Då kan en tekniker i efterhand se vad som hände, till exempel om temperaturen i en frys har varit för hög under natten.', 'そうすれば{技術者|ぎじゅつしゃ}は、たとえば{夜|よる}の{間|あいだ}に{冷凍庫|れいとうこ}の{温度|おんど}が{高|たか}すぎなかったかなど、{何|なに}が{起|お}きたかをあとで{確|たし}かめられます。'),
  tf('q5', 'inference', 'När farthållaren är på är det reglerkretsen som bestämmer hur mycket gas motorn får.', True,
     'Här är det inte föraren utan reglerkretsen som styr motorn.', 'ここでは、エンジンを{制御|せいぎょ}しているのは{運転|うんてん}する{人|ひと}ではなく{制御|せいぎょ}ループです。')])
conv = ('Ni pratar om apparater som sköter sig själva.',
 ['Vilka automatiska apparater använder du varje dag?', 'Har du kört bil med farthållare? Vad tyckte du?',
  'Vilka saker vill du hellre styra själv än låta en dator styra?', 'Kan du komma på en reglerkrets i naturen eller i kroppen?'])
fd(234, 'mata-och-styra-med-reglerkretsar', 'Mäta och styra med reglerkretsar', '{制御|せいぎょ}ループによる{測定|そくてい}と{制御|せいぎょ}',
   'Lär dig förklara hur en reglerkrets mäter, jämför och ändrar, och känna igen reglerkretsar i vardagen.',
   '{制御|せいぎょ}ループがどのように{測|はか}り、{比|くら}べ、{調整|ちょうせい}するかを{説明|せつめい}し、{身|み}の{回|まわ}りの{制御|せいぎょ}ループに{気|き}づけるようになります。',
   'B2', reading, conv, tags=['teknik', 'styrning'])
