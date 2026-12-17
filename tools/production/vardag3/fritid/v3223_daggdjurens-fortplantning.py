import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v3 import *
fix('s.brunst.1', explanation={
    'sv': 'Brunst används om däggdjur, till exempel älgar och rådjur, och betyder den tid när djuren är redo att para sig. Under brunsten är hanarna ofta arga och kan slåss om honorna, och de bryr sig mindre om faror. Därför ska man vara extra försiktig i trafiken under älgens brunst på hösten.',
    'ja': '「brunst」は、たとえばヘラジカやノロジカなどの{哺乳類|ほにゅうるい}について{使|つか}い、{交尾|こうび}の{準備|じゅんび}ができている{時期|じき}を{指|さ}します。{発情期|はつじょうき}のオスは{気|き}が{荒|あら}くなり、メスをめぐって{争|あらそ}うこともあり、{危険|きけん}にあまり{注意|ちゅうい}を{払|はら}わなくなります。そのため、{秋|あき}のヘラジカの{発情期|はつじょうき}には、{車|くるま}の{運転|うんてん}にとくに{気|き}をつける{必要|ひつよう}があります。'})
reading = ('Våren är tiden för ungar', [
 'Lisa arbetar på ett museum och visar Yuki en utställning om däggdjurens fortplantning. – De flesta däggdjur i Sverige föder sina ungar på våren, säger Lisa. Då finns det gott om mat, och ungarna hinner växa innan det blir vinter igen.',
 'Men djuren parar sig vid olika tider. Älgarnas brunst är i september och oktober. Då kan hanarna slåss om honorna. Honan är sedan dräktig i ungefär åtta månader, och i maj eller juni föder hon en eller två kalvar.',
 'Rådjuren parar sig redan i juli och augusti, men kiden föds inte förrän nästa vår. Det beror på att ungen först börjar växa i magen flera månader efter parningstiden. Vargen parar sig i slutet av vintern, och i maj föds en kull på fyra till sex valpar i en lya.',
 '– Björnen är speciell, säger Lisa. Ungarna föds mitt i vintern medan honan sover. De är mycket små, ungefär lika tunga som ett paket smör, men de diar mjölk vid mammans spenar ända till våren.',
 'Små djur förökar sig mycket snabbt. En mus är könsmogen när den är några veckor gammal och kan få många kullar på ett år. Stora djur, som björnar och älgar, får få ungar och tar hand om dem länge.'],
 [ch('q1', 'detail', 'Varför föds de flesta ungar på våren?', ['Då finns det gott om mat', 'Då är det mörkt och kallt', 'Då sover honorna', 'Då är det brunst'],
     'Då finns det gott om mat, och ungarna hinner växa innan det blir vinter igen.', '{春|はる}は{食|た}べ{物|もの}が{豊富|ほうふ}で、{子|こ}どもが{冬|ふゆ}までに{大|おお}きくなれるからです。'),
  ch('q2', 'detail', 'När föder älgkon sina kalvar?', ['I maj eller juni', 'I september eller oktober', 'Mitt i vintern', 'I juli och augusti'],
     'Honan är sedan dräktig i ungefär åtta månader, och i maj eller juni föder hon en eller två kalvar.', '5{月|がつ}か6{月|がつ}に{産|う}みます。'),
  ch('q3', 'usage', 'Vad är en lya?', ['Ett gömt bo där till exempel vargen föder sina ungar', 'Ett högt träd i skogen', 'En liten sjö', 'En sorts mat för valpar'],
     'Vargen parar sig i slutet av vintern, och i maj föds en kull på fyra till sex valpar i en lya.', '「lya」は、オオカミなどが{子|こ}を{産|う}む{隠|かく}れた{巣穴|すあな}です。'),
  tf('q4', 'detail', 'Björnungarna föds på sommaren.', False,
     'Ungarna föds mitt i vintern medan honan sover.', '{子|こ}グマは{真冬|まふゆ}に{生|う}まれます。'),
  tf('q5', 'inference', 'Rådjurens kid föds många månader efter parningstiden.', True,
     'Rådjuren parar sig redan i juli och augusti, men kiden föds inte förrän nästa vår.', '{交尾|こうび}は{夏|なつ}ですが、{子|こ}どもが{生|う}まれるのは{次|つぎ}の{春|はる}なので、{何|なん}か{月|げつ}もかかります。')])
conv = ('Ni pratar om djurungar och om hur olika däggdjur får ungar.',
 ['Har du sett djurungar i naturen eller på en bondgård?', 'Vilket djur tycker du har de sötaste ungarna?',
  'Varför tror du att små djur får fler ungar än stora djur?', 'Vad ska man göra om man hittar en ensam djurunge i skogen?'])
v3(223, 'daggdjurens-fortplantning', 'Däggdjurens fortplantning', '{哺乳類|ほにゅうるい}の{繁殖|はんしょく}',
   'Lär dig berätta hur däggdjur parar sig, väntar ungar och tar hand om dem, och förklara varför olika arter får ungar vid olika tider och i olika antal.',
   '{哺乳類|ほにゅうるい}がどのように{交尾|こうび}し、{子|こ}を{宿|やど}し、{育|そだ}てるのかを{話|はな}し、なぜ{種|しゅ}によって{子|こ}を{産|う}む{時期|じき}や{数|かず}がちがうのかを{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['natur', 'djur', 'däggdjur'])
