import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fo import *
fix('s.köpvana.1', examples=[
 {'sv': 'Våra köpvanor har ändrats, och nu handlar vi mer på nätet.', 'ja': '{私|わたし}たちの{買|か}い{物|もの}の{習慣|しゅうかん}は{変|か}わり、{今|いま}はネットでもっと{買|か}うようになりました。'},
 {'sv': 'Under de senaste åren har många ändrat sina köpvanor.', 'ja': 'ここ{数年|すうねん}で、{多|おお}くの{人|ひと}が{買|か}い{物|もの}の{習慣|しゅうかん}を{変|か}えました。'}])
fix('s.köpstark.1', examples=[
 {'sv': 'Många äldre är en köpstark grupp.', 'ja': '{多|おお}くの{高齢者|こうれいしゃ}は、{購買力|こうばいりょく}のあるグループです。'},
 {'sv': 'Butiken vill locka köpstarka turister från Asien.', 'ja': 'その{店|みせ}は、アジアからのお{金|かね}をたくさん{使|つか}う{観光客|かんこうきゃく}を{呼|よ}び{込|こ}みたいと{考|かんが}えています。'}],
 explanation={'sv': 'En köpstark grupp har mycket pengar som den kan använda till att köpa saker. Företag och reklambyråer vill gärna nå köpstarka kunder, eftersom de köper mer och dyrare varor. Man säger till exempel att barnfamiljer eller äldre är köpstarka grupper. Motsatsen kan vara att ha låg köpkraft.',
  'ja': '「köpstark」なグループは、{物|もの}を{買|か}うのに{使|つか}えるお{金|かね}をたくさん{持|も}っています。そういう{客|きゃく}はより{多|おお}く、より{高|たか}い{物|もの}を{買|か}うので、{会社|かいしゃ}や{広告代理店|こうこくだいりてん}は{彼|かれ}らに{届|とど}きたいと{考|かんが}えます。たとえば「{子育|こそだ}て{世帯|せたい}や{高齢者|こうれいしゃ}は{購買力|こうばいりょく}のあるグループだ」と{言|い}います。{反対|はんたい}は「{購買力|こうばいりょく}が{低|ひく}い」です。'})
fix('s.rikta-sig-till.1', explanation={'sv': 'Om en reklam, en tidning eller en app riktar sig till en grupp, är den gjord för just de människorna. Man säger till exempel att reklamen riktar sig till barn, att kursen riktar sig till nybörjare eller att tjänsten riktar sig till företag. Uttrycket är lite formellt och vanligt när man talar om målgrupper.',
  'ja': '{広告|こうこく}、{雑誌|ざっし}、アプリがあるグループに「rikta sig till」するとは、ちょうどその{人|ひと}たちのために{作|つく}られているということです。「reklamen riktar sig till barn（その{広告|こうこく}は{子|こ}ども{向|む}けだ）」「kursen riktar sig till nybörjare（その{講座|こうざ}は{初心者|しょしんしゃ}{向|む}けだ）」のように{言|い}います。{少|すこ}しかたい{表現|ひょうげん}で、ターゲット{層|そう}について{話|はな}すときによく{使|つか}います。'})
fix('s.rikta-sig-till.2', examples=[{'sv': 'Hon riktar sig direkt till barnen som sitter längst fram.', 'ja': '{彼女|かのじょ}は{前|まえ}の{方|ほう}に{座|すわ}っている{子|こ}どもたちに{直接|ちょくせつ}{語|かた}りかけます。'}])
fix('s.tilltala.2', explanation={'sv': 'Om något tilltalar en person, tycker personen om det och blir intresserad. Man säger att en färg, en idé eller en reklam tilltalar unga, barnfamiljer eller äldre. Företag försöker göra varor och reklam som tilltalar just sin målgrupp. Ordet betyder också att prata direkt till någon.',
  'ja': '「tilltala」がこの{意味|いみ}のときは、ある{人|ひと}が{何|なに}かを{気|き}に{入|い}って{興味|きょうみ}を{持|も}つことを{表|あらわ}します。{色|いろ}、{考|かんが}え、{広告|こうこく}などが{若者|わかもの}、{子育|こそだ}て{世帯|せたい}、{高齢者|こうれいしゃ}を「tilltala」すると{言|い}います。{会社|かいしゃ}は、{自分|じぶん}たちのターゲット{層|そう}にちょうど{受|う}ける{商品|しょうひん}や{広告|こうこく}を{作|つく}ろうとします。この{言葉|ことば}には「{人|ひと}に{直接|ちょくせつ}{話|はな}しかける」という{意味|いみ}もあります。'})
fix('s.skräddarsydd.1', examples=[
 {'sv': 'Appen ger dig skräddarsydda tips.', 'ja': 'そのアプリは、あなたに{合|あ}わせたおすすめを{表示|ひょうじ}します。'},
 {'sv': 'Kursen är skräddarsydd för personer som redan kan lite svenska.', 'ja': 'そのコースは、すでにスウェーデン{語|ご}が{少|すこ}しできる{人|ひと}に{合|あ}わせて{作|つく}られています。'}],
 explanation={'sv': 'Ordet kommer från kläder som är gjorda efter en persons mått. I dag används det också om annat som är anpassat just för en person, till exempel en skräddarsydd utbildning eller skräddarsydda tips i en app.',
  'ja': 'この{言葉|ことば}は、ある{人|ひと}の{体|からだ}の{寸法|すんぽう}に{合|あ}わせて{作|つく}られた{服|ふく}から{来|き}ています。{今|いま}では、{個人|こじん}に{合|あ}わせて{作|つく}られたほかのものにも{使|つか}います。たとえば「en skräddarsydd utbildning（{個人|こじん}に{合|あ}わせた{教育|きょういく}）」や、アプリの「skräddarsydda tips（{自分|じぶん}{向|む}けのおすすめ）」です。'})
reading = ('Hur företag hittar sin målgrupp', [
 'En målgrupp är de människor som ett företag vill nå med en vara eller en tjänst. Ingen vara passar alla, så företaget måste välja. Man kan dela upp människor efter ålder, och då talar man om åldersgrupper. Man kan också dela upp dem efter var de bor, vad de arbetar med eller hur mycket pengar de har.',
 'För att lära känna sin målgrupp gör företaget ofta en marknadsundersökning. Det kan vara en enkät där tusen personer svarar på frågor om sina köpvanor: vad de köper, var de handlar och hur ofta. En enkät visar vad många tycker, men inte alltid varför.',
 'Därför använder man också fokusgrupper. En fokusgrupp är sex till tio personer som träffas och pratar om en vara. En ledare ställer frågor, och företaget lyssnar. Ibland visar det sig att en grupp som man inte har tänkt på är köpstark, till exempel äldre som har gott om pengar och tid.',
 'När målgruppen är bestämd gör man reklam som riktar sig till just den. Bilder, ord och färger väljs så att de tilltalar gruppen. På nätet kan företaget visa riktad reklam, som bara de personer ser som troligen vill köpa varan. Två personer kan alltså se helt olika reklam på samma sida. Reklamen blir nästan skräddarsydd för varje person.',
 'Samtidigt får ett företag inte se olika ut i varje reklam. Därför har det en grafisk profil, med samma färger, samma bokstäver och samma logotyp överallt. Då känner kunderna igen företaget, vilken grupp de än tillhör.'],
 [ch('q1', 'detail', 'Vad visar en enkät, enligt texten?', ['Vad många tycker', 'Varför folk tycker som de gör', 'Vilken logotyp som är bäst', 'Hur mycket reklamen kostar'],
     'En enkät visar vad många tycker, men inte alltid varför.', 'アンケートは{多|おお}くの{人|ひと}がどう{思|おも}っているかを{示|しめ}しますが、なぜそう{思|おも}うのかはいつも{示|しめ}すわけではありません。'),
  ch('q2', 'usage', 'Vad betyder det att reklamen riktar sig till en grupp?', ['Den är gjord för just den gruppen', 'Den är förbjuden för gruppen', 'Den är gjord av gruppen', 'Den visas aldrig på nätet'],
     'När målgruppen är bestämd gör man reklam som riktar sig till just den.', 'ターゲット{層|そう}が{決|き}まると、ちょうどその{人|ひと}たちに{向|む}けた{広告|こうこく}を{作|つく}ります。'),
  tf('q3', 'detail', 'En fokusgrupp består av tusen personer.', False,
     'En fokusgrupp är sex till tio personer som träffas och pratar om en vara.', 'フォーカスグループは6～10{人|にん}ほどで、{千人|せんにん}ではありません。'),
  tf('q4', 'inference', 'Med riktad reklam kan två personer se olika reklam på samma sida.', True,
     'Två personer kan alltså se helt olika reklam på samma sida.', 'ターゲティング{広告|こうこく}では、{同|おな}じページでも{人|ひと}によって{違|ちが}う{広告|こうこく}が{表示|ひょうじ}されます。'),
  ch('q5', 'detail', 'Varför har ett företag en grafisk profil?', ['Så att kunderna känner igen företaget', 'Så att reklamen blir billigare', 'Så att fokusgruppen blir större', 'Så att alla åldersgrupper köper mer'],
     'Då känner kunderna igen företaget, vilken grupp de än tillhör.', '{同|おな}じ{色|いろ}や{文字|もじ}、ロゴを{使|つか}うと、どのグループの{客|きゃく}でもその{会社|かいしゃ}だとわかります。')])
conv = ('Ni pratar om reklam och om vilka grupper den riktar sig till.',
 ['Vilken reklam har du sett nyligen som riktade sig till dig?', 'Får du mycket riktad reklam på nätet? Vad tycker du om det?',
  'Vilket företag känner du igen direkt på dess grafiska profil?', 'Skulle du vilja vara med i en fokusgrupp? Om vad?'])
fo(139, 'malgrupper', 'Målgrupper', 'ターゲット{層|そう}',
   'Lär dig förklara hur ett företag tar reda på vem det ska sälja till och hur reklam anpassas efter olika grupper.',
   '{会社|かいしゃ}が{誰|だれ}に{売|う}るかをどのように{調|しら}べるか、そして{広告|こうこく}がさまざまなグループに{合|あ}わせてどう{作|つく}られるかを{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['studier', 'marknadsföring', 'reklam'])
