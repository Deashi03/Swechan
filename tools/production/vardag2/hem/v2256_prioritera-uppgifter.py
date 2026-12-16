import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v2 import *

reading = ('För mycket på en gång', [
 'Det är torsdag, och Eva har för mycket att göra. Hon ska skriva en rapport till jobbet, städa inför helgen, handla och svara på mejl. Hon vet inte var hon ska börja.',
 'Hennes kollega Simon ger henne ett råd. – Gör en prioritering. Skriv upp allt och rangordna det från ett till fem.',
 'Eva gör som han säger. Rapporten ska vara klar i morgon, så den har högsta prio. Mejlen kan vänta till fredag. Städningen är en bisak. Huvudsaken är att rapporten blir klar.',
 '– Bra, säger Simon. Nu ska du ta tag i rapporten direkt och vänta med resten.',
 'Klockan sex är rapporten klar. Eva skickar den till sin chef och känner sig lätt. Hon handlar lite mat på vägen hem.',
 'Hemma vill hon tända ljus i vardagsrummet och göra ett kvällste. Sedan sätter hon sig i soffan och tittar på tv. Städningen får vänta till lördag.',
 ], [
  ch('q1', 'detail', 'Vad råder Simon Eva att göra?', ['Rangordna uppgifterna', 'Gå hem tidigt', 'Fråga chefen', 'Städa först'],
     'Skriv upp allt och rangordna det från ett till fem.', 'すべてを{書|か}き{出|だ}して、1から5まで{順位|じゅんい}をつけるように{言|い}います。'),
  ch('q2', 'usage', 'Vilken uppgift har högsta prio?', ['Rapporten', 'Städningen', 'Mejlen', 'Att handla'],
     'Rapporten ska vara klar i morgon, så den har högsta prio.', '{報告書|ほうこくしょ}は{明日|あした}までなので、{最優先|さいゆうせん}です。'),
  tf('q3', 'detail', 'Eva tycker att städningen är det viktigaste.', False,
     'Städningen är en bisak.', 'エヴァにとって{掃除|そうじ}はささいなことです。'),
  ch('q4', 'inference', 'Hur känner sig Eva när rapporten är klar?', ['Lätt och lugn', 'Arg', 'Trött och ledsen', 'Stressad'],
     'Eva skickar den till sin chef och känner sig lätt.', '{報告書|ほうこくしょ}を{送|おく}ったあと、エヴァは{気持|きも}ちが{軽|かる}くなります。'),
  tf('q5', 'detail', 'Eva städar på torsdag kväll.', False,
     'Städningen får vänta till lördag.', '{掃除|そうじ}は{土曜日|どようび}まで{後回|あとまわ}しにします。'),
 ])
conv = ('Du har för mycket att göra och måste välja vad du gör först.',
 ['Hur bestämmer du vad som har högsta prio?', 'Vad brukar du vänta med?', 'Är det svårt för dig att ta tag i saker?', 'Vad gör du på kvällen när du har haft en lång dag?'])
v2(256, 'prioritera-uppgifter', 'Prioritera uppgifter', '{仕事|しごと}の{優先順位|ゆうせんじゅんい}をつける',
   'Lär dig bestämma vad som är viktigast att göra först, säga vad som kan vänta och berätta hur du vilar efteråt.',
   '{何|なに}を{先|さき}にするのがいちばん{大切|たいせつ}かを{決|き}め、{何|なに}が{後回|あとまわ}しでよいかを{言|い}い、そのあとどう{休|やす}むかを{話|はな}せるようになります。',
   'B1', reading, conv, tags=['vardag', 'jobb', 'planering'])
