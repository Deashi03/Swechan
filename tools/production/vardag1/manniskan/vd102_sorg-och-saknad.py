import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from vd import *
fix('s.saknad-känsla.1', usageNote={
    'sv': 'Ordet saknad kan också beskriva något som inte finns där det ska: en saknad väska (en väska som man inte hittar).',
    'ja': '「saknad」は「{見|み}つからない」という{意味|いみ}で{物|もの}を{説明|せつめい}することもあります：en saknad väska（{見|み}つからないかばん）。'})
fix('s.nedstämd.1', synonyms=[{'senseId': 's.deppig.1', 'relation': 'near'}], usageNote={
    'sv': 'Nedstämd är man under en längre tid. Sorgsen beskriver mest hur någon ser ut just nu.',
    'ja': '「nedstämd」はある{程度|ていど}{長|なが}い{間|あいだ}{続|つづ}く{気持|きも}ちです。「sorgsen」は{主|おも}に{今|いま}の{様子|ようす}を{表|あらわ}します。'})
fix('s.förtvivlad.1', explanation={
    'sv': 'Förtvivlad är ett starkt ord för en känsla där man är så ledsen eller orolig att man inte vet vad man ska göra. Man kan vara förtvivlad efter en stor förlust eller när något går helt fel. Ordet är starkare än ledsen och används ofta om en kort tid av mycket stark sorg.',
    'ja': '「förtvivlad」は、{悲|かな}しみや{心配|しんぱい}のあまり、どうすればいいかまったくわからない{状態|じょうたい}を{表|あらわ}す{強|つよ}い{言葉|ことば}です。{大切|たいせつ}なものを{失|うしな}ったときや、{何|なに}かがまったくうまくいかないときに{使|つか}います。「ledsen（{悲|かな}しい）」より{強|つよ}く、とても{強|つよ}い{悲|かな}しみの{短|みじか}い{時間|じかん}について{使|つか}うことが{多|おお}いです。'})
reading = ('Morfar', [
 'Eriks morfar har dött. Han blev nittio år. Erik är full av sorg. Han var mycket nära sin morfar, och saknaden är stor.',
 'Den första veckan är Erik sorgsen och nedstämd. Han vill inte träffa någon. Ibland är han förtvivlad och gråter länge.',
 'Aiko försöker trösta honom. Hon lagar mat och sitter bredvid honom. – Det är okej att sörja, säger hon. Att hon är där är en stor tröst för Erik.',
 'På fredagen är det begravning. Många människor har kommit för att ta farväl av morfar. Erik är rädd att han ska börja gråta när han håller sitt tal. Det är svårt, men han klarar det. Efteråt kommer gamla vänner till morfar fram. – Jag beklagar sorgen, säger de.',
 'Aiko minns sin egen sorg när hennes mormor dog i Japan. Hon kunde inte resa hem, och hon saknade sin familj mycket. Några veckor senare är Erik fortfarande ledsen ibland, men det blir lite lättare varje dag.'],
 [ch('q1', 'detail', 'Hur gammal blev Eriks morfar?', ['Nittio år', 'Sjuttio år', 'Åttio år', 'Hundra år'],
     'Han blev nittio år.', '90{歳|さい}でした。'),
  ch('q2', 'detail', 'Vad gör Aiko för att trösta Erik?', ['Hon lagar mat och sitter bredvid honom', 'Hon ringer hans mamma', 'Hon köper blommor', 'Hon tar med honom på en resa'],
     'Hon lagar mat och sitter bredvid honom.', '{料理|りょうり}をして、そばに{座|すわ}ります。'),
  tf('q3', 'detail', 'Erik klarar inte att hålla sitt tal.', False,
     'Det är svårt, men han klarar det.', '{難|むずか}しかったけれど、エリックは{最後|さいご}まで{話|はな}すことができました。'),
  ch('q4', 'usage', 'När säger man ”Jag beklagar sorgen”?', ['Till någon som har förlorat en person som stod en nära', 'Till någon som fyller år', 'Till någon som ska resa bort', 'Till någon som har fått ett nytt jobb'],
     '– Jag beklagar sorgen, säger de.', '「Jag beklagar sorgen」は「お{悔|く}やみ{申|もう}し{上|あ}げます」という{意味|いみ}で、{大切|たいせつ}な{人|ひと}を{亡|な}くした{人|ひと}に{言|い}います。'),
  tf('q5', 'inference', 'Aiko förstår hur Erik känner sig.', True,
     'Aiko minns sin egen sorg när hennes mormor dog i Japan.', 'アイコは{自分|じぶん}も{祖母|そぼ}を{亡|な}くしたので、{同|おな}じ{悲|かな}しみを{知|し}っています。')])
conv = ('Ni pratar om sorg och saknad.',
 ['Hur tröstar man någon i Japan?', 'Vad säger man på en begravning i Japan?', 'Vem eller vad saknar du mest när du är långt hemifrån?', 'Vad gör du när du känner dig nedstämd?'])
vd(102, 'sorg-och-saknad', 'Sorg och saknad', '{悲|かな}しみと{寂|さび}しさ',
   'Lär dig prata om sorg och saknad, trösta någon som har förlorat en närstående och veta vad man säger på en begravning.',
   '{悲|かな}しみや{寂|さび}しさについて{話|はな}し、{大切|たいせつ}な{人|ひと}を{亡|な}くした{人|ひと}を{慰|なぐさ}め、{葬式|そうしき}で{何|なん}と{言|い}えばいいかがわかるようになります。',
   'B1', reading, conv, tags=['känslor', 'sorg'])
