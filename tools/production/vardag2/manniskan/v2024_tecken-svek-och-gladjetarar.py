import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v2 import *

fix('s.förutsätta.1', explanation={'sv': 'Att förutsätta något betyder att man tror från början att det är sant, ofta utan att fråga. Det kan vara rimligt, som när en lärare förutsätter att eleverna har läst läxan, men det kan också göra att man förstår varandra fel. Man ska inte förutsätta det värsta är ett vanligt råd.',
    'ja': '「förutsätta」は、{聞|き}かずに、あることを{本当|ほんとう}だという{前提|ぜんてい}で{考|かんが}えることです。{先生|せんせい}が{生徒|せいと}は{宿題|しゅくだい}を{読|よ}んできたものとするように、{妥当|だとう}なこともありますが、お{互|たが}いを{誤解|ごかい}することにつながることもあります。「{最悪|さいあく}のことを{前提|ぜんてい}にしてはいけない」はよく{言|い}われる{助言|じょげん}です。'})
fix('s.antyda.1', explanation={'sv': 'Att antyda betyder att man låter någon förstå något utan att säga det direkt, till exempel med några få ord eller med en min. Frågan ”Vad vill du antyda?” används ofta när man tror att någon menar något negativt. Antyda är motsatsen till att säga något rakt ut.',
    'ja': '「antyda」は、{短|みじか}いひと{言|こと}や{表情|ひょうじょう}などで、はっきり{言|い}わずに{何|なに}かを{相手|あいて}にわからせることです。「Vad vill du antyda?（{何|なに}が{言|い}いたいの？）」は、{相手|あいて}が{何|なに}か{悪|わる}いことを{言|い}いたいのではと{思|おも}ったときによく{使|つか}います。はっきり{言|い}うことの{反対|はんたい}です。'})
fix('s.le-från-öra-till-öra.1', usageNote={'sv': 'Munter och på gott humör beskriver hur någon är under en längre tid. Le från öra till öra handlar om ett stort leende just nu, och glädjetårar kommer när man gråter av glädje.',
    'ja': '「munter」や「på gott humör」は、ある{程度|ていど}{長|なが}い{間|あいだ}の{様子|ようす}を{表|あらわ}します。「le från öra till öra」は{今|いま}の{大|おお}きな{笑顔|えがお}のことで、「glädjetår」はうれしくて{泣|な}くときに{出|で}る{涙|なみだ}です。'})
fix('s.glädjetår.1', defSv='Vatten som kommer från ögonen när man gråter för att man är mycket glad.',
    explanation={'sv': 'Glädjetårar kommer när man är så glad att man börjar gråta. Det är vanligt på ett bröllop eller när man får mycket goda nyheter.',
    'ja': '「glädjetår」は、とてもうれしくて{泣|な}いてしまうときに{出|で}る{涙|なみだ}です。{結婚式|けっこんしき}や、とてもよい{知|し}らせを{受|う}けたときによくあります。'})

reading = ('Ett konstigt meddelande', [
 'Maria fyller fyrtio år på lördag. Hon har bjudit sina vänner på middag. Men på torsdagen skriver hennes bästa vän Elin: ”Jag vet inte om jag kan komma. Jag har mycket nu.”',
 'Maria blir ledsen. Elin har aldrig missat hennes födelsedag. Meddelandet antyder att Elin har något viktigare för sig. Allt tyder på att hon inte vill komma, tänker Maria.',
 'Maria förutsätter det värsta. – Det känns som ett svek, säger hon till sin man Per. Hon har alltid ställt upp för Elin. Hur kan Elin svika henne nu? Per säger att hon inte ska döma för snabbt. – Du vet inte varför hon skrev så.',
 'På lördagen är middagen först en missräkning. Elin kommer inte, och Maria har svårt att le. Men klockan nio ringer det på dörren. Där står Elin med en stor tårta och tio gamla vänner från skolan.',
 'Maria blir överlycklig. Hon ler från öra till öra, och glädjetårar rinner ner på kinderna. Senare säger hon till Per: – Jag hade en fördom om att den som är upptagen inte bryr sig. Jag hade fel.',
 ], [
  ch('q1', 'detail', 'Vad skriver Elin på torsdagen?', ['Att hon kanske inte kan komma', 'Att hon är sjuk', 'Att hon ska flytta', 'Att hon har köpt en tårta'],
     '”Jag vet inte om jag kan komma.', 'エリンは「{行|い}けるかどうかわからない」と{書|か}きました。'),
  ch('q2', 'usage', 'Vad betyder det att meddelandet ”antyder” något?', ['Det säger något utan att säga det rakt ut.', 'Det är mycket långt.', 'Det kommer för sent.', 'Det är skrivet på ett annat språk.'],
     'Meddelandet antyder att Elin har något viktigare för sig.', 'メッセージは、エリンにもっと{大事|だいじ}な{用事|ようじ}があるとほのめかしています。'),
  tf('q3', 'detail', 'Per håller med Maria om att Elin har svikit henne.', False,
     'Per säger att hon inte ska döma för snabbt.', 'ペールは、すぐに{決|き}めつけないようにと{言|い}っています。'),
  ch('q4', 'inference', 'Varför skrev Elin att hon kanske inte kunde komma?', ['Hon planerade något fint för Maria i hemlighet.', 'Hon var arg på Maria.', 'Hon hade glömt födelsedagen.', 'Hon tyckte inte om middagen.'],
     'Där står Elin med en stor tårta och tio gamla vänner från skolan.', 'エリンは{大|おお}きなケーキと{学校|がっこう}の{古|ふる}い{友|とも}だち10{人|にん}を{連|つ}れて{来|き}ました。サプライズを{準備|じゅんび}していたのです。'),
  tf('q5', 'detail', 'Maria gråter av glädje när Elin kommer.', True,
     'Hon ler från öra till öra, och glädjetårar rinner ner på kinderna.', 'マリアは{満面|まんめん}の{笑|え}みを{浮|う}かべ、うれし{涙|なみだ}を{流|なが}しました。'),
 ])
conv = ('Ni pratar om missförstånd mellan vänner och om stora glädjestunder.',
 ['Har du någon gång trott det värsta om en vän och haft fel?', 'Hur kan ett meddelande antyda något som man inte menar?', 'När blev du senast överlycklig?', 'Vad gör du om du känner dig sviken av en vän?'])
v2(24, 'tecken-svek-och-gladjetarar', 'Tecken, svek och glädjetårar', '{兆|きざ}し、{裏切|うらぎ}り、うれし{涙|なみだ}',
   'Lär dig prata om att tolka vad andra menar, om att känna sig sviken och om att bli mycket glad.',
   'ほかの{人|ひと}の{言|い}いたいことを{読|よ}み{取|と}ること、{裏切|うらぎ}られたと{感|かん}じること、そしてとてもうれしくなることについて{話|はな}せるようになります。',
   'B2', reading, conv, tags=['vardag', 'känslor', 'vänskap'])
