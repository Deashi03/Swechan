import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fo import *
fix('s.gripande-adj.1', examples=[
    {'sv': 'Det är en gripande berättelse om en familj som flyr.', 'ja': '{逃|に}げなければならない{家族|かぞく}を{描|えが}いた、{心|こころ}を{打|う}つ{物語|ものがたり}です。'},
    {'sv': 'Slutet var så gripande att många på bion grät.', 'ja': '{結末|けつまつ}があまりに{感動的|かんどうてき}で、{映画館|えいがかん}にいた{多|おお}くの{人|ひと}が{泣|な}きました。'}],
    explanation={'sv': 'Något som är gripande får en att känna mycket, ofta sorg eller medkänsla, som en film om krig eller sjukdom. Ordet är starkare och mer allvarligt än rolig eller spännande. Gripande kan också vara ett substantiv: polisens gripande av en man, alltså när polisen tar fast någon.',
                 'ja': '「gripande」なものは、{戦争|せんそう}や{病気|びょうき}の{映画|えいが}のように、{悲|かな}しみや{同情|どうじょう}など{強|つよ}い{気持|きも}ちを{起|お}こさせます。「rolig（おもしろい）」や「spännande（はらはらする）」より{強|つよ}く、{深刻|しんこく}な{言葉|ことば}です。「gripande」は{名詞|めいし}にもなり、{警察|けいさつ}が{誰|だれ}かを{捕|つか}まえること（{逮捕|たいほ}）を{意味|いみ}します。'})
fix('s.genre.1', explanation={
    'sv': 'På biblioteket står böckerna ofta sorterade efter genre. Man kan fråga: Vilken genre är boken? Ordet börjar med samma ljud som sju och skjorta.',
    'ja': '{図書館|としょかん}では、{本|ほん}がジャンルごとに{並|なら}んでいることがよくあります。「Vilken genre är boken?（その{本|ほん}はどのジャンルですか）」のように{聞|き}きます。{最初|さいしょ}の{音|おと}は「sju」や「skjorta」の{最初|さいしょ}の{音|おと}と{同|おな}じで、「シェ」のように{聞|き}こえます。'})
fix('s.roman.1', explanation={
    'sv': 'En roman är så lång att man ofta läser den under flera dagar eller veckor. En kort berättelse är inte en roman. Ordet har inget med kärlek att göra, fast det liknar japanskans ロマン.',
    'ja': '{長編小説|ちょうへんしょうせつ}は{長|なが}いので、{何日|なんにち}も{何週間|なんしゅうかん}もかけて{読|よ}むのがふつうです。{短|みじか}い{物語|ものがたり}は「roman」とは{言|い}いません。{日本語|にほんご}の「ロマン」に{似|に}ていますが、「{恋愛|れんあい}」の{意味|いみ}はありません。'})
reading = ('Romaner, noveller och recensioner', [
 'Skönlitteratur skrivs oftast på prosa, alltså vanlig text utan rim. Den vanligaste formen är romanen, en lång påhittad berättelse med många personer och kapitel. En roman läser man ofta under flera dagar eller veckor.',
 'En novell är mycket kortare. Den har få personer och handlar ofta om en enda händelse, så man kan läsa den på en gång. Både romaner och noveller finns i många olika genrer, till exempel berättelser om kärlek, om brott eller om framtiden.',
 'När en ny författare ger ut sin första bok, kallas den en debutroman. Kultursidorna recenserar gärna debutromaner, eftersom många är nyfikna på nya röster.',
 'En recension kan vara mycket positiv eller mycket negativ. Om recensenten sågar en bok, skriver hon att den är dålig och säger nästan inget positivt. Andra gånger kallar hon boken välskriven, gripande och mycket läsvärd. En bok kan förstås vara välskriven men ändå tråkig, om handlingen är svag.',
 'Många romaner blir också film. Då frågar sig läsarna om filmen är lika sevärd som boken. Ofta tycker de att boken var bättre, eftersom man i boken kan läsa vad personerna tänker.'],
 [ch('q1', 'detail', 'Vad är en skillnad mellan en roman och en novell?', ['En novell är mycket kortare', 'En novell har alltid rim', 'En roman har bara en person', 'En roman är alltid sann'],
     'En novell är mycket kortare.', '{短編小説|たんぺんしょうせつ}は{長編小説|ちょうへんしょうせつ}よりずっと{短|みじか}いです。'),
  tf('q2', 'detail', 'Prosa är vanlig text utan rim.', True,
     'Skönlitteratur skrivs oftast på prosa, alltså vanlig text utan rim.', '{散文|さんぶん}は{韻|いん}のない、ふつうの{文章|ぶんしょう}です。'),
  ch('q3', 'usage', 'Vilket ord passar? En ny författares första roman kallas en …', ['debutroman', 'novell', 'genre', 'recension'],
     'När en ny författare ger ut sin första bok, kallas den en debutroman.', '{新|あたら}しい{作家|さっか}の{最初|さいしょ}の{本|ほん}は「debutroman（デビュー{作|さく}）」です。'),
  tf('q4', 'inference', 'En välskriven bok är alltid spännande.', False,
     'En bok kan förstås vara välskriven men ändå tråkig, om handlingen är svag.', 'よく{書|か}けている{本|ほん}でも、{話|はなし}が{弱|よわ}ければ{退屈|たいくつ}なことがあります。'),
  ch('q5', 'inference', 'Varför tycker många att boken är bättre än filmen?', ['I boken kan man läsa vad personerna tänker', 'Filmen är alltid för kort', 'Boken har fler bilder', 'Recensenterna sågar alltid filmen'],
     'Ofta tycker de att boken var bättre, eftersom man i boken kan läsa vad personerna tänker.', '{本|ほん}では{登場人物|とうじょうじんぶつ}が{何|なに}を{考|かんが}えているかを{読|よ}めるからです。')])
conv = ('Ni pratar om böcker som ni har läst.',
 ['Läser du hellre romaner eller noveller? Varför?', 'Vilken genre tycker du mest om?',
  'Vilken bok tycker du är läsvärd för en som lär sig svenska?', 'Har du sett en film som var bättre än boken?'])
fo(120, 'romaner-och-noveller', 'Romaner och noveller', '{長編小説|ちょうへんしょうせつ}と{短編小説|たんぺんしょうせつ}',
   'Lär dig tala om olika sorters skönlitteratur och förstå hur recensenter beskriver och bedömer en bok.',
   'いろいろな{種類|しゅるい}の{文学|ぶんがく}について{話|はな}し、{批評家|ひひょうか}が{本|ほん}をどのように{描写|びょうしゃ}し{評価|ひょうか}するかを{理解|りかい}できるようになります。',
   'B2', reading, conv, tags=['litteratur', 'böcker', 'läsning'])
