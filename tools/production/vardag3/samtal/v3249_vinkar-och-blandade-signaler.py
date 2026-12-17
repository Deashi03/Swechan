import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v3 import *
reading = ('En lång middag', [
 'Saki och Olle har bjudit hem Olles kollega Per på middag. Maten är god, men efter kaffet vill Saki gärna sova. Hon är trött efter en lång vecka.',
 'Saki försöker ge subtila signaler. Hon tittar på klockan och gäspar lite. Per märker ingenting. Han berättar om sin semester i två timmar till. Olle ser uttråkad ut, men han är för artig för att säga något.',
 'Då börjar Saki diska. Per förstår vinken till slut. Han ser lite besvärad ut och kliar sig i huvudet. – Oj, är klockan så mycket? säger han och tar på sig jackan.',
 'Nästa dag på jobbet är Per lite distanserad mot Olle. Olle känner av att något är fel och frågar om Per är arg. – Nej då, säger Per, men han tittar inte på Olle. Det är blandade signaler, tänker Olle.',
 'På eftermiddagen har de ett möte. Chefen vill ha ett nytt system, och Per håller genast med, fast han sa något helt annat i går. Olle tänker att Per vänder kappan efter vinden. Men efter mötet ber Per om ursäkt för att han stannade för länge, och allt är bra igen.'],
 [ch('q1', 'detail', 'Vad gör Saki för att visa att hon vill sova?', ['Hon tittar på klockan och gäspar lite.', 'Hon säger det rakt ut.', 'Hon går och lägger sig.', 'Hon sätter på tv:n.'],
     'Hon tittar på klockan och gäspar lite.', 'サキは{時計|とけい}を{見|み}て、{少|すこ}しあくびをします。'),
  ch('q2', 'usage', 'Vad betyder det att Per förstår vinken?', ['Han förstår vad Saki vill fast hon inte säger det.', 'Han ser att någon vinkar.', 'Han får en present.', 'Han förstår ett skämt.'],
     'Per förstår vinken till slut.', 'サキがはっきり{言|い}わなくても、{帰|かえ}ってほしいという{気持|きも}ちにやっと{気|き}づいたという{意味|いみ}です。'),
  tf('q3', 'inference', 'Olle tycker att Pers berättelser om semestern är roliga.', False,
     'Olle ser uttråkad ut, men han är för artig för att säga något.', 'オッレは{退屈|たいくつ}そうですが、{礼儀正|れいぎただ}しいので{何|なに}も{言|い}いません。'),
  ch('q4', 'detail', 'Hur är Per mot Olle nästa dag?', ['Lite distanserad', 'Mycket glad', 'Arg och högljudd', 'Precis som vanligt'],
     'Nästa dag på jobbet är Per lite distanserad mot Olle.', '{次|つぎ}の{日|ひ}、ペールはオッレに{対|たい}して{少|すこ}しよそよそしい{態度|たいど}です。'),
  tf('q5', 'inference', 'Per byter åsikt på mötet för att det passar honom.', True,
     'Olle tänker att Per vänder kappan efter vinden.', 'ペールは{上司|じょうし}に{合|あ}わせて、{昨日|きのう}とは{違|ちが}う{意見|いけん}を{言|い}いました。')])
conv = ('Ni pratar om signaler som man ger utan ord, och om vad man gör när man inte förstår vad någon menar.',
 ['Hur visar du att du vill att gästerna ska gå hem?', 'Vad gör du när någon ger blandade signaler?',
  'Är du bra på att känna av stämningen i ett rum?', 'Är det vanligare att säga saker rakt ut i Sverige än i Japan?'])
v3(249, 'vinkar-och-blandade-signaler', 'Vinkar och blandade signaler', 'ほのめかしと{矛盾|むじゅん}したサイン',
   'Lär dig prata om signaler som människor ger utan ord, till exempel när någon vill gå hem, är uttråkad eller inte säger vad hen menar.',
   '{帰|かえ}りたいときや{退屈|たいくつ}なとき、{本音|ほんね}を{言|い}わないときなど、{人|ひと}が{言葉|ことば}を{使|つか}わずに{出|だ}すサインについて{話|はな}せるようになります。',
   'B2', reading, conv, tags=['vardag', 'kommunikation', 'signaler'])
