import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v3 import *
fix('s.skälla-ut.1', explanation={'sv': 'Att skälla ut någon betyder att man säger mycket argt och högt att personen har gjort fel. Det är starkare än att säga till, och uttrycket låter lite hårt och vardagligt. Den som blir utskälld känner sig ofta liten och sårad. Att höja rösten är bara att prata högre, och att gräla gör två personer med varandra, men när man skäller ut någon är det bara den ena som är arg.',
 'ja': 'skälla ut は、{相手|あいて}が{間違|まちが}ったことをしたと、とても{怒|おこ}って{大|おお}きな{声|こえ}で{言|い}うことです。säga till（{注意|ちゅうい}する）より{強|つよ}く、{少|すこ}しきつくて、くだけた{響|ひび}きがあります。{叱|しか}りつけられた{人|ひと}は、{小|ちい}さくなって{傷|きず}つくことが{多|おお}いです。höja rösten は{声|こえ}を{大|おお}きくすることだけで、gräla は2{人|ふたり}がお{互|たが}いにすることです。でも skälla ut では、{怒|おこ}っているのは{片方|かたほう}だけです。'})
reading = ('Dålig stämning på jobbet', [
 'På Karins jobb är det dålig stämning. Hon och Jonas har varit på kant med varandra sedan i våras. De bråkar om små saker, till exempel om vem som ska tömma diskmaskinen.',
 'I måndags gick det fel igen: Karin och Jonas hamnade i gräl. Jonas gav Karin en gliring om att hon alltid kommer sent. Karin svarade spydigt. Hon trodde att han ville provocera henne.',
 'Diskussionen blev mer och mer hetsig. Båda höjde rösten, och snart grälade de så att alla hörde. Jonas slängde ur sig något som förolämpade Karin. Då kom chefen och skällde ut dem båda.',
 'Deras kollega Kenji satt tyst vid sitt bord. Han är lite konflikträdd. Han var rädd att en liten osämja skulle eskalera till en stor konflikt. I Japan visar man sällan öppet att man är arg på jobbet, tänkte han.',
 'Hemma väntade nästa problem. Kenjis grannar har en tvist om ett staket mellan sina hus. Kenji skrattade trött: det verkar som om alla bråkar just nu.'],
 [ch('q1', 'detail', 'Vad bråkar Karin och Jonas om?', ['Små saker, som disken', 'Lönen', 'Semestern', 'Ett nytt projekt'],
     'De bråkar om små saker, till exempel om vem som ska tömma diskmaskinen.', '{食洗機|しょくせんき}を{誰|だれ}が{空|から}にするかなど、{小|ちい}さなことでけんかしています。'),
  ch('q2', 'inference', 'Varför svarade Karin spydigt?', ['Jonas gav henne en gliring.', 'Chefen skällde ut henne.', 'Hon var sjuk.', 'Kenji var arg på henne.'],
     'Jonas gav Karin en gliring om att hon alltid kommer sent.', 'ヨナスに「いつも{遅|おく}れて{来|く}る」と{嫌味|いやみ}を{言|い}われたからです。'),
  tf('q3', 'detail', 'Det var bara Jonas som chefen skällde ut.', False,
     'Då kom chefen och skällde ut dem båda.', '{上司|じょうし}は{二人|ふたり}ともどなりつけました。'),
  ch('q4', 'usage', 'Vad betyder det att en konflikt eskalerar?', ['Den blir större och värre.', 'Den tar slut.', 'Den blir rolig.', 'Den blir hemlig.'],
     'Han var rädd att en liten osämja skulle eskalera till en stor konflikt.', '「eskalera」は、{対立|たいりつ}がだんだん{大|おお}きく、{悪|わる}くなることです。'),
  tf('q5', 'inference', 'Kenji tycker om att vara med när folk grälar.', False,
     'Han är lite konflikträdd.', 'ケンジは{対立|たいりつ}が{苦手|にがて}で、{黙|だま}って{座|すわ}っていました。')])
conv = ('Ni pratar om bråk och gräl på jobbet, med grannar och i familjen.',
 ['Vad bråkar folk ofta om på en arbetsplats?', 'Är du konflikträdd, eller säger du vad du tycker?',
  'Hur kan man stoppa ett gräl innan det eskalerar?', 'Hur visar man att man är arg i ditt land?'])
v3(3, 'braka-och-grala', 'Bråka och gräla', 'けんかと{口論|こうろん}',
   'Lär dig prata om bråk och gräl: hur en konflikt börjar och växer, vad som provocerar och sårar, och hur det känns när det är dålig stämning.',
   'けんかや{口論|こうろん}について{話|はな}せるようになります。{争|あらそ}いがどう{始|はじ}まって{大|おお}きくなるか、{何|なに}が{人|ひと}を{怒|おこ}らせたり{傷|きず}つけたりするか、{気|き}まずい{雰囲気|ふんいき}がどんなものかを{学|まな}びます。',
   'B2', reading, conv, tags=['vardag', 'konflikt', 'kommunikation'])
