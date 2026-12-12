import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from gk import *
fix('s.förbrukning.1', explanation={
    'sv': 'Förbrukning är hur mycket man använder av något, till exempel el, vatten eller bensin under en viss tid. Man kan ofta se sin förbrukning i en app från företaget som säljer el.',
    'ja': '「förbrukning」は、{一定|いってい}の{期間|きかん}に{電気|でんき}・{水|みず}・ガソリンなどをどれだけ{使|つか}ったかという{量|りょう}です。{電気|でんき}を{売|う}る{会社|かいしゃ}のアプリで、{自分|じぶん}の{使用量|しようりょう}を{見|み}られることがよくあります。'})
fix('s.slå-av.1', defSv='Stänga av något med en knapp, till exempel en lampa eller en maskin.',
    defJa='ボタンで{電灯|でんとう}や{機械|きかい}などのスイッチを{切|き}る。')
fix('s.surfzon.1', defSv='När man använder mobilen som en liten router och delar sin surf med till exempel en dator.',
    defJa='スマホを{小|ちい}さなルーターのように{使|つか}って、パソコンなどとデータ{通信|つうしん}を{分|わ}け{合|あ}うこと。')

reading = ('Mobilen hemma och på resa', [
 'För att en mobil ska fungera behöver den ett simkort. Simkortet ger mobilen ett telefonnummer och kopplar den till operatörens mobilnät. Många nya mobiler har ett simkort inuti som man inte kan ta ut.',
 'Det man använder när mobilen är på internet kallas i vardagen surf. När surfen är slut blir internet mycket långsamt eller slutar fungera. Vissa abonnemang har obegränsad surf. Då kan man använda internet hur mycket som helst. I operatörens app kan man se sin förbrukning, alltså hur mycket surf man har använt.',
 'Mobilen kan dela sin surf med andra. Då slår man på surfzonen, och mobilen fungerar som en liten router. En dator kan sedan koppla upp sig genom mobilen, till exempel på ett tåg utan wifi. Surfzonen tar mycket batteri, så det är bra att slå av den när man är klar.',
 'När man reser utomlands använder mobilen ofta ett annat lands mobilnät. Det kallas roaming. Inom EU kostar roaming oftast inget extra, men utanför EU kan surfen bli mycket dyr. Därför slår många av roaming innan de reser långt. När man flyger ska mobilen ofta stå på flygplansläge. Då har mobilen ingen kontakt med mobilnätet.',
 'Efter varje månad skickar operatören en faktura. Där står vad man ska betala och när. Om man har använt mycket surf utomlands kan fakturan bli högre än vanligt. Det är därför klokt att titta på sin förbrukning under resan.'],
 [ch('q1', 'detail', 'Vad ger simkortet mobilen?', ['Ett telefonnummer', 'Ett lösenord', 'Obegränsad surf', 'Ett nytt batteri'],
     'Simkortet ger mobilen ett telefonnummer och kopplar den till operatörens mobilnät.', 'SIMカードによって、スマホに{電話番号|でんわばんごう}がつき、{通信会社|つうしんがいしゃ}の{回線|かいせん}につながります。'),
  ch('q2', 'usage', 'Vilket ord passar? ”Jag vill se hur mycket surf jag har använt, alltså min …”', ['förbrukning', 'faktura', 'surfzon', 'roaming'],
     'I operatörens app kan man se sin förbrukning, alltså hur mycket surf man har använt.', '{使|つか}ったデータの{量|りょう}は「förbrukning（{使用量|しようりょう}）」です。'),
  tf('q3', 'detail', 'Inom EU kostar roaming oftast mycket extra.', False,
     'Inom EU kostar roaming oftast inget extra, men utanför EU kan surfen bli mycket dyr.', 'EUの{中|なか}では、ローミングにふつう{追加料金|ついかりょうきん}はかかりません。'),
  tf('q4', 'inference', 'En dator på ett tåg utan wifi kan komma ut på internet med hjälp av en mobil.', True,
     'En dator kan sedan koppla upp sig genom mobilen, till exempel på ett tåg utan wifi.', 'テザリングを{使|つか}えば、Wi-Fiのない{電車|でんしゃ}でもパソコンをスマホ{経由|けいゆ}でインターネットにつなげます。'),
  ch('q5', 'inference', 'Varför kan fakturan bli högre efter en resa?', ['Man har använt mycket surf utomlands', 'Mobilen stod på flygplansläge', 'Simkortet var nytt', 'Surfzonen var avslagen'],
     'Om man har använt mycket surf utomlands kan fakturan bli högre än vanligt.', '{外国|がいこく}でデータをたくさん{使|つか}うと、{請求書|せいきゅうしょ}がいつもより{高|たか}くなることがあります。')])
conv = ('Ni pratar om hur ni använder mobilen i vardagen och när ni reser.',
 ['Hur mycket surf använder du på en vanlig vecka? Vad tar mest?', 'Har du någon gång fått en dyr faktura efter en resa?',
  'När använder du surfzonen?', 'Vad gör du med mobilen när du reser utomlands: roaming, nytt simkort eller bara wifi?'])
gk(23, 'mobilen-hemma-och-pa-resa', 'Mobilen hemma och på resa', '{家|いえ}と{旅先|たびさき}のスマホ',
   'Lär dig förklara hur man betalar för och använder mobilt internet, hur man delar det med en dator och vad som händer med mobilen när man reser till ett annat land.',
   'モバイルインターネットの{料金|りょうきん}と{使|つか}い{方|かた}、パソコンとの{共有|きょうゆう}のしかた、そしてほかの{国|くに}へ{旅行|りょこう}するときにスマホがどうなるかを{説明|せつめい}できるようになります。',
   'B1', reading, conv, tags=['mobil', 'internet', 'resor'],
   factSources=[('Inom EU kostar roaming oftast inget extra.', 'EU:s roamingförordning (EU) 2022/612 (”roam like at home”, gäller till 2032)', 'årligen')])
