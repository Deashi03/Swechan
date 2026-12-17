import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fo import *

fix('s.hijra.1', usageNote=None, explanation={'sv': 'Hijra är ett ord på arabiska som betyder ungefär att flytta bort från sitt hem. Muhammed och hans anhängare lämnade Mecka eftersom de inte var trygga där. I Medina blev de väl mottagna, och där kunde de bygga upp den första muslimska gemenskapen.',
    'ja': '「hijra」はアラビア{語|ご}で、だいたい「{故郷|こきょう}を{離|はな}れて{移|うつ}り{住|す}むこと」という{意味|いみ}です。ムハンマドと{信奉者|しんぽうしゃ}たちは、メッカでは{安全|あんぜん}ではなかったため、そこを{離|はな}れました。メディナでは{温|あたた}かく{迎|むか}えられ、{最初|さいしょ}のムスリムの{共同体|きょうどうたい}を{築|きず}くことができました。'})

reading = ('Muhammeds liv och de första kaliferna', [
 'Profeten Muhammed föddes i staden Mecka i Arabien omkring år 570. Mecka låg i en öken, men staden var rik på handel. Karavaner med kameler gick mellan oaserna, och många i Mecka var köpmän.',
 'Muhammed blev föräldralös tidigt och växte upp hos sin farfar och sedan hos sin farbror. Som ung arbetade han med handel. Enligt den muslimska traditionen fick han år 610 sin första uppenbarelse i en grotta utanför staden. Han började berätta att det bara finns en gud och att han själv var Guds budbärare.',
 'Många i Mecka tyckte inte om hans budskap, och de första muslimerna drabbades av förföljelse. År 622 flyttade Muhammed och hans anhängare till staden Medina. Den flytten kallas hijra, och den muslimska tideräkningen börjar det året.',
 'I Medina blev Muhammed både religiös och politisk ledare. År 630 kom han tillbaka till Mecka. När han dog år 632 hade han förenat en stor del av Arabien.',
 'Efter hans död valde muslimerna en ny ledare, en kalif. Den första kalifen var Abu Bakr, som hade varit en av Muhammeds närmaste vänner. Under de första hundra åren växte kalifatet mycket snabbt. Till slut sträckte det sig från Spanien i väster till Indien i öster.',
 ], [
 ch('q1', 'detail', 'Vad arbetade många människor i Mecka med?', ['Handel', 'Fiske', 'Jordbruk', 'Musik'],
    'Karavaner med kameler gick mellan oaserna, och många i Mecka var köpmän.',
    'メッカの{多|おお}くの{人|ひと}は{商人|しょうにん}でした。'),
 ch('q2', 'inference', 'Varför flyttade Muhammed och hans anhängare till Medina?', ['De var inte trygga i Mecka', 'De ville bli köpmän', 'Det fanns inget vatten i Mecka', 'Kalifen bodde där'],
    'Många i Mecka tyckte inte om hans budskap, och de första muslimerna drabbades av förföljelse.',
    'メッカでは{迫害|はくがい}を{受|う}けたので、メディナへ{移|うつ}りました。'),
 tf('q3', 'detail', 'Den muslimska tideräkningen börjar år 570.', False,
    'Den flytten kallas hijra, och den muslimska tideräkningen börjar det året.',
    'イスラム{教|きょう}の{紀年法|きねんほう}は、ヒジュラの{年|とし}である622{年|ねん}から{始|はじ}まります。'),
 ch('q4', 'usage', 'Vad betyder det att Muhammed förenade en stor del av Arabien?', ['Han fick många grupper att bli en enda', 'Han reste runt i hela Arabien', 'Han byggde många städer', 'Han delade landet i flera delar'],
    'När han dog år 632 hade han förenat en stor del av Arabien.',
    '「förena」は、いくつかの{集団|しゅうだん}を{一|ひと}つにまとめることです。'),
 tf('q5', 'detail', 'Abu Bakr blev den första kalifen.', True,
    'Den första kalifen var Abu Bakr, som hade varit en av Muhammeds närmaste vänner.',
    '{最初|さいしょ}のカリフはアブー・バクルでした。'),
 ])
conv = ('Ni pratar om profeten Muhammeds tid och om livet i öknen.',
 ['Vad tror du var svårt med att resa i en karavan genom öknen?', 'Varför var handelsvägarna viktiga för Mecka?',
  'Vilka andra tideräkningar känner du till, till exempel i Japan?', 'Varför tror du att kalifatet kunde växa så snabbt?'])
fo(222, 'profeten-muhammeds-tid', 'Profeten Muhammeds tid', '{預言者|よげんしゃ}ムハンマドの{時代|じだい}',
   'Lär dig berätta om profeten Muhammeds liv, om hijra och om de första kaliferna.',
   '{預言者|よげんしゃ}ムハンマドの{生涯|しょうがい}、ヒジュラ、そして{初期|しょき}のカリフについて{話|はな}せるようになります。',
   'B1', reading, conv, tags=['historia', 'religion', 'islam'],
   factSources=[
    ('Muhammed föddes i Mecka omkring år 570, blev tidigt föräldralös och växte upp hos sin farfar och sedan hos sin farbror Abu Talib.', 'Nationalencyklopedin, uppslagsordet Muhammed', 'aldrig'),
    ('Enligt traditionen fick Muhammed sin första uppenbarelse år 610. År 622 utvandrade han till Medina (hijra), och den islamiska tideräkningen räknas från detta år. År 630 intog han Mecka och vid hans död 632 var stora delar av Arabiska halvön förenade.', 'Nationalencyklopedin, uppslagsorden Muhammed och hijra', 'aldrig'),
    ('Abu Bakr blev den förste kalifen år 632. Under umayyaderna i början av 700-talet sträckte sig kalifatet från Spanien till Indus.', 'Nationalencyklopedin, uppslagsorden Abu Bakr och kalifat', 'aldrig')])
