import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v2 import *

fix('s.följa-strömmen.1', explanation={'sv': 'Att följa strömmen betyder att man låter saker hända utan att försöka styra dem, som när man flyter med vattnet i en flod. Det kan vara positivt och lugnt, men det kan också låta som att man bara gör som alla andra utan att tänka själv. Motsatsen är att gå mot strömmen.',
    'ja': '「följa strömmen」は、{川|かわ}の{水|みず}に{乗|の}って{流|なが}れるように、{物事|ものごと}を{操|あやつ}ろうとせず{成|な}り{行|ゆ}きに{任|まか}せることです。のんびりしたよい{意味|いみ}のこともありますが、{自分|じぶん}で{考|かんが}えずにみんなと{同|おな}じことをするという{意味|いみ}のこともあります。{反対|はんたい}は「gå mot strömmen（{流|なが}れに{逆|さか}らう）」です。'})
fix('s.på-en-höft.1', explanation={'sv': 'Att göra något på en höft betyder att man gör det ungefär, utan att planera eller kontrollera noga. Man kan laga mat på en höft, utan att mäta, eller boka en resa på en höft. Uttrycket är vardagligt och kan låta både lugnt och lite slarvigt.',
    'ja': '「på en höft（{腰|こし}のあたりで）」は、{計画|けいかく}したりよく{確|たし}かめたりせず、だいたいで{何|なに}かをすることです。{量|はか}らずに{料理|りょうり}をしたり、{思|おも}いつきで{旅行|りょこう}を{予約|よやく}したりします。くだけた{表現|ひょうげん}で、のんびりした{感|かん}じにも、{少|すこ}しいいかげんな{感|かん}じにも{聞|き}こえます。'})
fix('s.ta-dagen-som-den-kommer.1', examples=[{'sv': 'På semestern tar vi dagen som den kommer.', 'ja': '{休暇中|きゅうかちゅう}は、その{日|ひ}その{日|ひ}を{気|き}ままに{過|す}ごします。'},
    {'sv': 'När hon var sjuk fick hon lära sig att ta dagen som den kommer.', 'ja': '{病気|びょうき}だったとき、{彼女|かのじょ}は{一日一日|いちにちいちにち}をありのままに{過|す}ごすことを{学|まな}びました。'}])

reading = ('Två sätt att resa', [
 'Kenji och hans vän Oskar ska resa en vecka i Italien. Kenji är en rutinmänniska. Han vill ha en planerad resa, med tåg, hotell och museer bokade i förväg.',
 'Oskar är tvärtom. Han tycker om spontanitet och vill helst ta dagen som den kommer. – Vi kan bara följa strömmen, säger han. Det blir roligare så.',
 'Kenji tycker att Oskar är lite impulsiv. Oskar köper ofta saker på en höft och bokar resor samma dag. Oskar tycker i sin tur att Kenji är oflexibel. – Du kan inte planera allt, säger han.',
 'De gör en kompromiss: Kenji bokar tåg och hotell, men på dagarna bestämmer de ingenting. Det fungerar bra de första dagarna.',
 'Men en dag går inga tåg, och allt blir oförutsägbart. Kenji blir stressad, men Oskar kan improvisera. Han hittar en buss och ett litet hotell vid havet. – Ibland är det bra med en plan, och ibland är det bra att vara spontan, säger Kenji efteråt.',
 ], [
  ch('q1', 'detail', 'Vad vill Kenji boka i förväg?', ['Tåg, hotell och museer', 'Bara hotell', 'Ingenting', 'En bil'],
     'Han vill ha en planerad resa, med tåg, hotell och museer bokade i förväg.', 'ケンジは{電車|でんしゃ}、ホテル、{美術館|びじゅつかん}を{前|まえ}もって{予約|よやく}したいと{思|おも}っています。'),
  ch('q2', 'usage', 'Vad menar Oskar med att de kan ”följa strömmen”?', ['De kan låta saker hända utan plan.', 'De kan bada i en flod.', 'De kan göra som Kenji vill.', 'De kan åka båt.'],
     '– Vi kan bara följa strömmen, säger han.', 'オスカルは、{計画|けいかく}せず{成|な}り{行|ゆ}きに{任|まか}せようと{言|い}っています。'),
  tf('q3', 'detail', 'Oskar tycker att Kenji är för oflexibel.', True,
     'Oskar tycker i sin tur att Kenji är oflexibel.', 'オスカルは、ケンジは{融通|ゆうずう}がきかないと{思|おも}っています。'),
  ch('q4', 'inference', 'Varför blir Kenji stressad?', ['Inga tåg går, så planen fungerar inte.', 'Hotellet är för dyrt.', 'Oskar är sjuk.', 'Han har tappat sin telefon.'],
     'Men en dag går inga tåg, och allt blir oförutsägbart.', '{電車|でんしゃ}が{走|はし}らず、{予定|よてい}どおりにいかなくなったからです。'),
  tf('q5', 'inference', 'Efter resan tycker Kenji att det aldrig är bra att vara spontan.', False,
     '– Ibland är det bra med en plan, och ibland är det bra att vara spontan, säger Kenji efteråt.', 'ケンジは、{計画|けいかく}がいいときも、{思|おも}いつきで{動|うご}くのがいいときもあると{言|い}っています。'),
 ])
conv = ('Ni pratar om att planera eller göra saker spontant.',
 ['Är du en rutinmänniska eller tycker du mer om spontanitet?', 'Hur planerar du en resa?', 'När var du senast impulsiv? Vad hände?', 'Berätta om en gång när du fick improvisera.'])
v2(101, 'spontan-och-planerad', 'Spontan och planerad', '{思|おも}いつきと{計画|けいかく}',
   'Lär dig beskriva om du hellre planerar eller gör saker när du får lust, och berätta vad du gör när en plan inte fungerar.',
   '{計画|けいかく}するほうが{好|す}きか、{思|おも}いついたときに{行動|こうどう}するほうが{好|す}きかを{説明|せつめい}し、{予定|よてい}どおりにいかないときどうするかを{話|はな}せるようになります。',
   'B2', reading, conv, tags=['vardag', 'personlighet', 'resor'])
