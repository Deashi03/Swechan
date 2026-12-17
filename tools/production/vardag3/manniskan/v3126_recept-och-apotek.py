import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v3 import *
fix('s.receptbelagd.1', examples=[{'sv': 'Starka mediciner mot smärta är ofta receptbelagda.', 'ja': '{強|つよ}い{痛|いた}み{止|ど}めは、たいてい{処方箋|しょほうせん}が{必要|ひつよう}です。'},
    {'sv': 'Receptbelagda läkemedel kan man inte köpa i en vanlig affär.', 'ja': '{処方箋|しょほうせん}が{必要|ひつよう}な{薬|くすり}は、ふつうの{店|みせ}では{買|か}えません。'}],
    explanation={'sv': 'Receptbelagd betyder att ett läkemedel bara får lämnas ut om en läkare har skrivit ett recept. Det gäller starkare mediciner, till exempel starka mediciner mot smärta och mediciner mot högt blodtryck. Motsatsen är mediciner som man kan köpa utan recept, även i vanliga affärer, som vanliga värktabletter.', 'ja': '「receptbelagd」は、{医者|いしゃ}が{処方箋|しょほうせん}を{書|か}いた{場合|ばあい}にしか{渡|わた}してはいけない{薬|くすり}という{意味|いみ}です。{強|つよ}い{痛|いた}み{止|ど}めや{血圧|けつあつ}の{薬|くすり}など、{強|つよ}い{薬|くすり}がこれにあたります。{反対|はんたい}は、ふつうの{痛|いた}み{止|ど}めのように、{処方箋|しょほうせん}なしで、ふつうの{店|みせ}でも{買|か}える{薬|くすり}です。'})
fix('s.e-recept.1', defSv='Ett recept som läkaren skickar digitalt, så att man kan hämta ut medicinen var som helst i landet.', defJa='{医者|いしゃ}がデジタルで{送|おく}る{処方箋|しょほうせん}で、{国内|こくない}のどこでも{薬|くすり}を{受|う}け{取|と}れる。')
fix('s.förnya-ett-recept.1', examples=[{'sv': 'Jag måste förnya ett recept på min medicin mot högt blodtryck.', 'ja': '{高血圧|こうけつあつ}の{薬|くすり}の{処方箋|しょほうせん}を{更新|こうしん}しなければなりません。'}])
fix('s.apotekare.1', defSv='En person som har läst länge på universitet om läkemedel och som lämnar ut medicin eller arbetar på sjukhus.', defJa='{大学|だいがく}で{長|なが}く{薬|くすり}について{学|まな}び、{薬|くすり}を{渡|わた}したり{病院|びょういん}で{働|はたら}いたりする{人|ひと}。')
fix('s.farmaceut.1', explanation={'sv': 'Farmaceut är ett ord för alla som har läst om läkemedel på universitet. Det finns två sorter i Sverige: apotekare, som har läst längst, och en annan sort som har en kortare utbildning. Båda får lämna ut receptbelagda läkemedel och ge råd. Där man hämtar ut medicin står det ofta på namnskylten vem som är farmaceut.', 'ja': '「farmaceut」は、{大学|だいがく}で{薬|くすり}について{学|まな}んだ{人|ひと}の{総称|そうしょう}です。スウェーデンには2{種類|しゅるい}あり、もっとも{長|なが}く{学|まな}んだ「apotekare（{薬剤師|やくざいし}）」と、{教育期間|きょういくきかん}の{短|みじか}い{調剤師|ちょうざいし}です。どちらも{処方薬|しょほうやく}を{渡|わた}し、{助言|じょげん}することができます。{薬|くすり}を{受|う}け{取|と}る{所|ところ}では、{名札|なふだ}に{薬剤師|やくざいし}かどうかが{書|か}いてあることがよくあります。'})
fix('s.expediera.1', defSv='Om en farmaceut: ta fram och lämna ut ett läkemedel enligt ett recept.', defJa='{薬剤師|やくざいし}について：{処方箋|しょほうせん}にしたがって{薬|くすり}を{用意|ようい}し、{渡|わた}す。',
    examples=[{'sv': 'Farmaceuten expedierar receptet på några minuter.', 'ja': '{薬剤師|やくざいし}は{数分|すうふん}で{処方箋|しょほうせん}の{薬|くすり}を{用意|ようい}してくれます。'},
              {'sv': 'Receptet expedierades i Malmö.', 'ja': 'その{処方箋|しょほうせん}はマルメで{調剤|ちょうざい}されました。'}],
    explanation={'sv': 'Att expediera betyder ofta att skicka iväg eller ta hand om något. När man hämtar ut medicin betyder det att farmaceuten tar fram rätt läkemedel för ett recept, kontrollerar hur mycket man ska ta och lämnar ut det till kunden. Man kan också höra ordet i affärer, när en kund får hjälp av personalen.', 'ja': '「expediera」は、ふつうは{発送|はっそう}する、{処理|しょり}するという{意味|いみ}です。{薬|くすり}を{受|う}け{取|と}るときには、{薬剤師|やくざいし}が{処方箋|しょほうせん}どおりの{薬|くすり}を{用意|ようい}し、{量|りょう}を{確認|かくにん}して{客|きゃく}に{渡|わた}すことを{言|い}います。{店|みせ}で{客|きゃく}がスタッフに{対応|たいおう}してもらうときにも{使|つか}います。'},
    frame={'subject': 'Farmaceuten', 'complement': 'receptet'})
reading = ('Medicin på recept', [
 'Läkaren har skrivit ut en kräm mot Meis torra, röda hud. Krämen är receptbelagd, och läkaren skickar ett e-recept. Mei kan hämta ut den var hon vill i hela landet.',
 'Mormor följer med, för hon behöver förnya ett recept på sin medicin mot högt blodtryck. Det kan bara en läkare göra, så hon får ringa vårdcentralen. Bara läkare får förskriva den sortens medicin.',
 'Bakom disken står en apotekare. Hon är farmaceut och förklarar hur krämen ska användas. Det tar bara fem minuter att expediera receptet.',
 '– Här har vi ett billigare läkemedel som fungerar lika bra, säger hon. Den verksamma substansen är densamma, bara namnet och priset är annorlunda. Är det okej att vi byter?',
 'Mormor visar sin läkemedelslista. Apotekaren kontrollerar att medicinerna inte passar dåligt ihop. Mei läser mer om sin kräm på Fass i mobilen.',
 'Mormor har redan köpt mycket medicin i år. Tack vare högkostnadsskyddet behöver hon därför inte betala så mycket mer.'],
 [ch('q1', 'detail', 'Hur skickar läkaren receptet?', ['Som e-recept', 'Med post', 'Med Mei', 'Med ett brev'],
     'Krämen är receptbelagd, och läkaren skickar ett e-recept.', '{医者|いしゃ}は{電子処方箋|でんししょほうせん}を{送|おく}ります。'),
  ch('q2', 'usage', 'Vad betyder det att förnya ett recept?', ['Få ett nytt recept på samma medicin', 'Köpa en ny sorts medicin', 'Slänga gammal medicin', 'Byta läkare'],
     'Mormor följer med, för hon behöver förnya ett recept på sin medicin mot högt blodtryck.', '「förnya ett recept」は、{古|ふる}い{処方箋|しょほうせん}が{終|お}わったときに、{同|おな}じ{薬|くすり}の{新|あたら}しい{処方箋|しょほうせん}をもらうことです。'),
  tf('q3', 'detail', 'Det billigare läkemedlet har en annan verksam substans.', False,
     'Den verksamma substansen är densamma, bara namnet och priset är annorlunda.', '{有効成分|ゆうこうせいぶん}は{同|おな}じで、{名前|なまえ}と{値段|ねだん}が{違|ちが}うだけです。'),
  ch('q4', 'detail', 'Varför kontrollerar apotekaren mormors läkemedelslista?', ['För att se att medicinerna passar ihop', 'För att räkna pengar', 'För att boka en tid', 'För att läsa Fass'],
     'Apotekaren kontrollerar att medicinerna inte passar dåligt ihop.', '{薬|くすり}の{飲|の}み{合|あ}わせが{悪|わる}くないかを{確|たし}かめるためです。'),
  tf('q5', 'inference', 'Mormor tar mycket medicin.', True,
     'Mormor har redan köpt mycket medicin i år.', 'おばあさんは{今年|ことし}すでにたくさんの{薬|くすり}を{買|か}っているので、{多|おお}くの{薬|くすり}を{飲|の}んでいると{考|かんが}えられます。')])
conv = ('Ni pratar om recept och om att hämta ut medicin.',
 ['Hur hämtar man ut medicin på recept i Japan?', 'Skulle du välja ett billigare läkemedel med samma verksamma substans?', 'Har du frågat en apotekare om råd?', 'Varför är vissa läkemedel receptbelagda?'])
v3(126, 'recept-och-apotek', 'Recept och apotek', '{処方箋|しょほうせん}と{薬局|やっきょく}',
   'Lär dig hämta ut medicin på recept, förstå vad farmaceuten säger om billigare läkemedel och veta hur skyddet mot höga kostnader fungerar.',
   '{処方箋|しょほうせん}の{薬|くすり}を{受|う}け{取|と}り、{安|やす}い{薬|くすり}についての{薬剤師|やくざいし}の{説明|せつめい}を{理解|りかい}し、{高|たか}い{医療費|いりょうひ}から{守|まも}る{制度|せいど}のしくみがわかるようになります。',
   'B2', reading, conv, tags=['hälsa', 'läkemedel', 'apotek'],
   factSources=[('Högkostnadsskyddet för läkemedel gör att man under tolv månader betalar högst ett visst belopp för receptbelagda läkemedel', 'TLV, tlv.se', 'årligen')])
