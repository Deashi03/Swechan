import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fo import *
fix('s.rulett.1',
 examples=[{'sv': 'Hon spelade på rött i ruletten.', 'ja': '{彼女|かのじょ}はルーレットで{赤|あか}に{賭|か}けました。'},
  {'sv': 'Ruletten i Europa har 37 nummer: talen 1 till 36 och nollan.', 'ja': 'ヨーロッパのルーレットには、1から36までとゼロの、37の{番号|ばんごう}があります。'}],
 explanation={
 'sv': 'I rulett snurrar ett hjul med nummer, och en liten kula stannar till slut på ett nummer. Man kan spela pengar på ett nummer eller på rött eller svart. Hjulet har inget minne, så varje snurr är oberoende av det förra. Eftersom det också finns ett grönt nummer, nollan, vinner den som äger spelet i längden.',
 'ja': 'ルーレットでは、{番号|ばんごう}のついた{円盤|えんばん}が{回|まわ}り、{小|ちい}さな{玉|たま}が{最後|さいご}にどれかの{番号|ばんごう}に{止|と}まります。1つの{番号|ばんごう}や、{赤|あか}か{黒|くろ}にお{金|かね}を{賭|か}けることができます。{円盤|えんばん}には{記憶|きおく}がないので、{毎回|まいかい}の{回転|かいてん}は{前|まえ}の{回転|かいてん}と{独立|どくりつ}です。{緑|みどり}のゼロもあるため、{長|なが}い{目|め}で{見|み}るとゲームを{持|も}っている{側|がわ}が{勝|か}ちます。'})
fix('s.kombinatorik.1', examples=[
 {'sv': 'Med lite kombinatorik kan man räkna ut hur många olika koder med fyra siffror det finns.', 'ja': '{少|すこ}し{場合|ばあい}の{数|かず}を{使|つか}えば、4{桁|けた}の{暗証番号|あんしょうばんごう}が{何通|なんとお}りあるか{計算|けいさん}できます。'},
 {'sv': 'I kombinatoriken skiljer man på permutationer och kombinationer.', 'ja': '{組|く}み{合|あ}わせ{論|ろん}では、{順列|じゅんれつ}と{組|く}み{合|あ}わせを{区別|くべつ}します。'}])
reading = ('När chansen inte ändras', [
 'Två händelser är oberoende om den ena inte påverkar chansen för den andra. En tärning har inget minne. Om man har fått fem ettor i rad, är chansen för en sexa i nästa kast ändå en sjättedel. Samma sak gäller rulett: varje snurr är oberoende av det förra, hur många gånger det än har blivit rött i rad.',
 'För oberoende händelser tar man sannolikheterna gånger varandra. Chansen att få två sexor med två tärningar är 1/6 · 1/6 = 1/36.',
 'Det blir annorlunda om man drar kulor ur en urna utan återläggning. I urnan finns tre röda och två blå kulor. Om man först drar en röd kula och inte lägger tillbaka den, finns bara två röda kvar av fyra. Chansen för röd har alltså ändrats, och försöken är inte oberoende.',
 'Kombinatorik hjälper oss att räkna möjligheter. En permutation är ett sätt att ställa saker i ordning. Tre böcker kan ställas på en hylla på 3! = 3 · 2 · 1 = 6 sätt. Talet 3! läses tre fakultet.',
 'Även i vården räknar man med sannolikheter. Ett snabbtest kan ibland visa fel. För att se hur ofta det händer kan man ställa upp resultaten i en fyrfältstabell, med sjuka och friska personer på raderna och positiva och negativa test i kolumnerna.'],
 [ch('q1', 'detail', 'Hur stor är chansen för en sexa efter fem ettor i rad?', ['En sjättedel', 'Större än en sjättedel', 'Mindre än en sjättedel', 'Noll'],
     'Om man har fått fem ettor i rad, är chansen för en sexa i nästa kast ändå en sjättedel.', 'サイコロには{記憶|きおく}がないので、6が{出|で}る{確率|かくりつ}は6{分|ぶん}の1のままです。'),
  ch('q2', 'detail', 'Hur stor är chansen att få två sexor med två tärningar?', ['1/36', '1/6', '2/6', '1/12'],
     'Chansen att få två sexor med två tärningar är 1/6 · 1/6 = 1/36.', '1/6 × 1/6 ＝ 1/36 です。'),
  tf('q3', 'inference', 'När man drar kulor utan återläggning ändras chansen för nästa kula.', True,
     'Chansen för röd har alltså ändrats, och försöken är inte oberoende.', '{戻|もど}さずに{取|と}り{出|だ}すと{残|のこ}りの{玉|たま}が{変|か}わるので、{確率|かくりつ}も{変|か}わります。'),
  ch('q4', 'usage', 'På hur många sätt kan tre böcker ställas i ordning på en hylla?', ['6', '3', '9', '27'],
     'Tre böcker kan ställas på en hylla på 3! = 3 · 2 · 1 = 6 sätt.', '3! ＝ 3 · 2 · 1 ＝ 6{通|とお}りです。'),
  tf('q5', 'detail', 'I fyrfältstabellen står sjuka och friska personer i kolumnerna.', False,
     'För att se hur ofta det händer kan man ställa upp resultaten i en fyrfältstabell, med sjuka och friska personer på raderna och positiva och negativa test i kolumnerna.', '{病気|びょうき}の{人|ひと}と{健康|けんこう}な{人|ひと}は{行|ぎょう}に、{陽性|ようせい}と{陰性|いんせい}は{列|れつ}に{書|か}きます。')])
conv = ('Ni pratar om tur, otur och sannolikhet.',
 ['Har du någon gång trott att du ”borde” vinna efter många förluster i rad?', 'Varför tror du att många tror att en tärning eller ett hjul har ett minne?',
  'Hur många olika sätt kan din familj eller dina vänner sitta runt ett bord?', 'Har du gjort ett snabbtest? Litade du på svaret?'])
fo(105, 'oberoende-handelser', 'Oberoende händelser', '{独立|どくりつ}な{事象|じしょう}',
   'Lär dig avgöra om händelser påverkar varandra, räkna ut sannolikheten att två saker händer och räkna på hur många sätt man kan ställa saker i ordning.',
   '{事象|じしょう}が{互|たが}いに{影響|えいきょう}し{合|あ}うかどうかを{判断|はんだん}し、2つのことが{起|お}こる{確率|かくりつ}や、ものを{並|なら}べる{方法|ほうほう}が{何通|なんとお}りあるかを{計算|けいさん}できるようになります。',
   'C1', reading, conv, tags=['matematik', 'sannolikhet'])
