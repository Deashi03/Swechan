import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fo import *

fix('s.allmängiltig.1', explanation={'sv': 'Något allmängiltigt beror inte på tid, plats eller person. Många menar att sanningar i matematiken är allmängiltiga: två plus två är fyra i alla länder. Om regler för vad som är rätt och fel är allmängiltiga är en stor fråga i filosofin.',
    'ja': '「allmängiltig」なものは、{時代|じだい}や{場所|ばしょ}や{人|ひと}によって{変|か}わりません。{数学|すうがく}の{真理|しんり}は{普遍的|ふへんてき}だと{考|かんが}える{人|ひと}が{多|おお}くいます。2+2はどの{国|くに}でも4です。{善悪|ぜんあく}についての{規則|きそく}が{普遍的|ふへんてき}かどうかは、{哲学|てつがく}の{大|おお}きな{問|と}いです。'})
fix('s.falsifiera.1', explanation={'sv': 'Att falsifiera är motsatsen till att verifiera. En filosof på 1900-talet menade att en vetenskaplig teori måste gå att falsifiera: det måste finnas något som skulle visa att den är fel. En teori som ingenting kan visa är fel, är enligt honom inte vetenskap. Ordet kan också betyda att förfalska.',
    'ja': '「falsifiera」は「verifiera（{検証|けんしょう}する）」の{反対|はんたい}です。20{世紀|せいき}のある{哲学者|てつがくしゃ}（カール・ポパー）は、{科学的|かがくてき}な{理論|りろん}は{反証|はんしょう}できなければならない、つまり{間違|まちが}いだと{示|しめ}すものがありうるはずだと{考|かんが}えました。{何|なに}によっても{間違|まちが}いだと{示|しめ}せない{理論|りろん}は、{彼|かれ}によれば{科学|かがく}ではありません。この{語|ご}には「{偽造|ぎぞう}する」という{意味|いみ}もあります。'})
fix('s.falsifiera.2', defSv='Göra en kopia av något och säga att det är originalet.')
fix('s.missuppfattning.1', explanation={'sv': 'En missuppfattning är en idé om hur något är, som inte stämmer. Den som har en missuppfattning vet ofta inte själv om det. Därför ställer lärare frågor: när en elev förklarar hur hen tänker, kan läraren upptäcka missuppfattningar och rätta dem. När två personer förstår varandra fel i ett samtal, säger man hellre att de har missförstått varandra.',
    'ja': '「missuppfattning」は、ものごとについての{正|ただ}しくない{考|かんが}えです。{本人|ほんにん}は{気|き}づいていないことが{多|おお}いです。そのため{先生|せんせい}は{質問|しつもん}をします。{生徒|せいと}が{自分|じぶん}の{考|かんが}えを{説明|せつめい}すると、{先生|せんせい}は{誤解|ごかい}を{見|み}つけて{直|なお}すことができます。{会話|かいわ}の{中|なか}で{二人|ふたり}が{互|たが}いを{誤解|ごかい}したときは、「missförstå（{誤解|ごかい}する）」という{動詞|どうし}のほうがよく{使|つか}われます。'})
fix('s.villfarelse.1', defSv='En uppfattning som inte stämmer, men som många har trott på länge.')
fix('s.tankeexperiment.1', explanation={'sv': 'Ett tankeexperiment sker bara i huvudet. Man tänker sig en situation som ofta är omöjlig eller för dyr att pröva på riktigt, och frågar vad som skulle hända. Både filosofer och forskare använder tankeexperiment för att upptäcka problem i en teori.',
    'ja': '{思考実験|しこうじっけん}は{頭|あたま}の{中|なか}だけで{行|おこな}います。{実際|じっさい}に{試|ため}すのが{不可能|ふかのう}だったり{費用|ひよう}がかかりすぎたりする{状況|じょうきょう}を{思|おも}い{描|えが}き、{何|なに}が{起|お}こるかを{問|と}います。{哲学者|てつがくしゃ}も{科学者|かがくしゃ}も、{理論|りろん}の{問題|もんだい}を{見|み}つけるために{思考実験|しこうじっけん}を{使|つか}います。'})

reading = ('Att pröva en idé', [
 'Hur vet vi att en idé är riktig? Ett sätt är att verifiera den, alltså visa att den verkligen stämmer. Man gör ett försök och ser om resultatet stämmer överens med det som teorin säger. En filosof på 1900-talet menade att det är ännu viktigare att försöka falsifiera en teori, alltså visa att den är falsk.',
 'Ibland går det inte att göra ett riktigt försök. Då kan man göra ett tankeexperiment. Man tänker sig en situation och frågar vad som skulle hända. Ett tankeexperiment börjar ofta med orden: ”Tänk dig att …”',
 'Ett känt exempel kommer från Galilei. Aristoteles hade sagt att tunga saker faller fortare än lätta. Galilei bad läsaren att föreställa sig två stenar, en tung och en lätt, som är bundna ihop. Den lätta stenen borde bromsa den tunga, så att de faller långsammare. Men tillsammans är de tyngre än den tunga stenen ensam, så de borde falla fortare. Båda svaren kan inte vara sanna.',
 'Galilei drog slutsatsen att alla saker faller lika fort om luften inte bromsar dem. Aristoteles idé var alltså en villfarelse som många hade trott på i nästan två tusen år. Det är lätt att lita på kända tänkare och karismatiska lärare utan att pröva det de säger.',
 'Samma missuppfattning finns fortfarande hos många, eftersom en fjäder faller så långsamt. Men det beror på luften. Lagarna för hur saker faller är allmängiltiga, och de gäller även på månen. Där finns ingen luft, och när man har släppt en hammare och en fjäder samtidigt, har de landat samtidigt.',
 ], [
 ch('q1', 'detail', 'Vad betyder det att falsifiera en teori?', ['Att visa att den är falsk', 'Att visa att den stämmer', 'Att skriva en ny teori', 'Att göra ett tankeexperiment'],
    'En filosof på 1900-talet menade att det är ännu viktigare att försöka falsifiera en teori, alltså visa att den är falsk.',
    '「falsifiera」は、{理論|りろん}が{間違|まちが}っていることを{示|しめ}すことです。'),
 tf('q2', 'usage', 'För att göra ett tankeexperiment behöver man ett laboratorium.', False,
    'Man tänker sig en situation och frågar vad som skulle hända.',
    '{思考実験|しこうじっけん}は{頭|あたま}の{中|なか}で{状況|じょうきょう}を{思|おも}い{描|えが}くだけです。'),
 ch('q3', 'inference', 'Varför kunde Aristoteles idé inte stämma, enligt Galileis tankeexperiment?', ['Den gav två svar som inte båda kan vara sanna', 'Stenarna var för tunga', 'Luften var för tjock', 'Galilei hade inga stenar'],
    'Båda svaren kan inte vara sanna.',
    'アリストテレスの{考|かんが}えからは、{両方|りょうほう}は{正|ただ}しくありえない{二|ふた}つの{答|こた}えが{出|で}てきます。'),
 tf('q4', 'detail', 'Många trodde på Aristoteles idé i nästan två tusen år.', True,
    'Aristoteles idé var alltså en villfarelse som många hade trott på i nästan två tusen år.',
    'アリストテレスの{考|かんが}えは、{多|おお}くの{人|ひと}が2000{年|ねん}{近|ちか}く{信|しん}じてきた{誤|あやま}りでした。'),
 ch('q5', 'inference', 'Varför landade hammaren och fjädern samtidigt på månen?', ['Där finns ingen luft', 'Fjädern var tung', 'Hammaren var lätt', 'Månen är liten'],
    'Där finns ingen luft, och när man har släppt en hammare och en fjäder samtidigt, har de landat samtidigt.',
    '{月|つき}には{空気|くうき}がないので、{落|お}ちるものを{遅|おそ}くするものがありません。'),
 ])
conv = ('Ni pratar om hur man kan pröva om något är sant.',
 ['Har du haft en missuppfattning som du senare upptäckte?', 'Kan du tänka dig ett eget tankeexperiment?',
  'Varför litar vi ibland på karismatiska personer utan att pröva det de säger?', 'Finns det regler som är allmängiltiga, tycker du?'])
fo(28, 'att-prova-en-ide', 'Att pröva en idé', '{考|かんが}えを{検証|けんしょう}する',
   'Lär dig förklara hur man prövar om en teori stämmer, både med riktiga försök och med tankeexperiment, och varför gamla misstag kan leva kvar länge.',
   '{理論|りろん}が{正|ただ}しいかどうかを、{実際|じっさい}の{実験|じっけん}と{思考実験|しこうじっけん}の{両方|りょうほう}でどう{確|たし}かめるのか、そしてなぜ{古|ふる}い{誤|あやま}りが{長|なが}く{残|のこ}ることがあるのかを{説明|せつめい}できるようになります。',
   'C1', reading, conv, tags=['filosofi', 'vetenskap', 'kunskap'])
