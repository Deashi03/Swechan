import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fo import *
fix('s.avbitartång.1', defSv='Ett verktyg med korta, vassa delar som klipper av tråd och spik.',
    defJa='{針金|はりがね}や{釘|くぎ}を{切|き}る、{短|みじか}くて{鋭|するど}い{刃|は}のついた{工具|こうぐ}。',
    explanation={'sv': 'En avbitartång har två korta, vassa delar som möts rakt, så att man kan klippa av ståltråd, spik eller tunna plastband nära ytan. Den ser ut som ett verktyg som griper saker, men den är gjord för att klippa.',
                 'ja': 'ニッパーには{短|みじか}くて{鋭|するど}い{刃|は}が{二|ふた}つあり、まっすぐ{合|あ}わさるので、{針金|はりがね}や{釘|くぎ}、{細|ほそ}いプラスチックのバンドを{表面|ひょうめん}の{近|ちか}くで{切|き}ることができます。{物|もの}をつかむペンチに{似|に}ていますが、{切|き}るための{道具|どうぐ}です。'})
fix('s.blocknyckel.1', examples=[{'sv': 'Du behöver en blocknyckel i storlek 13.', 'ja': 'サイズ13のコンビネーションレンチが{必要|ひつよう}です。'},
    {'sv': 'Han tog fram en sats blocknycklar på verkstaden.', 'ja': '{彼|かれ}は{整備工場|せいびこうじょう}でコンビネーションレンチのセットを{取|と}り{出|だ}しました。'}])
fix('s.fil.4', defSv='Ett verktyg med en grov yta som man gör något jämnt eller kortare med, till exempel naglar eller trä.')
fix('s.stämjärn.1', defSv='Ett verktyg med ett rakt, vasst blad som man gör hål och spår i trä med.',
    examples=[{'sv': 'Han gjorde ett spår för gångjärnet med ett stämjärn.', 'ja': '{彼|かれ}はのみで{蝶番|ちょうつがい}をはめる{溝|みぞ}を{彫|ほ}りました。'},
              {'sv': 'Stämjärnen måste vara vassa, annars spricker träet.', 'ja': 'のみはよく{研|と}いでおかないと、{木|き}が{割|わ}れてしまいます。'}],
    explanation={'sv': 'Ett stämjärn har ett handtag och ett platt blad av stål som är mycket vasst. Man slår på handtaget med en klubba eller trycker med handen och tar bort trä bit för bit, till exempel för ett gångjärn eller ett lås. En hyvel tar bort tunna skivor från en hel yta, medan stämjärnet gör små, exakta hål och spår.',
                 'ja': 'のみには{柄|え}と、とても{鋭|するど}い{平|たい}らな{鋼|はがね}の{刃|は}があります。{柄|え}を{木槌|きづち}でたたいたり{手|て}で{押|お}したりして、たとえば{蝶番|ちょうつがい}や{錠|じょう}のために{木|き}を{少|すこ}しずつ{削|けず}り{取|と}ります。かんな（hyvel）は{面|めん}{全体|ぜんたい}を{薄|うす}く{削|けず}りますが、のみは{小|ちい}さく{正確|せいかく}なくぼみを{作|つく}ります。'})

reading = ('Handverktyg för hemmet', [
 'Ett handverktyg är ett verktyg som man använder med handkraft, utan el eller motor. Även om många verktyg i dag har batteri, klarar man de flesta små jobb hemma med några enkla handverktyg. De går inte sönder lika lätt, och de fungerar alltid.',
 'Att slå är det vanligaste. En vanlig hammare behöver alla. När man inte vill göra märken i träet, till exempel när man sätter ihop en säng, passar en gummiklubba bättre. Ska en gammal vägg av sten rivas behövs en slägga, en tung hammare som man håller med båda händerna.',
 'För att ta isär saker är en kofot bra. Med den kan man lyfta brädor och dra ut gamla spikar. En avbitartång klipper av tråd och spik nära ytan. En mattkniv har ett mycket vasst blad, och man ska alltid skära bort från kroppen.',
 'Muttrar och skruvar dras åt med en nyckel. En blocknyckel passar bara en storlek, men den sitter stadigt och glider inte. Därför köper man ofta en hel sats.',
 'För trä finns verktyg som tar bort material. En hyvel tar bort tunna skivor, så att ytan blir slät. Med ett stämjärn gör man små hål och spår, till exempel för ett lås. En fil gör kanter jämna. En svensk hyvel skjuter man framåt, medan en japansk hyvel oftast dras mot kroppen.'],
 [ch('q1', 'detail', 'Vilket verktyg passar när man inte vill göra märken i träet?', ['En gummiklubba', 'En slägga', 'En kofot', 'En mattkniv'],
     'När man inte vill göra märken i träet, till exempel när man sätter ihop en säng, passar en gummiklubba bättre.', '{木|き}に{傷|きず}をつけたくないときは、ゴムハンマーが{合|あ}っています。'),
  tf('q2', 'detail', 'En blocknyckel passar många olika storlekar.', False,
     'En blocknyckel passar bara en storlek, men den sitter stadigt och glider inte.', 'コンビネーションレンチは{一|ひと}つのサイズにしか{合|あ}いません。'),
  ch('q3', 'usage', 'Vilket ord passar? ”Jag ska dra ut några gamla spikar ur brädorna. Har du en ___?”', ['kofot', 'hyvel', 'fil', 'gummiklubba'],
     'Med den kan man lyfta brädor och dra ut gamla spikar.', '{古|ふる}い{釘|くぎ}を{抜|ぬ}くにはバール（kofot）を{使|つか}います。'),
  ch('q4', 'inference', 'Varför köper man ofta en hel sats blocknycklar?', ['Varje nyckel passar bara en storlek', 'De går lätt sönder', 'De behöver batteri', 'De glider på muttrarna'],
     'En blocknyckel passar bara en storlek, men den sitter stadigt och glider inte. Därför köper man ofta en hel sats.', '{一本|いっぽん}で{一|ひと}つのサイズにしか{合|あ}わないので、セットで{買|か}います。'),
  tf('q5', 'inference', 'En japansk och en svensk hyvel används på olika sätt.', True,
     'En svensk hyvel skjuter man framåt, medan en japansk hyvel oftast dras mot kroppen.', 'スウェーデンのかんなは{前|まえ}に{押|お}し、{日本|にほん}のかんなはたいてい{手前|てまえ}に{引|ひ}きます。')])
conv = ('Ni pratar om verktyg och om saker som ni har byggt eller lagat hemma.',
 ['Vilka handverktyg har du hemma?', 'Vad har du byggt eller lagat själv?',
  'Vilket verktyg tycker du är svårast att använda? Varför?', 'Vilka verktyg skulle du köpa först om du flyttade till en ny lägenhet?'])
fo(149, 'handverktyg-for-hemmet', 'Handverktyg för hemmet', '{家庭|かてい}で{使|つか}う{手工具|てこうぐ}',
   'Lär dig namnen på vanliga handverktyg och förklara vad man använder dem till.',
   'よく{使|つか}う{手工具|てこうぐ}の{名前|なまえ}を{覚|おぼ}え、それぞれ{何|なに}に{使|つか}うかを{説明|せつめい}できるようになります。',
   'B1', reading, conv, tags=['teknik', 'verktyg', 'hem'])
