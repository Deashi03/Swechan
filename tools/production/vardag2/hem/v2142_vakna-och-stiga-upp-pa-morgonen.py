import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v2 import *

fix('s.snooza.1', defSv='Trycka på en knapp när klockan ringer på morgonen, så att den ringer igen lite senare.')

reading = ('En sömnig måndag', [
 'Klockan ringer kvart över sex. Anders snoozar, vänder sig och somnar igen. Det gör han tre gånger.',
 'Klockan sju kommer hans dotter Elin in i sovrummet. – Pappa, du måste stiga upp! Anders öppnar ögonen. Han är yrvaken och förstår först inte vilken dag det är.',
 'Han kliver ur sängen, gäspar och sträcker på sig. – Jag är så sömnig, säger han. Jag somnade sent i går.',
 'I köket har Elin redan gjort rostat bröd och kaffe. Hon steg upp tidigt i morse och har till och med varit ute och sprungit. Nu är hon pigg och glad.',
 '– Hur kan du vara så pigg på en måndag? frågar Anders. – Jag gick och lade mig klockan tio, säger Elin. Det borde du också prova.',
 'Anders dricker sitt kaffe och skrattar. – I morgon ska jag stiga upp direkt när klockan ringer, säger han. Elin tror inte på honom. Det säger han varje måndag.',
 ], [
  ch('q1', 'detail', 'Vad gör Anders när klockan ringer?', ['Han snoozar och somnar igen.', 'Han stiger upp direkt.', 'Han ringer Elin.', 'Han gör kaffe.'],
     'Anders snoozar, vänder sig och somnar igen.', 'アンデシュはスヌーズして、また{眠|ねむ}ってしまいます。'),
  ch('q2', 'usage', 'Vad betyder det att Anders är yrvaken?', ['Han har just vaknat och förstår inte riktigt var han är.', 'Han är mycket pigg.', 'Han är arg.', 'Han är sjuk.'],
     'Han är yrvaken och förstår först inte vilken dag det är.', '「yrvaken」は{寝|ね}ぼけている、つまり{目|め}が{覚|さ}めたばかりでよくわかっていない{状態|じょうたい}です。'),
  tf('q3', 'detail', 'Anders har gjort frukost åt Elin.', False,
     'I köket har Elin redan gjort rostat bröd och kaffe.', 'トーストとコーヒーを{用意|ようい}したのはエリンです。'),
  ch('q4', 'inference', 'Varför är Elin så pigg?', ['Hon gick och lade sig tidigt.', 'Hon har druckit mycket kaffe.', 'Hon har snoozat.', 'Hon har inte sovit alls.'],
     '– Jag gick och lade mig klockan tio, säger Elin.', 'エリンは{夜|よる}10{時|じ}に{寝|ね}たので{元気|げんき}です。'),
  tf('q5', 'inference', 'Anders brukar stiga upp direkt när klockan ringer.', False,
     'Det säger han varje måndag.', '{毎週|まいしゅう}{月曜日|げつようび}に{同|おな}じことを{言|い}っているので、たいていすぐには{起|お}きません。'),
 ])
conv = ('Ni pratar om morgnar och om att vakna och stiga upp.',
 ['När brukar du stiga upp en vanlig dag?', 'Snoozar du på morgonen?', 'Är du pigg eller sömnig på morgonen?', 'Vad äter eller dricker du först på morgonen?'])
v2(142, 'vakna-och-stiga-upp-pa-morgonen', 'Vakna och stiga upp', '{目|め}を{覚|さ}まして{起|お}きる',
   'Lär dig berätta hur en morgon går till, från att klockan ringer tills man sitter vid frukosten, och säga hur pigg eller trött du är.',
   '{目覚|めざ}ましが{鳴|な}ってから{朝食|ちょうしょく}を{食|た}べるまでの{朝|あさ}の{様子|ようす}を{話|はな}し、どれくらい{元気|げんき}か{眠|ねむ}いかを{言|い}えるようになります。',
   'B1', reading, conv, tags=['vardag', 'morgon', 'sömn'])
