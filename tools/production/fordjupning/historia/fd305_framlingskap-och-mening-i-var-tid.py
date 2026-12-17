import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
reading = ('Att söka mening efter krigen', [
 'Första och andra världskriget förändrade hur många människor såg på livet. Miljoner hade dött, och för många kändes det som om världen hade blivit meningslös. Hur kunde människor göra så mot varandra? Den frågan präglade både filosofi och litteratur under 1900-talet.',
 'Efter krigen försökte länderna göra framtiden mindre farlig. År 1949 skrevs nya avtal under om krigets lagar. De säger till exempel att man inte får anfalla vanliga människor och att man måste ta väl hand om fångar. Under kalla kriget talade man också mycket om nedrustning, alltså att länderna skulle minska sina vapen, särskilt kärnvapnen.',
 'Samtidigt skrev författare och filosofer om människans känsla av att stå utanför. Albert Camus bok Främlingen från 1942 handlar om en man som inte känner något inför det som händer runt honom. Ordet främlingskap blev ett viktigt begrepp: känslan av att inte höra hemma, varken bland andra människor eller i världen.',
 'De frågorna är inte gamla. I dag talar många forskare om ensamhet som ett stort problem, särskilt bland äldre och bland unga. Den som känner tomhet kan ha svårt att se vad som är meningsfullt. Det är dock inte alltid lätt att förstå orsak och verkan: gör ensamheten att man mår dåligt, eller gör det att man mår dåligt att man blir ensam? Troligen påverkar de varandra.',
 'En del människor pratar i dag med en chattbot när de känner sig ensamma. Kan ett program ge en känsla av gemenskap? Många filosofer tvivlar. De menar att mening oftast kommer från verkliga möten med andra, och från att man kan försona sig med att livet aldrig blir perfekt.',
 ], [
  ch('q1', 'detail', 'Vad hände år 1949 enligt texten?', ['Nya avtal om krigets lagar skrevs under', 'Andra världskriget började', 'Camus skrev Främlingen', 'Kalla kriget tog slut'],
     'År 1949 skrevs nya avtal under om krigets lagar.', '1949{年|ねん}、{戦時国際法|せんじこくさいほう}についての{新|あたら}しい{条約|じょうやく}が{結|むす}ばれました。'),
  ch('q2', 'usage', 'Vad betyder nedrustning?', ['Att länderna minskar sina vapen', 'Att länderna köper fler vapen', 'Att man tar hand om fångar', 'Att man anfaller vanliga människor'],
     'Under kalla kriget talade man också mycket om nedrustning, alltså att länderna skulle minska sina vapen, särskilt kärnvapnen.', '{冷戦中|れいせんちゅう}には、{国々|くにぐに}が{武器|ぶき}、とくに{核兵器|かくへいき}を{減|へ}らす{軍縮|ぐんしゅく}がよく{話題|わだい}になりました。'),
  tf('q3', 'detail', 'Mannen i Camus bok Främlingen känner starkt för allt som händer.', False,
     'Albert Camus bok Främlingen från 1942 handlar om en man som inte känner något inför det som händer runt honom.', 'カミュの『{異邦人|いほうじん}』は、まわりで{起|お}こることに{何|なに}も{感|かん}じない{男|おとこ}の{物語|ものがたり}です。'),
  ch('q4', 'inference', 'Varför är det svårt att förstå orsak och verkan när det gäller ensamhet?', ['Ensamhet och att må dåligt kan påverka varandra', 'Ingen forskar om ensamhet', 'Bara äldre är ensamma', 'Ensamhet har ingen verkan'],
     'Troligen påverkar de varandra.', '{孤独|こどく}と{気分|きぶん}の{落|お}ち{込|こ}みは、おそらくお{互|たが}いに{影響|えいきょう}し{合|あ}っています。'),
  tf('q5', 'inference', 'Många filosofer tror att en chattbot kan ersätta verkliga möten.', False,
     'De menar att mening oftast kommer från verkliga möten med andra, och från att man kan försona sig med att livet aldrig blir perfekt.', '{多|おお}くの{哲学者|てつがくしゃ}は、{意味|いみ}はたいてい{人|ひと}との{本当|ほんとう}の{出会|であ}いから{生|う}まれると{考|かんが}えています。'),
 ])
conv = ('Ni pratar om ensamhet, främlingskap och mening i dag.',
 ['Har du någon gång känt främlingskap, till exempel i ett nytt land?', 'Vad gör du när du känner dig ensam?', 'Skulle du kunna prata med en chattbot om dina känslor? Varför eller varför inte?', 'Vad tycker du är det mest meningsfulla i ditt liv just nu?'])
fd(305, 'framlingskap-och-mening-i-var-tid', 'Främlingskap och mening i vår tid', '{現代|げんだい}の{疎外感|そがいかん}と{意味|いみ}',
   'Lär dig tala om hur världskrigen förändrade synen på livet och hur människor i dag söker mening och gemenskap. Du kan också diskutera på svenska om ensamhet och om vad teknik kan och inte kan ge oss.',
   '{世界大戦|せかいたいせん}が{人生観|じんせいかん}をどう{変|か}えたか、そして{今日|こんにち}の{人々|ひとびと}がどのように{意味|いみ}やつながりを{求|もと}めているかについて{話|はな}せるようになります。また、{孤独|こどく}について、そして{技術|ぎじゅつ}が{私|わたし}たちに{与|あた}えられるもの、{与|あた}えられないものについて、スウェーデン{語|ご}で{議論|ぎろん}できるようになります。',
   'B2', reading, conv, tags=['historia', 'filosofi', 'livsfrågor'])
