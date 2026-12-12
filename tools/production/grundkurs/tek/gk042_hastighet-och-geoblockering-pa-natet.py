import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from gk import *
fix('s.utlandet.1', examples=[{'sv': 'Jag skickar ett brev till utlandet.', 'ja': '{海外|かいがい}に{手紙|てがみ}を{送|おく}ります。'}])
fix('s.geoblockering.1',
    examples=[{'sv': 'På grund av geoblockering kunde hon inte se filmen i Japan.', 'ja': 'ジオブロッキングのせいで、{彼女|かのじょ}は{日本|にほん}でその{映画|えいが}を{見|み}られませんでした。'},
              {'sv': 'Det finns geoblockering på många filmer, så de går inte att se utomlands.', 'ja': 'ジオブロッキングがかかっている{映画|えいが}が{多|おお}く、{外国|がいこく}では{見|み}られません。'}],
    explanation={'sv': 'Om du försöker se en film från svensk tv på semester i Japan och bara får ett meddelande om att filmen inte går att se i ditt land, då är det geoblockering. Det beror oftast på avtal om vem som får visa en film eller en match i vilket land. Tjänsten ser på IP-adressen var du är. Censur är något annat: då är det en stat som stoppar innehåll, inte ett avtal mellan företag.',
                 'ja': '{日本|にほん}で{休暇中|きゅうかちゅう}にスウェーデンのテレビの{映画|えいが}を{見|み}ようとして、「お{住|す}まいの{国|くに}ではご{覧|らん}になれません」と{表示|ひょうじ}されたら、それがジオブロッキングです。たいていは、{映画|えいが}や{試合|しあい}をどの{国|くに}で{誰|だれ}が{放送|ほうそう}してよいかという{契約|けいやく}が{理由|りゆう}です。サービスはIPアドレスからあなたの{場所|ばしょ}を{判断|はんだん}します。「censur（{検閲|けんえつ}）」は{別|べつ}のもので、{会社|かいしゃ}{同士|どうし}の{契約|けいやく}ではなく、{国|くに}が{内容|ないよう}を{止|と}めることです。'})
fix('s.seg.2', explanation={'sv': 'När sidorna kommer upp långsamt och allt tar tid säger man att datorn eller internet är segt. Ordet är vardagligt och visar att man blir irriterad.',
                            'ja': 'ページがなかなか{表示|ひょうじ}されず、{何|なに}をするにも{時間|じかん}がかかるとき、パソコンやネットが「seg」だと{言|い}います。くだけた{言葉|ことば}で、いらいらしている{気持|きも}ちが{表|あらわ}れます。'})
fix('s.seg.1', defSv='Om mat: som är svår att äta, för att den inte går sönder lätt i munnen.',
    defJa='{食|た}べ{物|もの}について：{口|くち}の{中|なか}で{簡単|かんたん}に{切|き}れないので、{食|た}べにくい。')
fix('s.seg.5', defSv='Om ett material: som kan böjas och klara slag utan att gå sönder.')
fix('s.mäta.1', defSv='Ta reda på hur stort, långt, varmt eller mycket något är, med något verktyg, till exempel en termometer.',
    defJa='{温度計|おんどけい}などの{道具|どうぐ}を{使|つか}って、{何|なに}かの{大|おお}きさ、{長|なが}さ、{温度|おんど}、{量|りょう}などを{調|しら}べる。')
fix('s.genomsnitt.1', defSv='Det tal man får om man lägger ihop flera tal och delar svaret med hur många de är.',
    defJa='いくつかの{数|かず}を{足|た}して、その{答|こた}えを{数|かず}の{個数|こすう}で{割|わ}ったもの。')
fix('s.bandbredd.1', explanation={
    'sv': 'Om fyra personer i en familj tittar på film samtidigt och bilden blir sämre, då räcker inte bandbredden. Man kan jämföra den med hur bred en väg är: på en bred väg kan många bilar köra samtidigt. Svarstid är något annat; den visar hur snabbt data kommer fram, inte hur mycket som får plats.',
    'ja': '{家族|かぞく}{四人|よにん}が{同時|どうじ}に{映画|えいが}を{見|み}て{画面|がめん}が{悪|わる}くなるなら、{帯域幅|たいいきはば}が{足|た}りません。{道|みち}の{幅|はば}にたとえられます。{広|ひろ}い{道|みち}なら、たくさんの{車|くるま}が{同時|どうじ}に{走|はし}れます。「svarstid（{応答時間|おうとうじかん}）」は{別|べつ}のもので、どれだけたくさん{通|とお}れるかではなく、データがどれだけ{速|はや}く{届|とど}くかを{表|あらわ}します。'})

reading = ('Snabbt, segt och blockerat', [
 'Ibland känns internet segt. Sidor kommer upp långsamt, och filmer stannar. Då kan man göra ett hastighetstest. Testet mäter hur mycket data som kan gå till och från datorn på en sekund. Eftersom hastigheten ändras under dagen är det bra att mäta flera gånger och räkna ut ett genomsnitt.',
 'Ett viktigt ord är bandbredd. Bandbredden visar hur mycket data som kan gå genom uppkopplingen på en viss tid. Man kan jämföra med en väg: på en bred väg kan många bilar köra samtidigt. Om fyra personer i en familj tittar på film på kvällen räcker bandbredden kanske inte. Då blir internet segt för alla.',
 'Även internetleverantörens nät klarar bara en viss mängd data åt gången. Det kallas nätets kapacitet. När många använder nätet samtidigt, till exempel en söndagskväll, kan det bli kö, precis som på en väg när alla kör till jobbet.',
 'En annan sak som kan stoppa en film är geoblockering. En svensk tjänst för film och tv kan till exempel se på din IP-adress att du är i utlandet. Då får du inte titta, eftersom företaget bara har rätt att visa filmen i Sverige.',
 'Vissa vill dölja sin IP-adress, till exempel för att vara mer anonyma på nätet. Det går att göra med särskilda tjänster, men man blir sällan helt anonym. Att gå runt geoblockering kan också bryta mot reglerna hos tjänsten.'],
 [ch('q1', 'detail', 'Varför är det bra att mäta hastigheten flera gånger?', ['Hastigheten ändras under dagen', 'Testet är alltid fel första gången', 'Routern behöver vila', 'Bandbredden blir större'],
     'Eftersom hastigheten ändras under dagen är det bra att mäta flera gånger och räkna ut ett genomsnitt.', '{速度|そくど}は{一日|いちにち}の{中|なか}で{変|か}わるので、{何度|なんど}か{測|はか}って{平均|へいきん}を{出|だ}すとよいです。'),
  ch('q2', 'usage', 'Vilket ord passar? ”Om alla i familjen tittar på film samtidigt räcker inte …”', ['bandbredden', 'geoblockeringen', 'genomsnittet', 'hastighetstestet'],
     'Om fyra personer i en familj tittar på film på kvällen räcker bandbredden kanske inte.', '{家族|かぞく}みんなが{同時|どうじ}に{映画|えいが}を{見|み}ると、{帯域幅|たいいきはば}が{足|た}りないことがあります。'),
  tf('q3', 'detail', 'En tjänst för film och tv kan se på IP-adressen att man är i utlandet.', True,
     'En svensk tjänst för film och tv kan till exempel se på din IP-adress att du är i utlandet.', '{映画|えいが}やテレビのサービスは、IPアドレスから{利用者|りようしゃ}が{外国|がいこく}にいることがわかります。'),
  tf('q4', 'inference', 'Den som döljer sin IP-adress blir alltid helt anonym.', False,
     'Det går att göra med särskilda tjänster, men man blir sällan helt anonym.', 'IPアドレスを{隠|かく}しても、{完全|かんぜん}に{匿名|とくめい}になることはめったにありません。'),
  ch('q5', 'inference', 'Varför kan internet bli segt en söndagskväll, enligt texten?', ['Många använder nätet samtidigt', 'Det finns geoblockering på söndagar', 'Alla gör hastighetstest då', 'Routern stänger av sig'],
     'När många använder nätet samtidigt, till exempel en söndagskväll, kan det bli kö, precis som på en väg när alla kör till jobbet.', '{日曜|にちよう}の{夜|よる}のように、たくさんの{人|ひと}が{同時|どうじ}にネットを{使|つか}うと、{混|こ}むことがあります。')])
conv = ('Ni pratar om när internet är segt och om filmer och tjänster som inte går att använda i alla länder.',
 ['När brukar internet vara segt hemma hos dig?', 'Har du gjort ett hastighetstest? Vad visade det?',
  'Har du stött på geoblockering i Sverige eller i Japan? Vad hände?', 'Tycker du att det är viktigt att kunna vara anonym på nätet? Varför?'])
gk(42, 'hastighet-och-geoblockering-pa-natet', 'Hastighet och geoblockering på nätet', 'ネットの{速度|そくど}とジオブロッキング',
   'Lär dig förklara varför internet ibland går långsamt, hur man mäter hastigheten och varför en film kan vara stoppad när man är i ett annat land.',
   'インターネットがときどき{遅|おそ}くなる{理由|りゆう}、{速度|そくど}の{測|はか}り{方|かた}、そしてほかの{国|くに}にいると{映画|えいが}が{見|み}られなくなる{理由|りゆう}を{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['internet', 'nätverk', 'datorer'])
