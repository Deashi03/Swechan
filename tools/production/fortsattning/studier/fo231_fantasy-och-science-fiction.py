import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fo import *

fix('s.tidsmaskin.1', defSv='En påhittad maskin som man kan resa bakåt i tiden eller till framtiden med.')
fix('s.dystopi.1', examples=[{'sv': 'Kallocain av Karin Boye är en känd svensk dystopi.', 'ja': 'カリン・ボイエの「カロカイン」は、{有名|ゆうめい}なスウェーデンのディストピア{小説|しょうせつ}です。'},
    {'sv': 'Många unga läser dystopier, där några ungdomar gör uppror mot en hård regim.', 'ja': '{多|おお}くの{若者|わかもの}が、{若者|わかもの}たちが{厳|きび}しい{政権|せいけん}に{反抗|はんこう}するディストピア{小説|しょうせつ}を{読|よ}んでいます。'}])
fix('s.invadera.1', defSv='Gå in i ett annat land med soldater för att ta makten där.',
    defJa='{兵士|へいし}を{連|つ}れてほかの{国|くに}に{入|はい}り、そこを{支配|しはい}しようとする。',
    examples=[{'sv': 'Soldaterna invaderade grannlandet på våren.', 'ja': '{兵士|へいし}たちは{春|はる}に{隣国|りんごく}に{侵攻|しんこう}しました。'},
    {'sv': 'Landet invaderades av sin granne 1940.', 'ja': 'その{国|くに}は1940{年|ねん}に{隣国|りんごく}に{侵攻|しんこう}されました。'}],
    explanation={'sv': 'Att invadera ett land betyder att man skickar in soldater för att ta över landet eller en del av det. Ordet är vanligt i texter om krig. Det kan också användas skämtsamt i vardagen: turisterna invaderade den lilla byn, alltså kom dit i stora mängder.',
    'ja': '「invadera」は、{国|くに}やその{一部|いちぶ}を{奪|うば}うために{兵士|へいし}を{送|おく}り{込|こ}むことです。{戦争|せんそう}についての{文章|ぶんしょう}によく{出|で}てきます。{日常|にちじょう}では「{観光客|かんこうきゃく}が{小|ちい}さな{村|むら}に{押|お}し{寄|よ}せた（invaderade）」のように、{冗談|じょうだん}めかして{使|つか}うこともあります。'},
    frame={'subject': 'Landet', 'complement': 'grannlandet'})
fix('s.fantasy.1', defSv='Berättelser som utspelar sig i en påhittad värld med magi, drakar och annat som inte finns i verkligheten.',
    defJa='{魔法|まほう}や{竜|りゅう}など、{現実|げんじつ}にはないものが{出|で}てくる{架空|かくう}の{世界|せかい}の{物語|ものがたり}。')
fix('s.trollkarl.1', examples=[{'sv': 'Trollkarlen hade en lång grå rock och en stav.', 'ja': 'その{魔法使|まほうつか}いは{長|なが}い{灰色|はいいろ}のコートを{着|き}て、{杖|つえ}を{持|も}っていました。'}],
    explanation={'sv': 'En trollkarl är ofta gammal och klok och hjälper huvudpersonen i fantasy. Han har ofta en lång rock och en stav.',
    'ja': 'ファンタジーの{魔法使|まほうつか}いは{年|とし}をとった{賢|かしこ}い{人物|じんぶつ}で、{主人公|しゅじんこう}を{助|たす}けることがよくあります。{長|なが}いコートを{着|き}て、{杖|つえ}を{持|も}っていることが{多|おお}いです。'})
fix('s.trollkarl.2', defSv='En person som visar saker som ser omöjliga ut för dem som tittar.',
    examples=[{'sv': 'Trollkarlen på kalaset drog fram en blomma ur hatten.', 'ja': 'パーティーの{手品師|てじなし}は、{帽子|ぼうし}から{花|はな}を{取|と}り{出|だ}しました。'}])
fix('s.häxa.1', explanation={'sv': 'I gamla sagor är häxan ofta elak, men i moderna böcker kan hon vara den viktigaste personen i berättelsen. På påsk klär svenska barn ut sig till häxor.',
    'ja': '{昔|むかし}のおとぎ{話|ばなし}では{魔女|まじょ}はたいてい{悪者|わるもの}ですが、{最近|さいきん}の{本|ほん}では{物語|ものがたり}のいちばん{大切|たいせつ}な{人物|じんぶつ}のこともあります。スウェーデンでは、イースターに{子|こ}どもたちが{魔女|まじょ}の{仮装|かそう}をします。'})

reading = ('Världar som inte finns', [
 'Fantasy och science fiction är två genrer som ofta står på samma hylla i bokhandeln. Båda handlar om världar som inte finns. Men det finns en viktig skillnad: fantasy bygger på magi, medan science fiction bygger på teknik och vetenskap, även om tekniken inte finns ännu.',
 'I fantasy finns det trollkarlar och häxor som kan använda magi, och ofta också drakar. En känd svensk fantasy är Bröderna Lejonhjärta av Astrid Lindgren från 1973. Där kommer två bröder till landet Nangijala och måste slåss mot en farlig drake.',
 'I science fiction kan en tidsmaskin ta människor bakåt eller framåt i tiden. En av de första romanerna om en tidsresa skrevs av H. G. Wells 1895. Andra berättelser handlar om en parallellvärld, en värld som liknar vår egen men där något har gått annorlunda.',
 'Science fiction handlar också ofta om samhället. En utopi visar ett samhälle där allt är bra, och en dystopi visar ett samhälle där allt har gått fel. Kallocain av Karin Boye från 1940 är en känd svensk dystopi, där staten kontrollerar till och med människornas tankar.',
 'En vanlig berättelse i genren är att någon från en annan planet kommer för att invadera jorden. Sådana berättelser säger ofta mer om rädslor i vår egen tid än om framtiden.',
 ], [
 ch('q1', 'detail', 'Vad är den viktigaste skillnaden mellan fantasy och science fiction, enligt texten?', ['Fantasy bygger på magi, science fiction på teknik', 'Fantasy är alltid för barn', 'Science fiction har alltid drakar', 'Fantasy handlar bara om framtiden'],
    'Men det finns en viktig skillnad: fantasy bygger på magi, medan science fiction bygger på teknik och vetenskap, även om tekniken inte finns ännu.',
    'ファンタジーは{魔法|まほう}、SFは{技術|ぎじゅつ}と{科学|かがく}にもとづいています。'),
 ch('q2', 'usage', 'Vad är en dystopi?', ['En berättelse om ett samhälle där allt har gått fel', 'En berättelse om ett perfekt samhälle', 'En maskin för att resa i tiden', 'En värld med drakar'],
    'En utopi visar ett samhälle där allt är bra, och en dystopi visar ett samhälle där allt har gått fel.',
    'すべてが{悪|わる}くなった{社会|しゃかい}を{描|えが}く{物語|ものがたり}です。'),
 tf('q3', 'detail', 'Bröderna Lejonhjärta är en roman om en tidsresa.', False,
    'Där kommer två bröder till landet Nangijala och måste slåss mot en farlig drake.',
    'タイムトラベルではなく、{兄弟|きょうだい}がナンギヤラの{国|くに}で{竜|りゅう}と{戦|たたか}う{話|はなし}です。'),
 ch('q4', 'usage', 'Vad är en parallellvärld?', ['En värld som liknar vår men där något har gått annorlunda', 'En värld långt bort i rymden', 'En värld i det gamla Grekland', 'En värld under havet'],
    'Andra berättelser handlar om en parallellvärld, en värld som liknar vår egen men där något har gått annorlunda.',
    '{私|わたし}たちの{世界|せかい}に{似|に}ているけれど、{何|なに}かが{違|ちが}う{世界|せかい}です。'),
 tf('q5', 'inference', 'Berättelser om att jorden invaderas handlar bara om framtiden.', False,
    'Sådana berättelser säger ofta mer om rädslor i vår egen tid än om framtiden.',
    'こうした{物語|ものがたり}は、{未来|みらい}よりも{今|いま}の{時代|じだい}の{不安|ふあん}を{表|あらわ}していることが{多|おお}いです。'),
 ])
conv = ('Ni pratar om fantasy och science fiction.', ['Har du läst eller sett någon fantasy eller science fiction? Vilken?', 'Om du hade en tidsmaskin, vart skulle du resa?', 'Hur skulle en utopi se ut för dig?', 'Finns det häxor eller trollkarlar i sagor från ditt land?'])
fo(231, 'fantasy-och-science-fiction', 'Fantasy och science fiction', 'ファンタジーとSF',
   'Du lär dig beskriva och jämföra två genrer som handlar om världar som inte finns, och förklara vad en berättelse om framtiden kan säga om vår egen tid.',
   '{現実|げんじつ}にない{世界|せかい}を{描|えが}く{二|ふた}つのジャンルを{説明|せつめい}して{比|くら}べ、{未来|みらい}の{物語|ものがたり}が{私|わたし}たちの{時代|じだい}について{何|なに}を{語|かた}るかを{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['litteratur', 'böcker', 'fantasy'], factSources=[
   ('Astrid Lindgrens Bröderna Lejonhjärta kom ut 1973.', 'Nationalencyklopedin', 'aldrig'),
   ('H. G. Wells roman The Time Machine kom ut 1895.', 'Nationalencyklopedin', 'aldrig'),
   ('Karin Boyes roman Kallocain kom ut 1940.', 'Nationalencyklopedin', 'aldrig')])
