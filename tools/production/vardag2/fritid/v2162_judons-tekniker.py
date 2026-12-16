import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v2 import *

fix('s.kampsport.1', defSv='En sport där två personer möts och använder särskilda tekniker för att vinna över den andra och skydda sig själva.',
    defJa='{二人|ふたり}が{向|む}かい{合|あ}い、{決|き}まった{技|わざ}を{使|つか}って{相手|あいて}に{勝|か}ったり、{自分|じぶん}の{身|み}を{守|まも}ったりするスポーツ。')
fix('s.bälte.2', defSv='Ett band av tyg som man har runt magen på dräkten i en kampsport. Färgen visar hur långt man har kommit.',
    defJa='{格闘技|かくとうぎ}の{道着|どうぎ}の{上|うえ}から{腰|こし}に{締|し}める{布|ぬの}の{帯|おび}。{色|いろ}で、どこまで{上達|じょうたつ}したかがわかる。')

reading = ('Kenji börjar med judo', [
 'Kenji har bott i Sverige i tre år. När han gick i skolan i Japan tränade han judo, men det var länge sedan. Nu vill han börja igen, och han hittar en kurs för vuxna nybörjare i en klubb nära jobbet.',
 'Den första kvällen får han låna en judodräkt och ett vitt bälte. Innan de går upp på mattan bugar alla. – Vi bugar för att visa respekt för varandra, säger Anna, som leder kursen.',
 'Först övar de fallteknik. Man måste kunna falla utan att skada sig innan man får göra ett kast. Kenji ligger mycket på mattan den kvällen, men det gör inte ont.',
 'Sedan visar Anna ett höftkast. Kenji får en träningspartner, Lars, och de turas om. Man tar motståndaren ur balans och vrider höften in mot honom. Efter en paus lär de sig en fasthållning och ett armlås. – Om det gör ont knackar man två gånger på mattan, och då släpper den andra direkt, säger Anna.',
 'Efter två månader får Kenji visa vad han har lärt sig, och han får gult bälte. Han vet att det är långt kvar till svart bälte. – Judo är en kampsport, men det viktigaste är att man tar hand om varandra, säger Anna. Judo skapades i Japan 1882, och i dag tränar man judo i hela världen.',
 ], [
  ch('q1', 'detail', 'Varför bugar alla innan de går upp på mattan?', ['För att visa respekt för varandra', 'För att värma upp ryggen', 'För att domaren säger det', 'För att de är trötta'],
     '– Vi bugar för att visa respekt för varandra, säger Anna, som leder kursen.', 'お{互|たが}いへの{敬意|けいい}を{示|しめ}すためです。'),
  ch('q2', 'detail', 'Vad måste man kunna innan man får göra ett kast?', ['Falla utan att skada sig', 'Ett armlås', 'Bära ett gult bälte', 'Bära en egen judodräkt'],
     'Man måste kunna falla utan att skada sig innan man får göra ett kast.', 'けがをせずに{倒|たお}れること（{受身|うけみ}）ができなければなりません。'),
  ch('q3', 'usage', 'Vad gör man om ett armlås gör ont?', ['Man knackar två gånger på mattan.', 'Man ropar på Anna.', 'Man byter träningspartner.', 'Man går av mattan.'],
     '– Om det gör ont knackar man två gånger på mattan, och då släpper den andra direkt, säger Anna.', 'マットを{二回|にかい}たたくと、{相手|あいて}はすぐに{放|はな}します。'),
  tf('q4', 'detail', 'Kenji får svart bälte efter två månader.', False,
     'Efter två månader får Kenji visa vad han har lärt sig, och han får gult bälte.', 'ケンジがもらったのは{黄帯|きおび}です。'),
  tf('q5', 'inference', 'Kenji har tränat judo tidigare.', True,
     'När han gick i skolan i Japan tränade han judo, men det var länge sedan.', '{日本|にほん}の{学校|がっこう}に{通|かよ}っていたころ、{柔道|じゅうどう}をしていました。'),
 ])
conv = ('Ni pratar om judo och andra kampsporter som ni har provat eller sett.',
 ['Har du tränat judo eller någon annan kampsport? Hur var det?', 'Varför tror du att man bugar i judo?', 'Vad tycker du är viktigast för en nybörjare: fallteknik, kast eller något annat?', 'Vad är skillnaden mellan judo i Japan och i Sverige, tror du?'])
v2(162, 'judons-tekniker', 'Judons tekniker', '{柔道|じゅうどう}の{技|わざ}',
   'Lär dig berätta hur en judoträning går till: hur man visar respekt på mattan, faller utan att skada sig och gör kast och fasthållningar.',
   '{柔道|じゅうどう}の{練習|れんしゅう}の{流|なが}れ、つまりマットの{上|うえ}での{礼儀|れいぎ}、けがをしない{倒|たお}れ{方|かた}、{投|な}げ{技|わざ}や{抑|おさ}え{込|こ}みについて{話|はな}せるようになります。',
   'B1', reading, conv, tags=['fritid', 'kampsport', 'judo'],
   factSources=[('Judo skapades i Japan 1882, när Jigoro Kano grundade skolan Kodokan i Tokyo.', 'Internationella judoförbundet (IJF), ”History of judo” på ijf.org', 'aldrig')])
