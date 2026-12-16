import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v2 import *

reading = ('Hiroshi skriver hem', [
 'Hiroshi har bott i Linköping i ett år. Han skriver ett mejl till sin syster i Osaka om maten i Sverige.',
 '”Svenskar äter mycket mat från andra länder. En vanlig vecka äter vi lasagne, paella eller couscous med grönsaker. Det är lätt att hitta allt i mataffären.”',
 '”I helgen åt jag och mina kollegor på en fin restaurang. Vi valde en avsmakningsmeny med sju små rätter. Den var dyr, men priset var inklusive vin och kaffe.”',
 '”I augusti var jag på min första kräftskiva. Vi åt kräftor, hade roliga hattar och sjöng. Före varje snaps sjunger man en kort visa. Min granne varnade mig: – Snapsen är stark, drick lite i taget!”',
 '”Det finns en sak som jag tycker är bra här. Vi lägger matavfallet i en särskild påse, och kommunen gör biogas av det. En del av bussarna i stan går på den gasen. Min granne komposterar också skal i en låda i trädgården.”',
 '”Kom och hälsa på i augusti nästa år, så kan du följa med på kräftskiva!”',
 ], [
  ch('q1', 'detail', 'Vilken mat äter Hiroshi en vanlig vecka?', ['Lasagne, paella eller couscous', 'Bara japansk mat', 'Kräftor', 'Bara pizza'],
     'En vanlig vecka äter vi lasagne, paella eller couscous med grönsaker.', 'スウェーデン{人|じん}はほかの{国|くに}の{料理|りょうり}をよく{食|た}べ、ふつうの{週|しゅう}にはラザニアやパエリア、クスクスを{食|た}べます。'),
  tf('q2', 'usage', 'Vin och kaffe kostade extra på restaurangen.', False,
     'Den var dyr, men priset var inklusive vin och kaffe.', 'ワインとコーヒーは{値段|ねだん}に{含|ふく}まれていました。'),
  ch('q3', 'inference', 'Varför varnar grannen Hiroshi?', ['Snapsen är stark.', 'Kräftorna är heta.', 'Maten är slut.', 'Visan är svår.'],
     'Min granne varnade mig: – Snapsen är stark, drick lite i taget!', 'スナップスは{強|つよ}いお{酒|さけ}なので、{少|すこ}しずつ{飲|の}むように{注意|ちゅうい}しました。'),
  ch('q4', 'detail', 'Vad gör kommunen med matavfallet?', ['Biogas', 'Jord till parken', 'Mat till djur', 'Ingenting'],
     'Vi lägger matavfallet i en särskild påse, och kommunen gör biogas av det.', '{市|し}は{生|なま}ごみからバイオガスを{作|つく}ります。'),
  tf('q5', 'inference', 'Hiroshi vill att hans syster ska komma till Sverige på sommaren.', True,
     'Kom och hälsa på i augusti nästa år, så kan du följa med på kräftskiva!', 'ヒロシは{妹|いもうと}に、{来年|らいねん}の8{月|がつ}に{遊|あそ}びに{来|き}てほしいと{書|か}いています。'),
 ])
conv = ('Ni pratar om mat och fester i Sverige och i Japan.',
 ['Vilken mat från andra länder äter du ofta?', 'Har du varit på en kräftskiva? Hur var det?', 'Vad gör du med matavfall hemma?', 'Vilka fester med särskild mat finns i Japan?'])
v2(243, 'matkultur-i-dagens-sverige', 'Matkultur i dagens Sverige', '{現代|げんだい}スウェーデンの{食文化|しょくぶんか}',
   'Lär dig berätta om mat från olika länder, svenska matfester och vad som händer med matavfallet.',
   'いろいろな{国|くに}の{料理|りょうり}、スウェーデンの{食|しょく}にまつわる{行事|ぎょうじ}、{生|なま}ごみがどうなるかについて{話|はな}せるようになります。',
   'B1', reading, conv, tags=['mat', 'kultur', 'traditioner', 'miljö'])
