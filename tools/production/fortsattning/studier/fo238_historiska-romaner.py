import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fo import *

fix('s.historisk-roman.1', examples=[{'sv': 'Vilhelm Moberg skrev en historisk roman om 1800-talets Småland.', 'ja': 'ヴィルヘルム・モーベリは、1800{年代|ねんだい}のスモーランドを{描|えが}いた{歴史小説|れきししょうせつ}を{書|か}きました。'}])
fix('s.epok.1', examples=[{'sv': 'Romanen skildrar en epok då Sverige var ett fattigt land.', 'ja': 'その{小説|しょうせつ}は、スウェーデンが{貧|まず}しい{国|くに}だった{時代|じだい}を{描|えが}いています。'},
    {'sv': 'Medeltiden och 1800-talet är två olika epoker.', 'ja': '{中世|ちゅうせい}と1800{年代|ねんだい}は、{二|ふた}つの{異|こと}なる{時代|じだい}です。'}],
    explanation={'sv': 'Epok är ett lite finare ord än tid eller period och används om stora delar av historien. När något är så viktigt att det börjar en ny tid säger man att det gör epok. Ordet är vanligt i texter om historia och litteratur.',
    'ja': '「epok」は「tid（{時代|じだい}）」や「period（{期間|きかん}）」より{少|すこ}しかたい{言葉|ことば}で、{歴史|れきし}の{大|おお}きな{区切|くぎ}りに{使|つか}います。{何|なに}かが{新|あたら}しい{時代|じだい}を{開|ひら}くほど{重要|じゅうよう}なときは「göra epok（{画期的|かっきてき}である）」と{言|い}います。{歴史|れきし}や{文学|ぶんがく}についての{文章|ぶんしょう}によく{出|で}てきます。'})
fix('s.tidstrogen.1', explanation={'sv': 'En tidstrogen roman har inga fel: ingen har armbandsur på vikingatiden. Författaren måste veta mycket om tiden för att lyckas med det. Ordet används om böcker, filmer, kläder och hus.',
    'ja': '{時代考証|じだいこうしょう}に{忠実|ちゅうじつ}な{小説|しょうせつ}には{間違|まちが}いがなく、ヴァイキング{時代|じだい}に{腕時計|うでどけい}をしている{人|ひと}はいません。そうするためには、{作家|さっか}はその{時代|じだい}についてよく{知|し}っていなければなりません。{本|ほん}、{映画|えいが}、{服|ふく}、{家|いえ}などについて{使|つか}います。'})
fix('s.anakronism.1', defSv='Något som inte passar i den tid som det placeras i, till exempel en klocka i en film om vikingatiden.',
    defJa='{置|お}かれた{時代|じだい}に{合|あ}わないもの。たとえば、ヴァイキング{時代|じだい}の{映画|えいが}に{出|で}てくる{時計|とけい}。',
    explanation={'sv': 'En anakronism är ett fel i tiden: en sak, ett ord eller en idé som hör till en annan tid. Den kan finnas i filmer, böcker och bilder. Forskare talar också om anakronismer när någon tror att människor förr tänkte som vi gör i dag. Ordet kan även betyda något som är gammaldags och inte passar i vår tid.',
    'ja': '「anakronism」は{時代|じだい}の{誤|あやま}りで、{別|べつ}の{時代|じだい}のもの、{言葉|ことば}、{考|かんが}えが{入|はい}り{込|こ}んでいることです。{映画|えいが}、{本|ほん}、{絵|え}などに{見|み}られます。{昔|むかし}の{人|ひと}も{今|いま}の{私|わたし}たちと{同|おな}じように{考|かんが}えていたと{思|おも}い{込|こ}むことも、{歴史家|れきしか}はアナクロニズムと{呼|よ}びます。{古|ふる}くさくて{今|いま}の{時代|じだい}に{合|あ}わないもの、という{意味|いみ}もあります。'})

reading = ('Utvandrarna i bokcirkeln', [
 'Bokcirkeln på biblioteket har bestämt sig för att läsa en historisk roman. Karin föreslår Utvandrarna av Vilhelm Moberg. Den första delen kom ut 1949, och serien har fyra romaner. Det är alltså ingen trilogi, utan ett verk i fyra delar.',
 'Romanerna skildrar en epok då många svenskar var fattiga. Kristina och Karl Oskar lämnar Småland och reser till Nordamerika på 1850-talet. De blir utvandrare, som mer än en miljon andra svenskar mellan 1850 och 1930.',
 'Moberg gjorde mycket research. Han läste gamla brev och andra källor och reste själv i USA. Romanerna bygger på verkliga händelser, men Kristina och Karl Oskar är fiktiva personer, inte historiska personer.',
 'Yuki tycker att boken är tidstrogen: språket och vardagen känns äkta, och hon hittar ingen enda anakronism. Johan har läst Röde Orm, en historisk roman om vikingatiden. – Den är rolig, men kanske inte lika trovärdig, säger han.',
 'Yuki berättar om japanska historiska romaner om Japan på 1600-talet. Hon gillar mest släktkrönikor, där man följer samma familj i hundra år. – En bra roman kan levandegöra historien och fånga tidsandan, säger Karin. Det kan inte alltid en lärobok.',
 ], [
 ch('q1', 'detail', 'Hur många romaner finns det i serien Utvandrarna?', ['Fyra', 'Två', 'Tre', 'Fem'],
    'Den första delen kom ut 1949, och serien har fyra romaner. Det är alltså ingen trilogi, utan ett verk i fyra delar.',
    'シリーズには4{冊|さつ}の{小説|しょうせつ}があります。', correct=0),
 ch('q2', 'detail', 'Vart reser Kristina och Karl Oskar?', ['Till Nordamerika', 'Till Japan', 'Till Stockholm', 'Till Norge'],
    'Kristina och Karl Oskar lämnar Småland och reser till Nordamerika på 1850-talet.',
    '{二人|ふたり}は1850{年代|ねんだい}に{北米|ほくべい}へ{渡|わた}ります。', correct=1),
 ch('q3', 'detail', 'Hur gjorde Moberg sin research?', ['Han läste gamla brev och reste i USA', 'Han frågade sina föräldrar', 'Han tittade på filmer', 'Han läste andra romaner'],
    'Han läste gamla brev och andra källor och reste själv i USA.',
    '{古|ふる}い{手紙|てがみ}などの{資料|しりょう}を{読|よ}み、{自分|じぶん}でもアメリカを{旅|たび}しました。', correct=0),
 tf('q4', 'detail', 'Kristina och Karl Oskar är historiska personer.', False,
    'Romanerna bygger på verkliga händelser, men Kristina och Karl Oskar är fiktiva personer, inte historiska personer.',
    'クリスティーナとカール・オスカルは{作家|さっか}が{作|つく}った{架空|かくう}の{人物|じんぶつ}です。'),
 tf('q5', 'inference', 'Karin tycker att romaner kan ge något som en lärobok inte alltid ger.', True,
    '– En bra roman kan levandegöra historien och fånga tidsandan, säger Karin. Det kan inte alltid en lärobok.',
    'カーリンは、{教科書|きょうかしょ}にはいつもできるとは{限|かぎ}らないことが{小説|しょうせつ}にはできると{考|かんが}えています。'),
 ])
conv = ('Ni pratar om historiska romaner och om hur man lär sig historia.', ['Har du läst en historisk roman eller sett en historisk film? Vilken?', 'Vilken epok skulle du helst vilja läsa om?', 'Är det viktigt att en historisk roman är tidstrogen? Varför?', 'Vilken historisk person från ditt land skulle passa i en roman?'])
fo(238, 'historiska-romaner', 'Historiska romaner', '{歴史小説|れきししょうせつ}',
   'Du lär dig tala om historiska romaner: hur en författare blandar verkliga händelser och påhittade personer, varför research och källor behövs och hur en bok kan ge en levande bild av en svunnen tid.',
   '{歴史小説|れきししょうせつ}について{話|はな}せるようになります。{作家|さっか}が{実際|じっさい}の{出来事|できごと}と{架空|かくう}の{人物|じんぶつ}をどのように{組|く}み{合|あ}わせるのか、なぜ{下調|したしら}べや{資料|しりょう}が{必要|ひつよう}なのか、そして{本|ほん}が{過|す}ぎ{去|さ}った{時代|じだい}をどのように{生|い}き{生|い}きと{伝|つた}えるのかを{学|まな}びます。',
   'B2', reading, conv, tags=['litteratur', 'böcker', 'historia'], factSources=[{'text': 'Vilhelm Mobergs romanserie om utvandrarna består av fyra romaner som kom ut 1949–1959.', 'source': 'Nationalencyklopedin, Vilhelm Moberg', 'checked': '2026-11-26', 'recheck': 'aldrig'}, {'text': 'Omkring 1,3 miljoner svenskar utvandrade till Nordamerika mellan 1850 och 1930.', 'source': 'Statistiska centralbyrån (SCB); Svenska Emigrantinstitutet', 'checked': '2026-11-26', 'recheck': 'aldrig'}, {'text': 'Frans G. Bengtssons Röde Orm, en roman om vikingatiden, kom ut i två delar 1941 och 1945.', 'source': 'Nationalencyklopedin, Röde Orm', 'checked': '2026-11-26', 'recheck': 'aldrig'}])
