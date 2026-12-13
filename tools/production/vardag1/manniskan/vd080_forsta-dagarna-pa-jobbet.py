import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from vd import *
fix('s.anställning.1', examples=[{'sv': 'Jonas har fått sin första anställning.', 'ja': 'ヨナスは{初|はじ}めて{仕事|しごと}に{就|つ}きました。'}])
fix('s.provanställning.1', examples=[
    {'sv': 'Jonas har sex månaders provanställning.', 'ja': 'ヨナスには6か{月|げつ}の{試用期間|しようきかん}があります。'},
    {'sv': 'Efter provanställningen fick hon en fast anställning.', 'ja': '{試用|しよう}{期間|きかん}のあと、{彼女|かのじょ}は{正社員|せいしゃいん}になりました。'}])
reading = ('Jonas första jobb', [
 'Jonas är 25 och har pluggat i fem år. Nu är det dags för arbetslivet. Under utbildningen hade han en praktikplats på ett företag i Göteborg, och det gav honom lite arbetslivserfarenhet.',
 'Nu har Jonas fått sin första anställning, på samma företag. Hans arbetsgivare har gett honom sex månaders provanställning. Jonas är nervös. Som nyanställd vill han visa framfötterna.',
 'Den första dagen har alla nya introduktion. Jonas får ett passerkort, en dator och en handledare, Sofia. De första veckorna ska han gå bredvid henne. Sofia har jobbat där i tio år och har lärt upp många nya kollegor.',
 'Klockan tre samlas alla i personalrummet och tar en fika. Sofia säger att det är viktigt att vara med, för där lär man känna sina kollegor.',
 'På fredagen går några kollegor ut och äter efter jobbet, och Jonas följer med. Han är trött men glad. – Det här är början på vuxenlivet, tänker han.'],
 [ch('q1', 'detail', 'Var fick Jonas arbetslivserfarenhet under utbildningen?', ['På en praktikplats', 'På ett sommarjobb i en butik', 'På en restaurang', 'På en kvällskurs'],
     'Under utbildningen hade han en praktikplats på ett företag i Göteborg, och det gav honom lite arbetslivserfarenhet.', '{在学中|ざいがくちゅう}にヨーテボリの{会社|かいしゃ}で{実習|じっしゅう}をして、{少|すこ}し{職務経験|しょくむけいけん}を{得|え}ました。'),
  ch('q2', 'detail', 'Hur lång är Jonas provanställning?', ['Sex månader', 'En månad', 'Ett år', 'Två veckor'],
     'Hans arbetsgivare har gett honom sex månaders provanställning.', '{雇用主|こようぬし}はヨナスに6か{月|げつ}の{試用期間|しようきかん}を{与|あた}えました。'),
  ch('q3', 'usage', 'Jonas vill ”visa framfötterna”. Vad betyder det?', ['Han vill visa att han är duktig', 'Han vill gå hem tidigt', 'Han vill köpa nya skor', 'Han vill byta jobb'],
     'Som nyanställd vill han visa framfötterna.', '「visa framfötterna」は、{自分|じぶん}の{実力|じつりょく}を{見|み}せるという{意味|いみ}です。'),
  ch('q4', 'detail', 'Varför ska Jonas vara med på fikan, enligt Sofia?', ['Där lär man känna sina kollegor', 'Där får man sin lön', 'Där har man introduktion', 'Där får man sitt passerkort'],
     'Sofia säger att det är viktigt att vara med, för där lär man känna sina kollegor.', 'そこで{同僚|どうりょう}と{知|し}り{合|あ}えるからだと、ソフィアは{言|い}います。'),
  tf('q5', 'inference', 'Sofia kan mycket om jobbet.', True,
     'Sofia har jobbat där i tio år och har lärt upp många nya kollegor.', 'ソフィアは10{年|ねん}{働|はたら}いていて、{多|おお}くの{新人|しんじん}を{教|おし}えてきたので、{経験|けいけん}が{豊富|ほうふ}です。')])
conv = ('Ni pratar om att börja på sitt första jobb.',
 ['Hur var din första dag på ett nytt jobb?', 'Vad är bra med en praktikplats?', 'Vad tycker du om provanställning?', 'Fikar man med kollegorna på jobbet i Japan?'])
vd(80, 'forsta-dagarna-pa-jobbet', 'Första dagarna på jobbet', '{仕事|しごと}の{最初|さいしょ}の{数日|すうじつ}',
   'Lär dig berätta om hur du fick ditt första jobb och vad som händer de första dagarna på en ny arbetsplats.',
   '{初|はじ}めての{仕事|しごと}をどうやって{得|え}たか、{新|あたら}しい{職場|しょくば}の{最初|さいしょ}の{数日|すうじつ}に{何|なに}があるかを{話|はな}せるようになります。',
   'B1', reading, conv, tags=['arbete', 'arbetsliv'])
