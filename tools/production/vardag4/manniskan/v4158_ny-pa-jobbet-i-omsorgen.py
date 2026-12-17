import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v4 import *
reading = ('Omars första månad', [
 'Omar har just börjat arbeta i hemtjänsten i Gävle. Han hjälper äldre som vill bo kvar hemma, fast de inte längre klarar allt själva. Det är hans första jobb inom omsorgen.',
 'Den första veckan får han gå med en kollega, Sofia. Hon har arbetat i tjugo år och har koll på allt: vem som behöver hjälp med maten, vem som vill ha kaffe först och vem som inte tycker om att prata på morgonen. Omar får tid att bekanta sig med alla och med deras hem.',
 'Sofia säger att det viktigaste är hur man bemöter människor. – Lyssna, ha tålamod och kom ihåg att du är gäst i deras hem.',
 'I början är inlärningskurvan brant. Det finns många namn, nycklar och rutiner att komma ihåg. Omar behärskar svenska ganska bra, men en dam talar en stark dialekt, och han får ofta be henne säga saker igen.',
 'Efter en månad har han överträffat allt som chefen hade trott. En dag briljerar han på ett möte med en idé om hur man kan planera besöken bättre. – Det här jobbet kan öppna dörrar för dig, säger chefen. Kanske kan du läsa till undersköterska.'],
 [ch('q1', 'detail', 'Vilka hjälper Omar i sitt jobb?', ['Äldre som vill bo kvar hemma', 'Barn på en förskola', 'Patienter på sjukhuset', 'Elever i skolan'],
     'Han hjälper äldre som vill bo kvar hemma, fast de inte längre klarar allt själva.', 'オマルは、{自宅|じたく}に{住|す}み{続|つづ}けたい{高齢者|こうれいしゃ}を{手伝|てつだ}っています。'),
  ch('q2', 'usage', 'Vad betyder det att Sofia ”har koll på allt”?', ['Hon vet mycket och förstår allt bra.', 'Hon tittar på allt med kamera.', 'Hon bestämmer över allt.', 'Hon gör allt själv.'],
     'Hon har arbetat i tjugo år och har koll på allt: vem som behöver hjälp med maten, vem som vill ha kaffe först och vem som inte tycker om att prata på morgonen.', '「ha koll på」は、{何|なに}かをよく{知|し}っていて{把握|はあく}していることです。'),
  tf('q3', 'detail', 'Sofia tycker att det viktigaste är att arbeta snabbt.', False,
     'Sofia säger att det viktigaste är hur man bemöter människor.', 'ソフィアは、いちばん{大切|たいせつ}なのは{人|ひと}にどう{接|せっ}するかだと{言|い}っています。'),
  tf('q4', 'inference', 'Omar lär sig mycket nytt i början.', True,
     'I början är inlärningskurvan brant.', '{最初|さいしょ}は{覚|おぼ}えることが{多|おお}く、{短|みじか}い{間|あいだ}にたくさん{学|まな}びます。'),
  ch('q5', 'inference', 'Vad menar chefen med att jobbet kan ”öppna dörrar”?', ['Omar kan få nya chanser.', 'Omar får fler nycklar.', 'Omar måste arbeta mer.', 'Omar ska byta jobb nu.'],
     '– Det här jobbet kan öppna dörrar för dig, säger chefen.', 'この{仕事|しごと}がオマルに{新|あたら}しいチャンスを{与|あた}えてくれる、という{意味|いみ}です。')])
conv = ('Ni pratar om att börja på ett nytt jobb och lära sig nya saker.',
 ['Hur brukar du bekanta dig med ett nytt jobb eller en ny skola?', 'Vad är viktigt när man bemöter äldre människor?',
  'Har du någon gång överträffat dina egna förväntningar? Berätta.', 'Vill äldre i Japan helst bo kvar hemma?'])
v4(158, 'ny-pa-jobbet-i-omsorgen', 'Ny på jobbet i omsorgen', '{介護|かいご}の{仕事|しごと}を{始|はじ}める',
   'Lär dig prata om att lära sig ett nytt jobb, om att bli skicklig på något och om hur man bemöter människor i omsorgen.',
   '{新|あたら}しい{仕事|しごと}を{覚|おぼ}えること、{何|なに}かが{上手|じょうず}になること、{介護|かいご}の{現場|げんば}での{人|ひと}への{接|せっ}し{方|かた}について{話|はな}せるようになります。',
   'B2', reading, conv, tags=['vardag', 'arbete', 'omsorg'])
