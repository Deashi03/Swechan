import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fo import *
fix('s.ögonvittne.1', defSv='En person som själv har sett det som hände, till exempel en olycka.',
    defJa='たとえば{事故|じこ}など、{起|お}きたことを{自分|じぶん}の{目|め}で{見|み}た{人|ひと}。')
fix('s.faktagranska.1', explanation={
    'sv': 'Att faktagranska betyder att man kontrollerar om det som någon påstår är sant. Många tidningar faktagranskar till exempel vad politiker säger före ett val. Man letar efter källor, siffror och experter som kan visa om uppgiften stämmer.',
    'ja': '「faktagranska」は、{誰|だれ}かが{主張|しゅちょう}していることが{本当|ほんとう}かどうかを{確|たし}かめることです。たとえば{多|おお}くの{新聞|しんぶん}は、{選挙|せんきょ}の{前|まえ}に{政治家|せいじか}の{発言|はつげん}をファクトチェックします。{情報|じょうほう}が{正|ただ}しいかどうかを{示|しめ}す{情報源|じょうほうげん}、{数字|すうじ}、{専門家|せんもんか}を{探|さが}します。'})
fix('s.krönika.1', explanation={
    'sv': 'En krönika är mer personlig än en debattartikel. Den som skriver berättar ofta om något som hen själv har varit med om, fritt och med egen stil. En krönika vill inte alltid övertyga, utan kan också underhålla eller få läsaren att tänka. Krönika kan också betyda en berättelse om historien, där allt kommer i den ordning som det hände.',
    'ja': '「krönika」は{意見|いけん}{記事|きじ}よりも{個人的|こじんてき}な{文章|ぶんしょう}です。{書|か}き{手|て}はよく{自分|じぶん}の{体験|たいけん}から{始|はじ}めて、{自由|じゆう}に{自分|じぶん}らしい{文体|ぶんたい}で{書|か}きます。いつも{説得|せっとく}しようとするわけではなく、{楽|たの}しませたり{考|かんが}えさせたりすることもあります。{歴史上|れきしじょう}の{出来事|できごと}を{順番|じゅんばん}に{書|か}いた「{年代記|ねんだいき}」という{意味|いみ}もあります。'})
fix('s.krönikör.1', examples=[
    {'sv': 'Krönikören skriver om sin vardag med två små barn.', 'ja': 'そのコラムニストは、{小|ちい}さな{子|こ}ども{二人|ふたり}との{日常|にちじょう}について{書|か}いています。'},
    {'sv': 'Tidningen har fått en ny krönikör som skriver om sport.', 'ja': 'その{新聞|しんぶん}に、スポーツについて{書|か}く{新|あたら}しいコラムニストが{加|くわ}わりました。'}])
fix('s.essä.1', defSv='En längre personlig text där den som skriver resonerar fritt om ett ämne, till exempel en bok eller en idé.',
    explanation={
    'sv': 'En essä är längre än en krönika, och den som skriver tänker mer på djupet. Hen blandar egna erfarenheter med fakta och tankar från andra, och prövar en idé i stället för att bevisa den. En krönika är kortare och kommer regelbundet i samma tidning.',
    'ja': '「essä」は「krönika（コラム）」より{長|なが}く、じっくり{考|かんが}えて{書|か}かれた{文章|ぶんしょう}です。{書|か}き{手|て}は{自分|じぶん}の{経験|けいけん}に{事実|じじつ}やほかの{人|ひと}の{考|かんが}えを{交|ま}ぜて、ある{考|かんが}えを{証明|しょうめい}するのではなく、{試|ため}してみます。コラムはもっと{短|みじか}く、{同|おな}じ{新聞|しんぶん}に{定期的|ていきてき}に{載|の}ります。'})
reading = ('Personliga texter i tidningen', [
 'En nyhetsartikel ska vara saklig. Journalisten är ofta på plats där något har hänt och pratar med ett ögonvittne som såg allt. Innan texten kommer ut ska någon faktagranska den, så att alla uppgifter stämmer. Journalisten själv syns nästan aldrig i texten.',
 'På kultursidan och på andra sidor i tidningen finns också mer personliga texter. En krönika är en kort text där den som skriver berättar om något och säger vad hon tycker, ofta med humor. En krönikör skriver ofta varje vecka på samma plats i tidningen, och läsarna känner igen hennes stil.',
 'Många krönikor börjar med en anekdot, en liten rolig berättelse om något som har hänt på riktigt. Krönikören kanske berättar om ett samtal på bussen eller om ett misstag i affären. Sedan visar hon vad anekdoten säger om något större, till exempel om hur svenskar är mot människor som de inte känner.',
 'En essä är längre än en krönika. Skribenten blandar egna erfarenheter med fakta och tankar från andra och prövar en idé i stället för att bevisa den. En essä kan handla om en bok, om ensamhet eller om vad det betyder att ha två språk.',
 'Både krönikor och essäer skrivs ofta i jagform. Det gör texten personlig, men läsaren ska komma ihåg att det är en persons bild av världen och inte en nyhet.'],
 [ch('q1', 'detail', 'Varför ska någon faktagranska en nyhetsartikel?', ['Så att alla uppgifter stämmer', 'Så att texten blir roligare', 'Så att den blir längre', 'Så att journalisten syns mer'],
     'Innan texten kommer ut ska någon faktagranska den, så att alla uppgifter stämmer.', '{記事|きじ}が{出|で}る{前|まえ}に、すべての{情報|じょうほう}が{正|ただ}しいかをファクトチェックします。'),
  tf('q2', 'detail', 'En krönikör skriver ofta på samma plats i tidningen varje vecka.', True,
     'En krönikör skriver ofta varje vecka på samma plats i tidningen, och läsarna känner igen hennes stil.', 'コラムニストはよく{毎週|まいしゅう}{新聞|しんぶん}の{同|おな}じ{場所|ばしょ}に{書|か}き、{読者|どくしゃ}はその{文体|ぶんたい}を{知|し}っています。'),
  ch('q3', 'usage', 'Vilket ord passar? En liten rolig berättelse om något som har hänt på riktigt kallas en …', ['anekdot', 'essä', 'krönikör', 'kultursida'],
     'Många krönikor börjar med en anekdot, en liten rolig berättelse om något som har hänt på riktigt.', '{実際|じっさい}にあった{短|みじか}くておもしろい{話|はなし}は「anekdot（{逸話|いつわ}）」です。'),
  tf('q4', 'inference', 'En text i jagform visar alltid hur världen verkligen är.', False,
     'Det gör texten personlig, men läsaren ska komma ihåg att det är en persons bild av världen och inte en nyhet.', '{一人称|いちにんしょう}の{文章|ぶんしょう}は、ある{一人|ひとり}の{人|ひと}の{見方|みかた}であって、ニュースではありません。'),
  ch('q5', 'inference', 'Vad är en skillnad mellan en krönika och en essä?', ['En essä är längre', 'En krönika skrivs aldrig i jagform', 'En essä är alltid rolig', 'En krönika handlar bara om böcker'],
     'En essä är längre än en krönika.', 'エッセイはコラムより{長|なが}い{文章|ぶんしょう}です。')])
conv = ('Ni pratar om personliga texter i tidningar och på nätet.',
 ['Läser du någon krönikör regelbundet? Vad skriver hen om?', 'Vilken anekdot från ditt eget liv skulle passa i en krönika?',
  'Finns det något som liknar krönikor och essäer i japanska tidningar?', 'Om du skrev en essä, vilket ämne skulle du välja?'])
fo(46, 'kronikor-och-essaer', 'Krönikor och essäer', 'コラムとエッセイ',
   'Lär dig skilja mellan nyheter och personliga texter i tidningen och förstå hur en krönika och en essä är byggda.',
   '{新聞|しんぶん}のニュースと{個人的|こじんてき}な{文章|ぶんしょう}を{区別|くべつ}し、コラムとエッセイがどのように{組|く}み{立|た}てられているかを{理解|りかい}できるようになります。',
   'B2', reading, conv, tags=['litteratur', 'sakprosa', 'media'])
