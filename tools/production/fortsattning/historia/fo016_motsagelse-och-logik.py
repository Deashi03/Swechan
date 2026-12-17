import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fo import *

fix('s.självmotsägelse.1', examples=[{'sv': '”Ingenting är sant” är en självmotsägelse.', 'ja': '「{本当|ほんとう}のことは{何|なに}もない」は{自己矛盾|じこむじゅん}です。'},
    {'sv': 'Att säga ”jag ljuger alltid” är en självmotsägelse.', 'ja': '「{私|わたし}はいつもうそをつく」と{言|い}うのは{自己矛盾|じこむじゅん}です。'}],
    explanation={'sv': 'I en självmotsägelse säger man emot sig själv i samma mening eller samma resonemang. Om någon säger att ingenting är sant, påstår hen ju att just det är sant. Därför kan påståendet inte vara sant.',
    'ja': '「självmotsägelse」では、{同|おな}じ{文|ぶん}や{同|おな}じ{推論|すいろん}の{中|なか}で{自分|じぶん}に{反対|はんたい}することを{言|い}っています。「{本当|ほんとう}のことは{何|なに}もない」と{言|い}う{人|ひと}は、まさにそのことが{本当|ほんとう}だと{主張|しゅちょう}しています。ですから、この{主張|しゅちょう}は{正|ただ}しくありえません。'})
fix('s.motsägelsefull.1', examples=[{'sv': 'Hans berättelse för polisen var motsägelsefull.', 'ja': '{彼|かれ}が{警察|けいさつ}にした{話|はなし}は{矛盾|むじゅん}だらけでした。'},
    {'sv': 'Tidningarna gav motsägelsefulla uppgifter om olyckan.', 'ja': '{新聞|しんぶん}は、その{事故|じこ}について{矛盾|むじゅん}した{情報|じょうほう}を{伝|つた}えました。'}])
fix('s.oförenlig.1', explanation={'sv': 'Två saker som är oförenliga står emot varandra, så att man måste välja en av dem. Man säger att något är oförenligt med något annat: Det han gör är oförenligt med reglerna. Motsatsen är förenlig.',
    'ja': '「oförenlig」な{二|ふた}つのものは{互|たが}いに{対立|たいりつ}していて、どちらか{一方|いっぽう}を{選|えら}ばなければなりません。「oförenligt med（〜と{両立|りょうりつ}しない）」と{言|い}います：「Det han gör är oförenligt med reglerna.（{彼|かれ}のしていることは{規則|きそく}に{反|はん}している）」。{反対|はんたい}は「förenlig」です。'})
fix('s.utesluta-varandra.1', examples=[{'sv': 'Att vara hemma och att vara på jobbet samtidigt utesluter varandra.', 'ja': '{家|いえ}にいることと{同時|どうじ}に{職場|しょくば}にいることは{両立|りょうりつ}しません。'},
    {'sv': 'Att vara snäll och att vara bestämd utesluter inte varandra.', 'ja': '{優|やさ}しいこととしっかりしていることは、{両立|りょうりつ}しないわけではありません。'}])

reading = ('Kan något vara både sant och falskt?', [
 'Logik är läran om hur man tänker rätt. En av de viktigaste reglerna kommer från Aristoteles: något kan inte både vara och inte vara på samma sätt och samtidigt. Två påståenden som motsäger varandra kan alltså inte båda vara sanna. Om en teori innehåller en motsägelse, måste något i den vara fel.',
 'Karin ger ett exempel från vardagen. Johan säger att han aldrig äter kött, men på lunchen äter han korv. – Det är inkonsekvent, säger Sara. Att aldrig äta kött och att äta korv utesluter varandra. Johan skrattar och säger att korven inte innehöll något kött alls. Då är hans påståenden inte oförenliga längre, utan helt förenliga.',
 'Sedan skriver Karin en mening på tavlan: ”Den här meningen är falsk.” Om meningen är sann, så är den falsk. Om den är falsk, så är den sann. Det är ett känt problem, och det är redan över två tusen år gammalt. Den ser enkel ut, men filosofer har diskuterat den länge.',
 '– Vissa påståenden är självmotsägelser, säger Karin. Om någon säger ”Jag kan inte säga ett enda ord på svenska” på perfekt svenska, så motsäger hen sig själv. Och en motsägelsefull berättelse, där olika delar säger olika saker, är sällan trovärdig.',
 'Till sist talar klassen om tankefel. Om man följer en tanke som är ologisk, kan man komma fram till något som inte alls är rimligt. Men om man tänker logiskt och konsekvent, blir slutsatserna oftast rimliga. – Logiken visar inte vad som är sant i världen, säger Karin, men den visar vad som hänger ihop.',
 ], [
 ch('q1', 'detail', 'Vilken regel kommer från Aristoteles enligt texten?', ['Något kan inte både vara och inte vara på samma sätt och samtidigt', 'Alla påståenden är både sanna och falska', 'Alla meningar på en tavla är falska', 'Man ska aldrig äta kött'],
    'En av de viktigaste reglerna kommer från Aristoteles: något kan inte både vara och inte vara på samma sätt och samtidigt.', '{同|おな}じ{意味|いみ}で{同時|どうじ}に「ある」と「ない」は{成|な}り{立|た}たない、という{規則|きそく}です（{矛盾律|むじゅんりつ}）。'),
 ch('q2', 'inference', 'Varför var Johans påståenden inte oförenliga till sist?', ['Korven innehöll inget kött', 'Han åt ingen lunch', 'Sara hade fel om honom', 'Han ändrade sin åsikt'],
    'Johan skrattar och säger att korven inte innehöll något kött alls.', 'ソーセージが{肉|にく}ではなかったので、{矛盾|むじゅん}がなくなりました。'),
 tf('q3', 'detail', 'Meningen på tavlan är ny och kommer från Karin själv.', False,
    'Det är ett känt problem, och det är redan över två tusen år gammalt.', 'この{問題|もんだい}は2000{年|ねん}{以上|いじょう}{前|まえ}からあります。'),
 ch('q4', 'usage', 'Varför motsäger sig personen själv i Karins exempel?', ['Hen säger på perfekt svenska att hen inte kan svenska', 'Hen ljuger om sitt namn', 'Hen talar japanska', 'Hen säger samma sak två gånger'],
    'Om någon säger ”Jag kan inte säga ett enda ord på svenska” på perfekt svenska, så motsäger hen sig själv.', '{完璧|かんぺき}なスウェーデン{語|ご}で「スウェーデン{語|ご}は{一言|ひとこと}も{話|はな}せない」と{言|い}っているからです。'),
 tf('q5', 'inference', 'Enligt Karin kan logiken visa vad som hänger ihop, men inte vad som är sant i världen.', True,
    'Logiken visar inte vad som är sant i världen, säger Karin, men den visar vad som hänger ihop.', '{論理|ろんり}が{示|しめ}すのは、{何|なに}がつじつまが{合|あ}うかということです。'),
 ])
conv = ('Ni letar efter motsägelser och paradoxer i vardagen.', ['Kan du ge ett exempel på en paradox från ditt eget liv?', 'Är det alltid dåligt att vara inkonsekvent?', 'Vilka saker verkar utesluta varandra men gör det inte?', 'Vilka tankefel tror du att du själv gör ibland?'])
fo(16, 'motsagelse-och-logik', 'Motsägelser och logik', '{矛盾|むじゅん}と{論理|ろんり}',
   'Lär dig varför två påståenden som motsäger varandra inte båda kan vara sanna, hur man hittar en självmotsägelse och hur logiskt och konsekvent tänkande hjälper dig att upptäcka tankefel.',
   '{互|たが}いに{矛盾|むじゅん}する{二|ふた}つの{主張|しゅちょう}がなぜ{両方|りょうほう}とも{正|ただ}しいことはありえないのか、{自己矛盾|じこむじゅん}をどう{見|み}つけるか、そして{論理的|ろんりてき}で{一貫|いっかん}した{考|かんが}え{方|かた}が{考|かんが}え{違|ちが}いに{気|き}づくのにどう{役立|やくだ}つかを{学|まな}びます。',
   'B2', reading, conv, tags=['filosofi', 'tänkande', 'logik'])
