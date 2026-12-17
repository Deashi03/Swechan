import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fo import *
fix('s.klippa-verb.2', examples=[
 {'sv': 'Hon klipper bort ett ställe där någon hostar i början av låten.', 'ja': '{彼女|かのじょ}は、{曲|きょく}の{始|はじ}めでだれかが{咳|せき}をしているところを{編集|へんしゅう}で{取|と}り{除|のぞ}きます。'}])
fix('s.sfär.1',
 examples=[{'sv': 'En fotboll har nästan formen av en sfär.', 'ja': 'サッカーボールはほとんど{球|きゅう}の{形|かたち}をしています。'},
  {'sv': 'Hur man än drar i en sfär blir den aldrig en munk, eftersom den saknar hål.', 'ja': '{球面|きゅうめん}には{穴|あな}がないので、どんなに{引|ひ}っ{張|ぱ}ってもドーナツにはなりません。'}],
 explanation={
 'sv': 'Ordet sfär används mest i matematik och naturvetenskap. Ett klot är hela den runda kroppen, medan en sfär bara är ytan. En sfär har inget hål. Därför kan man i topologi inte göra om en sfär till en munk. Ordet sfär kan också betyda ett område i livet, till exempel den privata sfären.',
 'ja': '「sfär」は{主|おも}に{数学|すうがく}や{自然科学|しぜんかがく}で{使|つか}います。「klot」は{中身|なかみ}の{詰|つ}まった{丸|まる}い{立体|りったい}{全体|ぜんたい}、「sfär」はその{表面|ひょうめん}だけを{指|さ}します。{球面|きゅうめん}には{穴|あな}がないので、{位相幾何学|いそうきかがく}では{球面|きゅうめん}をドーナツの{形|かたち}に{変|か}えることはできません。「den privata sfären（{私生活|しせいかつ}の{領域|りょういき}）」のように、{生活|せいかつ}の{領域|りょういき}という{意味|いみ}もあります。'})
reading = ('Nya tal och nya former', [
 'Inget vanligt tal gånger sig självt blir negativt. Därför har andragradsekvationen x² = −1 ingen lösning bland de reella talen, alltså talen på tallinjen. Det finns helt enkelt ingen kvadratrot ur −1 där.',
 'För flera hundra år sedan började matematiker ändå räkna med ett nytt tal, den imaginära enheten i, där i · i = −1. Med i kan man bilda komplexa tal, till exempel 3 + 2i. Talet 3 kallas realdelen. Alla reella tal är också komplexa tal, med 0 framför i.',
 'Med komplexa tal har varje andragradsekvation lösningar. Ekvationen x² = −4 har till exempel lösningarna 2i och −2i. Komplexa tal används i dag mycket i fysik och teknik, till exempel när man räknar på elektrisk ström.',
 'En annan del av matematiken där man tänker på ett nytt sätt är topologi. Där får man böja och dra i en form, men inte klippa eller limma. Det viktiga är hur många hål formen har. En munk har ett hål, men en sfär, som ytan på en boll, har inget.',
 'Ett känt exempel är möbiusbandet. Man vrider en pappersremsa ett halvt varv och limmar ihop ändarna. Bandet har bara en sida, och om man klipper det på mitten får man inte två ringar utan en enda lång ring.'],
 [tf('q1', 'detail', 'Ekvationen x² = −1 har en lösning bland de reella talen.', False,
     'Därför har andragradsekvationen x² = −1 ingen lösning bland de reella talen, alltså talen på tallinjen.', '{実数|じっすう}の{中|なか}には、x² = −1 の{解|かい}はありません。'),
  ch('q2', 'detail', 'Vad är realdelen i 3 + 2i?', ['3', '2', '2i', '5'],
     'Talet 3 kallas realdelen.', '3 + 2i の{実部|じつぶ}は3です。'),
  ch('q3', 'detail', 'Vilka lösningar har x² = −4?', ['2i och −2i', '2 och −2', '4i och −4i', 'Inga lösningar'],
     'Ekvationen x² = −4 har till exempel lösningarna 2i och −2i.', 'x² = −4 の{解|かい}は 2i と −2i です。'),
  ch('q4', 'usage', 'Vad får man inte göra med en form i topologi?', ['Klippa eller limma', 'Böja den', 'Dra i den', 'Räkna dess hål'],
     'Där får man böja och dra i en form, men inte klippa eller limma.', 'トポロジーでは、{曲|ま}げたり{引|ひ}っ{張|ぱ}ったりはできますが、{切|き}ったり{貼|は}ったりはできません。'),
  tf('q5', 'inference', 'Ett möbiusband blir två ringar om man klipper det på mitten.', False,
     'Bandet har bara en sida, och om man klipper det på mitten får man inte två ringar utan en enda lång ring.', 'メビウスの{帯|おび}を{真|ま}ん{中|なか}で{切|き}ると、{一|ひと}つの{長|なが}い{輪|わ}になります。')])
conv = ('Ni pratar om tal och former som känns konstiga först.',
 ['Hur skulle du förklara för en vän varför det inte finns någon kvadratrot ur −1 bland de vanliga talen?', 'Vill du pröva att göra ett möbiusband av papper? Vad tror du händer?',
  'Vilka saker hemma har inget hål, ett hål eller två hål?', 'Varför tror du att matematiker hittar på nya sorters tal?'])
fo(148, 'komplexa-tal-och-topologi', 'Komplexa tal och topologi', '{複素数|ふくそすう}と{位相幾何学|いそうきかがく}',
   'Lär dig förklara varför man behöver komplexa tal för att lösa vissa ekvationer, och beskriva hur man i topologi jämför former efter antalet hål.',
   'ある{方程式|ほうていしき}を{解|と}くのになぜ{複素数|ふくそすう}が{必要|ひつよう}なのかを{説明|せつめい}し、{位相幾何学|いそうきかがく}で{穴|あな}の{数|かず}によって{形|かたち}を{比|くら}べる{方法|ほうほう}を{説明|せつめい}できるようになります。',
   'C1', reading, conv, tags=['matematik', 'algebra', 'geometri'])
