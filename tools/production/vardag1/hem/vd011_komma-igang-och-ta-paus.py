import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from vd import *
fix('s.avbrott.1', explanation={
    'sv': 'Ett avbrott är när något slutar en stund och sedan fortsätter, till exempel ett avbrott i elen eller en paus mitt i en film. Det kan vara planerat eller plötsligt.',
    'ja': '「avbrott」は、{停電|ていでん}や{映画|えいが}の{途中|とちゅう}の{休憩|きゅうけい}のように、{何|なに}かがしばらく{止|と}まってからまた{続|つづ}くことです。{予定|よてい}されたものも{突然|とつぜん}のものもあります。'})
reading = ('En måndag hemma', [
 'Det är måndag, och Jonas ska arbeta hemma. Han sätter sig vid datorn klockan åtta, men det är svårt att komma igång. Han dricker kaffe och tittar ut genom fönstret.',
 'Klockan nio vill han sätta igång på riktigt. Han startar datorn, men den är långsam. – Den behöver en omstart, tänker han. Efter omstarten fungerar allt bättre.',
 'Sedan blir det ett avbrott i internet. Jonas har skrivit en lång text, men den är borta. Han får börja om från början. – Vilken dålig start på veckan, säger han högt.',
 'Jonas tar paus klockan tolv och äter lunch. Efter lunchen går arbetet mycket bättre, och han skriver utan avbrott i tre timmar.',
 'På kvällen ringer hans kompis Johan. – Festen på lördag drar igång klockan åtta. Kommer du? Jonas pausar filmen han tittar på. – Ja, gärna, säger han.'],
 [ch('q1', 'detail', 'Vad gör Jonas när det är svårt att komma igång?', ['Han dricker kaffe och tittar ut.', 'Han ringer Johan.', 'Han äter lunch.', 'Han startar om datorn.'],
     'Han dricker kaffe och tittar ut genom fönstret.', 'なかなか{始|はじ}められないとき、ヨナスはコーヒーを{飲|の}んで{窓|まど}の{外|そと}を{見|み}ています。'),
  tf('q2', 'detail', 'Datorn fungerar bättre efter omstarten.', True,
     'Efter omstarten fungerar allt bättre.', '{再起動|さいきどう}したあと、{全部|ぜんぶ}がよく{動|うご}くようになります。'),
  ch('q3', 'inference', 'Varför måste Jonas börja om med texten?', ['Texten försvann när internet slutade fungera.', 'Han tyckte inte om texten.', 'Johan ville ha en ny text.', 'Datorn var för långsam.'],
     'Jonas har skrivit en lång text, men den är borta.', 'インターネットが{止|と}まって、{書|か}いた{文章|ぶんしょう}が{消|き}えてしまったからです。'),
  ch('q4', 'usage', 'Festen ”drar igång” klockan åtta. Vad betyder det?', ['Festen börjar klockan åtta.', 'Festen slutar klockan åtta.', 'Festen tar paus klockan åtta.', 'Festen startar om klockan åtta.'],
     '– Festen på lördag drar igång klockan åtta.', '「dra igång」は「{始|はじ}まる」のくだけた{言|い}い{方|かた}です。パーティーは8{時|じ}に{始|はじ}まります。'),
  tf('q5', 'detail', 'Efter lunchen arbetar Jonas utan att sluta i tre timmar.', True,
     'Efter lunchen går arbetet mycket bättre, och han skriver utan avbrott i tre timmar.', '{昼食|ちゅうしょく}のあと、ヨナスは3{時間|じかん}{休|やす}まずに{書|か}きます。')])
conv = ('Ni pratar om hur ni kommer igång med arbete eller studier, och om pauser.',
 ['Vad gör du för att komma igång på morgonen?', 'Hur ofta tar du paus när du arbetar eller pluggar?',
  'Har du någon gång fått börja om med något? Vad hände?', 'Vilken tid brukar en fest dra igång i Japan och i Sverige?'])
vd(11, 'komma-igang-och-ta-paus', 'Komma igång och ta paus', '{取|と}りかかることと{休憩|きゅうけい}',
   'Lär dig berätta hur det går när du börjar med något, när du måste börja om och när du tar paus.',
   '{何|なに}かを{始|はじ}めるときの{様子|ようす}や、やり{直|なお}すときや{休憩|きゅうけい}するときのことを{話|はな}せるようになります。',
   'B1', reading, conv, tags=['vardag', 'tid', 'arbete'])
