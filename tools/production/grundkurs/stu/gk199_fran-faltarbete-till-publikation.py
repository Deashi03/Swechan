import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from gk import *
fix('s.publikation.1', examples=[
 {'sv': 'Professorn har över hundra publikationer.', 'ja': 'その{教授|きょうじゅ}には100{以上|いじょう}の{論文|ろんぶん}があります。'},
 {'sv': 'Hennes senaste publikation handlar om barns språk.', 'ja': '{彼女|かのじょ}の{最新|さいしん}の{論文|ろんぶん}は{子|こ}どもの{言語|げんご}についてです。'}])
fix('s.referentgranskad.1', explanation={
 'sv': 'Innan en artikel publiceras i en vetenskaplig tidskrift skickas den till några andra forskare inom samma område. De granskar texten och säger om den är tillräckligt bra. Ofta måste författarna ändra mycket. En artikel som andra forskare har granskat på det sättet är referentgranskad.',
 'ja': '{学術誌|がくじゅつし}に{載|の}る{前|まえ}に、{論文|ろんぶん}は{同|おな}じ{分野|ぶんや}のほかの{研究者|けんきゅうしゃ}{何人|なんにん}かに{送|おく}られます。{彼|かれ}らは{文章|ぶんしょう}を{点検|てんけん}し、{十分|じゅうぶん}によいかどうかを{判断|はんだん}します。{著者|ちょしゃ}はたくさん{直|なお}すことがよくあります。このように{点検|てんけん}された{論文|ろんぶん}が「referentgranskad（{査読付|さどくつ}き）」です。'})
fix('s.fältarbete.1', defSv='När forskare åker ut och samlar in uppgifter på den plats som de studerar.')
fix('s.förkasta.1', defSv='Bestämma att en idé eller ett förslag inte stämmer eller inte är bra nog, och sluta tro på det.')
fix('s.observation.1', explanation={
 'sv': 'Observation är en metod där forskaren själv tittar på vad människor gör, i stället för att fråga dem. Man kan till exempel sitta i ett klassrum och anteckna. Det ger ofta en annan bild än när man frågar människor, eftersom det man säger och det man gör inte alltid är samma sak.',
 'ja': '{観察|かんさつ}は、{人|ひと}に{聞|き}くかわりに、{研究者|けんきゅうしゃ}{自身|じしん}が{人|ひと}の{行動|こうどう}を{見|み}る{方法|ほうほう}です。たとえば{教室|きょうしつ}に{座|すわ}ってメモを{取|と}ります。{言|い}うこととすることはいつも{同|おな}じとは{限|かぎ}らないので、{人|ひと}に{質問|しつもん}するときとは{違|ちが}う{様子|ようす}が{見|み}えることがよくあります。'})
reading = ('Elin och fåglarna', [
 'Elin är doktorand i biologi. I sin avhandling vill hon ta reda på varför vissa fåglar kommer tillbaka till samma skog varje år. Varje vår gör hon fältarbete i en stor skog i norra Sverige.',
 'Under fältarbetet observerar hon fåglarna i flera timmar varje dag. Hon skriver ner varje observation: när fåglarna kommer, var de håller till och vad de äter. Hon gör också mätningar av hur varmt det är och hur mycket mat som finns.',
 'Elin hade en hypotes: fåglarna kommer tillbaka därför att det finns mycket mat i skogen. Men mätningarna visade att det fanns ungefär lika mycket mat i andra skogar. Hon fick förkasta hypotesen. Kanske var det inte maten, utan något annat.',
 'En dag såg hon av en slump att fåglarna alltid satt i samma gamla träd. Den observationen gav henne en ny idé, som hon nu prövar.',
 'Elins avhandling ska bestå av fyra artiklar. Hennes handledare är medförfattare till alla fyra. Den första artikeln är nu referentgranskad och publicerad i en tidskrift. Det är Elins första publikation.'],
 [ch('q1', 'detail', 'Var gör Elin sitt fältarbete?', ['I en skog i norra Sverige', 'I ett klassrum', 'På ett kontor', 'I en stor stad'],
     'Varje vår gör hon fältarbete i en stor skog i norra Sverige.', 'エリンは{毎年|まいとし}{春|はる}、スウェーデン{北部|ほくぶ}の{大|おお}きな{森|もり}でフィールドワークをします。'),
  ch('q2', 'usage', 'Varför fick Elin förkasta sin hypotes?', ['Mätningarna visade något annat', 'Handledaren tyckte inte om den', 'Fåglarna kom inte tillbaka', 'Hon hade inte tid'],
     'Men mätningarna visade att det fanns ungefär lika mycket mat i andra skogar.', '{測定|そくてい}の{結果|けっか}、ほかの{森|もり}にもほぼ{同|おな}じくらいの{食|た}べ{物|もの}があることがわかったからです。'),
  tf('q3', 'inference', 'Elin hade planerat att titta på de gamla träden.', False,
     'En dag såg hon av en slump att fåglarna alltid satt i samma gamla träd.', 'エリンは{偶然|ぐうぜん}、{鳥|とり}がいつも{同|おな}じ{古|ふる}い{木|き}にいることに{気|き}づきました。'),
  tf('q4', 'detail', 'Handledaren är medförfattare till alla artiklarna.', True,
     'Hennes handledare är medförfattare till alla fyra.', '{指導教員|しどうきょういん}は{四|よっ}つの{論文|ろんぶん}すべての{共著者|きょうちょしゃ}です。'),
  ch('q5', 'usage', 'Vad betyder det att artikeln är referentgranskad?', ['Andra forskare har granskat den', 'Elin har skrivit den ensam', 'Den är inte klar än', 'Den finns bara på nätet'],
     'Den första artikeln är nu referentgranskad och publicerad i en tidskrift.', '{最初|さいしょ}の{論文|ろんぶん}はほかの{研究者|けんきゅうしゃ}の{査読|さどく}を{経|へ}て、{学術誌|がくじゅつし}に{載|の}りました。')])
conv = ('Ni pratar om hur forskare samlar in uppgifter och publicerar sina resultat.',
 ['Vilket fältarbete skulle du tycka var mest intressant att göra?', 'Vad är skillnaden mellan att observera människor och att intervjua dem?',
  'Har du någon gång upptäckt något viktigt av en slump?', 'Varför är det viktigt att artiklar är referentgranskade?'])
gk(199, 'fran-faltarbete-till-publikation', 'Från fältarbete till publikation', 'フィールドワークから{論文|ろんぶん}の{発表|はっぴょう}まで',
   'Lär dig hur forskare samlar in uppgifter ute i verkligheten, vad de gör när en idé inte stämmer och hur en avhandling blir publicerad.',
   '{研究者|けんきゅうしゃ}が{現実|げんじつ}の{場所|ばしょ}でどのように{情報|じょうほう}を{集|あつ}めるのか、アイデアが{正|ただ}しくなかったときにどうするのか、そして{博士論文|はくしろんぶん}がどのように{発表|はっぴょう}されるのかを{学|まな}びます。',
   'B2', reading, conv, tags=['utbildning', 'forskning', 'metod'])
