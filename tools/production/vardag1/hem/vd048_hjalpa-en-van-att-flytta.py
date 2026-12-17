import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from vd import *
fix('s.hugga-i.1', examples=[{'sv': 'Alla högg i och bar ut soffan.', 'ja': 'みんなで{手|て}を{貸|か}して、ソファを{外|そと}に{運|はこ}び{出|だ}しました。'},
                             {'sv': 'Om alla hugger i är vi klara på en timme.', 'ja': 'みんなで{取|と}りかかれば、1{時間|じかん}で{終|お}わります。'}])
reading = ('Flyttdagen', [
 'Aikos kollega Sara ska flytta på lördag. – Får jag be om en tjänst? frågar hon. Kan du hjälpa till med flytten?',
 'Aiko ställer upp direkt, och Erik erbjuder sig också att komma. – Vi hjälps åt, så går det fort, säger han.',
 'Sara har en tung soffa. De försöker bära den alla tre, men den är för tung för trappan. Sara går till grannen och ber om hjälp. Han kommer direkt, och alla hugger i.',
 'Grannen är mycket hjälpsam. Efter soffan kommer han också med vatten och kaffe. – Jag vill inte vara till besvär, säger Sara. – Ingen orsak, säger grannen.',
 'På kvällen är allt klart. – Jag är så tacksam! säger Sara. Nästa gång är det jag som hjälper er.',
 'Dagen efter ringer hon för att tacka för hjälpen igen. – Det var så lite, säger Aiko.'],
 [ch('q1', 'detail', 'Varför behöver Sara hjälp?', ['Hon ska flytta.', 'Hon är sjuk.', 'Hon ska baka.', 'Hon har tappat nycklarna.'],
     'Aikos kollega Sara ska flytta på lördag.', 'サラは{土曜日|どようび}に{引|ひ}っ{越|こ}しをするからです。'),
  ch('q2', 'usage', 'Erik ”erbjuder sig” att komma. Vad betyder det?', ['Han säger själv att han vill hjälpa till.', 'Sara frågar honom om han kan komma.', 'Han säger nej.', 'Han kommer för sent.'],
     'Aiko ställer upp direkt, och Erik erbjuder sig också att komma.', 'エリックは{頼|たの}まれる{前|まえ}に、{自分|じぶん}から{手伝|てつだ}うと{申|もう}し{出|で}ました。'),
  tf('q3', 'detail', 'Aiko, Erik och Sara bär soffan utan hjälp.', False,
     'De försöker bära den alla tre, men den är för tung för trappan.', '3{人|にん}では{重|おも}すぎて、{隣|となり}の{人|ひと}に{助|たす}けを{求|もと}めました。'),
  ch('q4', 'detail', 'Vad gör grannen efter soffan?', ['Han kommer med vatten och kaffe.', 'Han kör bilen.', 'Han ringer Sara.', 'Han går hem.'],
     'Efter soffan kommer han också med vatten och kaffe.', 'ソファのあと、{水|みず}とコーヒーも{持|も}ってきてくれます。'),
  tf('q5', 'inference', 'Sara vill hjälpa Aiko och Erik en annan gång.', True,
     'Nästa gång är det jag som hjälper er.', '{次|つぎ}は{自分|じぶん}が{手伝|てつだ}うと{言|い}っています。')])
conv = ('Ni pratar om att be om hjälp och hjälpa andra: när ni ber om hjälp, när ni ställer upp och vad man säger när någon tackar.',
 ['Är det lätt eller svårt för dig att be om hjälp?', 'När ställde du upp för någon senast?',
  'Vad säger du när någon tackar för hjälpen?', 'Vill man helst klara sig själv i Japan, eller ber man gärna om hjälp?'])
vd(48, 'hjalpa-en-van-att-flytta', 'Hjälpa en vän att flytta', '{友|とも}だちの{引|ひ}っ{越|こ}しを{手伝|てつだ}う',
   'Lär dig be om en tjänst, säga ja till att hjälpa någon och tacka för hjälpen.',
   'お{願|ねが}いをしたり、{手伝|てつだ}いを{引|ひ}き{受|う}けたり、{手伝|てつだ}ってもらったお{礼|れい}を{言|い}ったりできるようになります。',
   'B1', reading, conv, tags=['vardag', 'hjälp'])
