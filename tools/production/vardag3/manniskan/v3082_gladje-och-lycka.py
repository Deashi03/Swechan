import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v3 import *
fix('s.pressa-sig-själv.1', explanation={'sv': 'Att pressa sig själv betyder att man kräver mycket av sig själv, arbetar hårt och kanske inte tillåter sig att vila. Det kan hjälpa en att nå sina mål, men om man pressar sig själv för hårt kan man bli sjuk av stress. Man hör ofta rådet: ”Pressa inte dig själv för mycket.”', 'ja': '「pressa sig själv」は、{自分|じぶん}に{多|おお}くを{求|もと}め、{一生懸命働|いっしょうけんめいはたら}いて、{休|やす}むことを{自分|じぶん}に{許|ゆる}さないことです。{目標|もくひょう}を{達成|たっせい}する{助|たす}けになることもありますが、{追|お}い{込|こ}みすぎるとストレスで{病気|びょうき}になることがあります。「{自分|じぶん}を{追|お}い{込|こ}みすぎないで」という{助言|じょげん}をよく{聞|き}きます。'})
fix('s.kravlös.1', explanation={'sv': 'Kravlös beskriver en tid, en aktivitet eller en träff där man inte behöver prestera eller leva upp till något. Det kan vara att promenera utan mål, umgås med en vän som tycker om en som man är eller göra något bara för att det är roligt. Många menar att kravlös tid är viktig för att man ska orka.', 'ja': '「kravlös」は、{成果|せいか}を{出|だ}したり{何|なに}かに{応|こた}えたりしなくてよい{時間|じかん}・{活動|かつどう}・{関係|かんけい}を{表|あらわ}します。{目的|もくてき}なく{散歩|さんぽ}する、ありのままの{自分|じぶん}を{好|す}きでいてくれる{友達|ともだち}と{過|す}ごす、ただ{楽|たの}しいから{何|なに}かをする、などです。プレッシャーのない{時間|じかん}は、{元気|げんき}を{保|たも}つために{大切|たいせつ}だとされています。'})
reading = ('Marias sista år', [
 'Maria går sista året på gymnasiet. Hon vill bli läkare, och då behöver hon mycket höga betyg. Hennes lärare ställer krav, men det är Maria själv som sätter ribban högt.',
 'Hela hösten är det samma sak: Maria pressar sig själv. Hon pluggar varje kväll och på helgerna. Hon vill hela tiden mäta sig med de andra i klassen och blir ledsen om någon får ett bättre resultat.',
 'Till slut känner hon en stark press, och hon sover dåligt. Hennes mamma blir orolig. – Prestationskraven i skolan är höga i dag, säger hon. Men all den här duktigheten är inte bra för dig.',
 'Marias storebror Johan är något av en ensamvarg. Han bor ensam i en liten stuga och arbetar med datorer hemifrån. – Kom till mig en helg, säger han. Här är det ingen som ställer några krav.',
 'Maria åker dit. De går långa promenader, lagar mat och spelar kort. Det blir en kravlös helg, och på söndagen känner hon sig lugn för första gången på länge. Livet i skolan är fortfarande kravfyllt, men nu vet hon att hon behöver vila också.'],
 [ch('q1', 'detail', 'Varför behöver Maria höga betyg?', ['Hon vill bli läkare', 'Hennes mamma vill det', 'Hon vill flytta utomlands', 'Hon vill vinna ett pris'],
     'Hon vill bli läkare, och då behöver hon mycket höga betyg.', 'マリアは{医者|いしゃ}になりたいので、とても{高|たか}い{成績|せいせき}が{必要|ひつよう}です。'),
  ch('q2', 'usage', 'Vad betyder det att Maria mäter sig med de andra i klassen?', ['Hon jämför sig med dem för att se vem som är bäst', 'Hon hjälper dem med läxorna', 'Hon mäter hur långa de är', 'Hon pratar inte med dem'],
     'Hon vill hela tiden mäta sig med de andra i klassen och blir ledsen om någon får ett bättre resultat.', '「mäta sig med」は、だれが{一番|いちばん}かを{見|み}るために{人|ひと}と{比|くら}べる、{張|は}り{合|あ}うという{意味|いみ}です。'),
  tf('q3', 'detail', 'Maria sover bra under hösten.', False,
     'Till slut känner hon en stark press, och hon sover dåligt.', 'マリアは{強|つよ}いプレッシャーを{感|かん}じて、よく{眠|ねむ}れません。'),
  ch('q4', 'inference', 'Varför kan man kalla Johan en ensamvarg?', ['Han bor ensam och träffar inte så många', 'Han har många vänner', 'Han jobbar på ett stort kontor', 'Han reser jämt'],
     'Han bor ensam i en liten stuga och arbetar med datorer hemifrån.', 'ヨハンは{小|ちい}さな{小屋|こや}に{一人|ひとり}で{住|す}み、{家|いえ}で{仕事|しごと}をしているので、{一匹狼|いっぴきおおかみ}のような{人|ひと}です。'),
  tf('q5', 'inference', 'Helgen hos Johan gör Maria gott.', True,
     'Det blir en kravlös helg, och på söndagen känner hon sig lugn för första gången på länge.', 'プレッシャーのない{週末|しゅうまつ}を{過|す}ごして、マリアは{久|ひさ}しぶりに{落|お}ち{着|つ}いた{気持|きも}ちになりました。')])
conv = ('Ni pratar om press och krav i skolan och på jobbet.',
 ['Sätter du ribban högt för dig själv?', 'Var känner du mest press: i skolan, på jobbet eller hemma?', 'Brukar du mäta dig med andra?',
  'Vad gör du när du behöver en kravlös dag?'])
v3(82, 'gladje-och-lycka', 'När kraven blir för höga', '{要求|ようきゅう}が{高|たか}すぎるとき',
   'Lär dig prata om press och höga krav i skolan och på jobbet, och om varför man ibland behöver tid utan krav.',
   '{学校|がっこう}や{職場|しょくば}でのプレッシャーや{高|たか}い{要求|ようきゅう}について、またときには{何|なに}も{求|もと}められない{時間|じかん}が{必要|ひつよう}な{理由|りゆう}について{話|はな}せるようになります。',
   'B2', reading, conv, tags=['känslor', 'stress', 'skola'])
