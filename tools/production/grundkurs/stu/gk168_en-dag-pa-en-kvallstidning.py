import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from gk import *
fix('s.löpsedel.1', defSv='Ett stort papper med dagens viktigaste rubrik från en kvällstidning, som sitter utanför butiker.',
 explanation={
 'sv': 'En löpsedel är ett stort papper med en eller två stora rubriker från dagens kvällstidning. Den sitter utanför butiker och ska få folk att köpa tidningen. Löpsedlar finns nästan bara i Sverige och några andra länder i norra Europa. Rubrikerna är ofta korta och starka.',
 'ja': '「löpsedel」は、その{日|ひ}のタブロイド{紙|し}の{大|おお}きな{見出|みだ}しを{一|ひと}つか{二|ふた}つ{書|か}いた、{大|おお}きな{紙|かみ}のポスターです。{店|みせ}の{外|そと}に{貼|は}られ、{新聞|しんぶん}を{買|か}ってもらうためのものです。ほとんどスウェーデンと{北|きた}ヨーロッパのいくつかの{国|くに}にしかありません。{見出|みだ}しは{短|みじか}く、インパクトのあるものが{多|おお}いです。'})
fix('s.omvänd-pyramid.1', defSv='Ett sätt att skriva nyheter där det viktigaste kommer först och det minst viktiga sist.',
 defJa='いちばん{大事|だいじ}なことを{最初|さいしょ}に、いちばん{大事|だいじ}でないことを{最後|さいご}に{書|か}くニュースの{書|か}き{方|かた}。',
 explanation={
 'sv': 'En omvänd pyramid är en form som står på spetsen: bred upptill och smal nedtill. När man skriver nyheter betyder det att rubriken och ingressen säger det viktigaste, och att brödtexten sedan berättar mer, med det minst viktiga sist. Den som bara läser början ska ändå förstå nyheten.',
 'ja': '「omvänd pyramid」は、{先|さき}を{下|した}にして{立|た}てた、{上|うえ}が{広|ひろ}く{下|した}が{細|ほそ}い{逆|ぎゃく}ピラミッドの{形|かたち}です。ニュースを{書|か}くときには、{見出|みだ}しとリード{文|ぶん}でいちばん{大事|だいじ}なことを{言|い}い、そのあと{本文|ほんぶん}でさらに{詳|くわ}しく{伝|つた}え、いちばん{大事|だいじ}でないことを{最後|さいご}に{書|か}く{書|か}き{方|かた}を{言|い}います。{最初|さいしょ}だけ{読|よ}んだ{人|ひと}にもニュースがわかるようにするためです。'})
fix('s.nyhetschef.1', explanation={
 'sv': 'Nyhetschefen leder arbetet med dagens nyheter. Hen bestämmer vilka nyheter redaktionen ska arbeta mest med och vilka reportrar och fotografer som ska göra vad. På en stor redaktion finns det ofta en nyhetschef på dagen och en på natten.',
 'ja': '「nyhetschef」は、その{日|ひ}のニュースの{仕事|しごと}をまとめる{人|ひと}です。{編集部|へんしゅうぶ}がどのニュースに{一番|いちばん}{力|ちから}を{入|い}れるか、どのレポーターやカメラマンが{何|なに}をするかを{決|き}めます。{大|おお}きな{編集部|へんしゅうぶ}には、よく{昼|ひる}の{担当|たんとう}と{夜|よる}の{担当|たんとう}がいます。'})
reading = ('En dag på en kvällstidning', [
 'Klockan sju på morgonen har redaktionen sitt första möte. Nyhetschefen Lena bestämmer vad som ska göras i dag. En brand i ett stort hus i natt blir dagens viktigaste nyhet. Lena skickar en reporter och en fotograf till platsen.',
 'Reportern Omar pratar med polisen och med människor som bor i huset. Fotografen tar bilder av huset och av människorna utanför. Efter två timmar skickar de text och bilder till redaktionen.',
 'Omar skriver texten som en omvänd pyramid. Det viktigaste står först: vad som har hänt, var och när. Sedan berättar han mer om branden, och det minst viktiga står sist. Redaktören Per läser texten och gör den lite kortare. I papperstidningen får den fyra spalter på sidan sex.',
 'Nyhetschefen och redaktören skriver också dagens löpsedel. Rubriken ska vara kort och lockande, så att folk vill köpa tidningen. På nyhetssajten vill de att många ska klicka. Men Per säger nej till en rubrik som lovar mer än texten ger. – Det är klickbete, säger han.',
 'På eftermiddagen kommer chefredaktören till mötet. Hon har det sista ordet om vad tidningen publicerar. I dag är hon nöjd: texten är bra, och den är sann.'],
 [ch('q1', 'detail', 'Vem bestämmer på morgonen vad redaktionen ska göra?', ['Nyhetschefen', 'Fotografen', 'Reportern', 'En läsare'],
     'Nyhetschefen Lena bestämmer vad som ska göras i dag.', 'ニュース{担当|たんとう}デスクのレーナが、その{日|ひ}に{何|なに}をするかを{決|き}めます。'),
  ch('q2', 'usage', 'Vad står först i en text som är skriven som en omvänd pyramid?', ['Det viktigaste', 'Det minst viktiga', 'En bild', 'Namnet på reportern'],
     'Det viktigaste står först: vad som har hänt, var och när.', 'いちばん{大事|だいじ}なこと、つまり{何|なに}が、どこで、いつ{起|お}きたかが{最初|さいしょ}に{来|き}ます。'),
  tf('q3', 'detail', 'Texten om branden får fyra spalter i papperstidningen.', True,
     'I papperstidningen får den fyra spalter på sidan sex.', '{紙|かみ}の{新聞|しんぶん}では、6ページに4{段|だん}で{載|の}ります。'),
  tf('q4', 'inference', 'Per vill ha rubriker som lovar mer än texten ger.', False,
     'Men Per säger nej till en rubrik som lovar mer än texten ger.', 'ペールは、{記事|きじ}の{内容|ないよう}より{大|おお}げさな{見出|みだ}しを{断|ことわ}ります。'),
  ch('q5', 'usage', 'Varför ska rubriken på löpsedeln vara lockande?', ['Så att folk vill köpa tidningen', 'Så att den blir lång', 'Så att reportern blir känd', 'Så att polisen läser den'],
     'Rubriken ska vara kort och lockande, så att folk vill köpa tidningen.', '{人|ひと}が{新聞|しんぶん}を{買|か}いたくなるように、{見出|みだ}しは{短|みじか}く{魅力的|みりょくてき}でなければなりません。')])
conv = ('Ni pratar om hur nyheter görs och om rubriker.',
 ['Vilket arbete på en redaktion skulle du helst vilja ha? Varför?', 'Finns det något som liknar löpsedlar i Japan?',
  'Klickar du ofta på lockande rubriker? Hur känner du igen klickbete?', 'Varför tror du att nyheter skrivs som en omvänd pyramid?'])
gk(168, 'en-dag-pa-en-kvallstidning', 'En dag på en kvällstidning', '{夕刊紙|ゆうかんし}の{一日|いちにち}',
   'Lär dig vem som gör vad på en redaktion, hur en nyhetstext byggs upp och vad som skiljer en bra rubrik från en som bara vill få dig att klicka.',
   '{編集部|へんしゅうぶ}で{誰|だれ}が{何|なに}をするのか、ニュース{記事|きじ}がどのように{組|く}み{立|た}てられるのか、そしてよい{見出|みだ}しとクリックさせるだけの{見出|みだ}しの{違|ちが}いを{学|まな}びます。',
   'B2', reading, conv, tags=['medier', 'nyheter', 'journalistik'])
