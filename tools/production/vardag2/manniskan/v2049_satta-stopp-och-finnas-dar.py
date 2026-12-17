import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v2 import *

fix('s.kompromisslös.1', explanation={'sv': 'Kompromisslös betyder att man inte ger efter alls och inte vill mötas på mitten. Det kan vara negativt, när någon aldrig vill ändra sig i ett bråk. Men det kan också vara positivt, till exempel om en person är kompromisslös när det gäller säkerhet eller ärlighet.',
    'ja': '「kompromisslös」は、まったく{譲|ゆず}らず、{歩|あゆ}み{寄|よ}ろうとしないという{意味|いみ}です。けんかで{決|けっ}して{考|かんが}えを{変|か}えようとしないときのように{否定的|ひていてき}な{意味|いみ}にもなりますが、{安全|あんぜん}や{正直|しょうじき}さについて{一切|いっさい}{妥協|だきょう}しない{人|ひと}のように、{肯定的|こうていてき}な{意味|いみ}にもなります。'},
    synonyms=[{'senseId': 's.envis.1', 'relation': 'near'}])
fix('s.stötta.2', examples=[{'sv': 'Byggarna stöttade taket med starka pelare medan de bytte väggen.', 'ja': '{作業員|さぎょういん}たちは{壁|かべ}を{取|と}り{替|か}える{間|あいだ}、{丈夫|じょうぶ}な{柱|はしら}で{天井|てんじょう}を{支|ささ}えました。'},
                            {'sv': 'Taket måste stöttas upp innan väggen rivs.', 'ja': '{壁|かべ}を{壊|こわ}す{前|まえ}に、{天井|てんじょう}を{支柱|しちゅう}で{支|ささ}えなければなりません。'}])

reading = ('En stökig vecka', [
 'Eva har tre pojkar. Den förstfödda, Albin, är fjorton år. Hans små bröder Nils och Olle bråkar ofta om datorn, och den här veckan är det värre än vanligt.',
 'På tisdagen skriker de så att grannarna hör. Eva bestämmer sig för att ingripa. – Nu får det vara nog! säger hon. Hon är kompromisslös: ingen dator för någon i två dagar.',
 'Efter två dagar gör bröderna en deal: Nils får datorn före middagen och Olle efter. Eva tycker att det är bra. Det var bättre att de själva hittade en lösning än att hon gjorde det åt dem. Så kunde hon sätta stopp för bråket.',
 'Albin har andra tankar. Hans bästa vän Simon går igenom en svår tid. Simons föräldrar ska skiljas, och Simon har slutat göra läxor. – Hur kan jag stötta honom? frågar Albin.',
 '– Det viktigaste är att du finns där och lyssnar, säger Eva. Och gör inte hans läxor åt honom. Visa hellre hur han kan göra. Det är hjälp till självhjälp.',
 ], [
  ch('q1', 'detail', 'Vad bråkar Nils och Olle om?', ['Datorn', 'Maten', 'Sina rum', 'Läxorna'],
     'Hans små bröder Nils och Olle bråkar ofta om datorn, och den här veckan är det värre än vanligt.', 'ニルスとオッレはよくパソコンのことでけんかをします。'),
  tf('q2', 'detail', 'Eva låter bröderna fortsätta använda datorn efter bråket.', False,
     'Hon är kompromisslös: ingen dator för någon i två dagar.', 'エヴァは{一歩|いっぽ}も{譲|ゆず}らず、2{日間|ふつかかん}は{誰|だれ}もパソコンを{使|つか}えないことにしました。'),
  ch('q3', 'usage', 'Vad betyder det att bröderna gör en ”deal”?', ['De kommer överens så att båda får något.', 'De slutar prata med varandra.', 'De köper en ny dator.', 'De ber mamma bestämma.'],
     'Efter två dagar gör bröderna en deal: Nils får datorn före middagen och Olle efter.', '{兄弟|きょうだい}は、ニルスが{夕食|ゆうしょく}の{前|まえ}、オッレが{後|あと}にパソコンを{使|つか}うと{取|と}り{決|き}めました。'),
  ch('q4', 'detail', 'Varför har Simon det svårt?', ['Hans föräldrar ska skiljas.', 'Han har flyttat.', 'Han är sjuk.', 'Han har bråkat med Albin.'],
     'Simons föräldrar ska skiljas, och Simon har slutat göra läxor.', 'シモンの{両親|りょうしん}は{離婚|りこん}することになっています。'),
  tf('q5', 'inference', 'Eva vill att Albin ska hjälpa Simon att klara läxorna själv.', True,
     'Visa hellre hur han kan göra.', 'エヴァは、シモンの{代|か}わりに{宿題|しゅくだい}をするのではなく、やり{方|かた}を{見|み}せるようにと{言|い}っています。'),
 ])
conv = ('Ni pratar om att stoppa bråk och om att stötta en vän.',
 ['När tycker du att en vuxen ska ingripa när barn bråkar?', 'Hur kan man stötta en vän som går igenom en svår tid?', 'Har du gjort en deal med ett syskon eller en vän? Vad var det?', 'Vad är ett bra exempel på hjälp till självhjälp?'])
v2(49, 'satta-stopp-och-finnas-dar', 'Sätta stopp och finnas där', 'やめさせることと、そばにいること',
   'Lär dig säga ifrån när ett bråk har gått för långt, hitta en lösning tillsammans och stötta någon som har det svårt.',
   'けんかが{行|い}き{過|す}ぎたときにはっきり{言|い}い、{一緒|いっしょ}に{解決|かいけつ}{策|さく}を{見|み}つけ、つらい{思|おも}いをしている{人|ひと}を{支|ささ}えることができるようになります。',
   'B2', reading, conv, tags=['vardag', 'familj', 'relationer'])
