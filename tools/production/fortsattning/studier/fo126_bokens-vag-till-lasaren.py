import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fo import *
fix('s.bästsäljare.1', examples=[{'sv': 'Bästsäljarna står längst fram i affären.', 'ja': 'ベストセラーは{店|みせ}のいちばん{前|まえ}に{置|お}いてあります。'}])
fix('s.deckare.1', defSv='En spännande roman eller film där någon försöker ta reda på vem som har begått ett brott, ofta vem som har dödat en människa.',
    defJa='{誰|だれ}が{犯罪|はんざい}を{犯|おか}したのか、たいていは{誰|だれ}が{人|ひと}を{殺|ころ}したのかを{突|つ}き{止|と}めようとする、はらはらする{小説|しょうせつ}や{映画|えいが}。')
fix('s.deckare.2', defSv='En person som arbetar med att ta reda på vem som har begått ett brott.',
    defJa='{誰|だれ}が{犯罪|はんざい}を{犯|おか}したのかを{調|しら}べる{仕事|しごと}をする{人|ひと}。{探偵|たんてい}。')
fix('s.thriller.1', explanation={
    'sv': 'I en thriller är tempot högt och faran stor, till exempel när någon jagas. I en deckare är det viktigaste att ta reda på vem som är skyldig. Många böcker är både och.',
    'ja': 'スリラーでは{展開|てんかい}が{速|はや}く、{誰|だれ}かが{追|お}われるなど{危険|きけん}が{大|おお}きいのが{特徴|とくちょう}です。{推理小説|すいりしょうせつ}では、{誰|だれ}が{犯人|はんにん}かを{突|つ}き{止|と}めることがいちばん{大切|たいせつ}です。{両方|りょうほう}の{特徴|とくちょう}をもつ{本|ほん}もたくさんあります。'})
fix('s.rysare.1', explanation={
    'sv': 'En rysare får läsaren att bli kall av rädsla, och ofta händer det saker som inte går att förklara. En thriller är spännande men behöver inte ha något övernaturligt.',
    'ja': '「rysare」は、{読者|どくしゃ}が{恐怖|きょうふ}で{寒|さむ}けを{感|かん}じるような{作品|さくひん}で、{説明|せつめい}できないことがよく{起|お}こります。スリラーははらはらしますが、{超自然的|ちょうしぜんてき}なものが{出|で}てくるとは{限|かぎ}りません。'})
reading = ('Bokens väg till läsaren', [
 'Innan en roman hamnar i bokhandeln har den gått en lång väg. Författaren skickar sitt manus till ett förlag. Förlaget läser många manus och väljer bara några få. Om förlaget tror på boken, betalar det författaren och ger ut boken.',
 'Vissa böcker blir bästsäljare. I Sverige är deckare en av de genrer som flest läser. I en deckare försöker en polis eller någon annan ta reda på vem som har begått ett brott. En thriller är ännu mer spännande: huvudpersonen är i fara, och läsaren undrar hela tiden vad som ska hända. En rysare är gjord för att göra läsaren rädd.',
 'En spännande bok kan man inte lägga ifrån sig. Då sträckläser man den, ibland till långt in på natten. Andra böcker läser man lite i taget, till exempel en tegelsten på 900 sidor som tar flera veckor.',
 'Många svenskar läser i en bokcirkel. Alla läser samma bok, och sedan träffas man och pratar om den. Det intressanta är ofta att läsupplevelsen blir så olika. En person tyckte att boken var gripande, en annan tyckte att den var tråkig.',
 'Svenska deckare har blivit kända i många länder och har översatts till en mängd språk. Därför vet många i andra länder mer om svenska deckare än om annan svensk litteratur.'],
 [ch('q1', 'detail', 'Vad gör förlaget om det tror på en bok?', ['Det ger ut boken och betalar författaren', 'Det skriver om boken själv', 'Det skickar tillbaka manuset', 'Det startar en bokcirkel'],
     'Om förlaget tror på boken, betalar det författaren och ger ut boken.', '{出版社|しゅっぱんしゃ}は{本|ほん}に{期待|きたい}できると{思|おも}えば、それを{出版|しゅっぱん}して{作家|さっか}にお{金|かね}を{払|はら}います。'),
  tf('q2', 'detail', 'En rysare ska göra läsaren rädd.', True,
     'En rysare är gjord för att göra läsaren rädd.', 'ホラー{小説|しょうせつ}は{読者|どくしゃ}を{怖|こわ}がらせるために{作|つく}られています。'),
  ch('q3', 'usage', 'Vilket ord passar? En mycket tjock bok kallas på skämt en …', ['tegelsten', 'deckare', 'bokcirkel', 'bästsäljare'],
     'Andra böcker läser man lite i taget, till exempel en tegelsten på 900 sidor som tar flera veckor.', 'とても{分厚|ぶあつ}い{本|ほん}は、{冗談|じょうだん}で「tegelsten（れんが）」と{呼|よ}ばれます。'),
  tf('q4', 'inference', 'Alla i en bokcirkel brukar tycka likadant om boken.', False,
     'Det intressanta är ofta att läsupplevelsen blir så olika.', '{同|おな}じ{本|ほん}でも、{人|ひと}によって{読書体験|どくしょたいけん}はとても{違|ちが}います。'),
  ch('q5', 'inference', 'Varför sträckläser man en bok?', ['Den är så spännande att man inte kan sluta', 'Den är en tegelsten', 'Den är tråkig', 'Förlaget vill det'],
     'En spännande bok kan man inte lägga ifrån sig.', 'はらはらする{本|ほん}は{途中|とちゅう}でやめられないので、{一気|いっき}に{読|よ}んでしまいます。')])
conv = ('Ni pratar om böcker och läsvanor.',
 ['Har du sträckläst en bok någon gång? Vilken?', 'Tycker du om deckare, thrillers eller rysare? Varför?',
  'Skulle du vilja vara med i en bokcirkel på svenska?', 'Vilken japansk bästsäljare skulle du rekommendera för svenska läsare?'])
fo(126, 'bokens-vag-till-lasaren', 'Bokens väg till läsaren', '{本|ほん}が{読者|どくしゃ}に{届|とど}くまで',
   'Lär dig förstå hur en bok blir till och når läsarna, och tala om spännande genrer och om hur du själv läser.',
   '{本|ほん}がどのように{作|つく}られて{読者|どくしゃ}に{届|とど}くかを{理解|りかい}し、はらはらするジャンルや{自分|じぶん}の{読|よ}み{方|かた}について{話|はな}せるようになります。',
   'B1', reading, conv, tags=['litteratur', 'böcker', 'läsning'])
