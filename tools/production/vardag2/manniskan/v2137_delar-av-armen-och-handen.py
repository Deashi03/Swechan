import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v2 import *

fix('s.armhåla.1', defSv='Platsen under armen, där armen sitter fast i kroppen.',
    defJa='{腕|うで}が{体|からだ}についているところの、{腕|うで}の{下|した}の{部分|ぶぶん}。')

reading = ('Leo ramlar med cykeln', [
 'En lördag ramlar Leo med cykeln på väg hem från parken. Han tar emot sig med händerna och slår i armen. Erik tar honom till vårdcentralen.',
 'Sjuksköterskan börjar med att ta tempen. Hon sätter termometern i armhålan. – Ingen feber, säger hon. Bra.',
 'Sedan tittar hon på armen. – Var gör det ont? frågar hon. – Här, säger Leo och visar på underarmen, strax ovanför handleden. Överarmen är hel, men på underarmen har han ett stort blått märke.',
 'Sjuksköterskan tittar också på hans hand. Han har skrapat upp handflatan, och det är blod på två knogar. – Kan du göra en knytnäve? frågar hon. Leo gör det försiktigt.',
 '– Känner du något när jag rör vid fingertoppen? frågar hon och trycker lätt på hans pekfinger. – Ja, säger Leo. Hon säger att Leo inte har brutit något. Hon tvättar handflatan och handryggen och sätter på ett förband. – Nästa gång tar du på dig handskar, säger Erik.',
 ], [
  ch('q1', 'detail', 'Var sätter sjuksköterskan termometern?', ['I armhålan', 'I munnen', 'I handen', 'På pannan'],
     'Hon sätter termometern i armhålan.', '{看護師|かんごし}は{体温計|たいおんけい}をわきの{下|した}にはさみます。'),
  ch('q2', 'detail', 'Var gör det ont för Leo?', ['På underarmen, ovanför handleden', 'På överarmen', 'I axeln', 'I benet'],
     '– Här, säger Leo och visar på underarmen, strax ovanför handleden.', 'レオは{手首|てくび}のすぐ{上|うえ}の{前腕|ぜんわん}が{痛|いた}いと{言|い}います。'),
  tf('q3', 'detail', 'Leo har blod på knogarna.', True,
     'Han har skrapat upp handflatan, och det är blod på två knogar.', 'レオは{手|て}のひらをすりむいて、{指|ゆび}の{関節|かんせつ}2か{所|しょ}から{血|ち}が{出|で}ています。'),
  ch('q4', 'usage', 'Vad gör Leo när han ska göra en knytnäve?', ['Han böjer in fingrarna mot handflatan.', 'Han pekar med pekfingret.', 'Han lyfter armen.', 'Han vinkar.'],
     '– Kan du göra en knytnäve? frågar hon.', '{握|にぎ}りこぶしを{作|つく}るには、{指|ゆび}を{手|て}のひらに{向|む}けて{曲|ま}げます。'),
  tf('q5', 'inference', 'Leo har brutit armen.', False,
     'Hon säger att Leo inte har brutit något.', '{看護師|かんごし}は{骨|ほね}は{折|お}れていないと{言|い}っています。'),
 ])
conv = ('Ni pratar om armar och händer och om små skador.',
 ['Har du skadat armen eller handen någon gång? Vad hände?', 'Var mäter man temperaturen i Japan och i Sverige?', 'Vilka gester gör man med händerna i Japan som man inte gör i Sverige?', 'Hur skyddar man händerna när man cyklar eller arbetar i trädgården?'])
v2(137, 'delar-av-armen-och-handen', 'Delar av armen och handen', '{腕|うで}と{手|て}の{部分|ぶぶん}',
   'Lär dig namnen på armens och handens delar och berätta var det gör ont när du har skadat dig.',
   '{腕|うで}と{手|て}の{各部分|かくぶぶん}の{名前|なまえ}を{覚|おぼ}え、けがをしたときにどこが{痛|いた}いかを{伝|つた}えられるようになります。',
   'A2', reading, conv, tags=['vardag', 'kropp', 'hälsa'])
