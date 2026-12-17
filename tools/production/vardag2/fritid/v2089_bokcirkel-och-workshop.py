import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v2 import *

fix('s.läsa-ut.1', usageNote={'sv': 'Man säger ut lite starkare än läsa: läsa ut. Man kan också säga läsa klart.',
    'ja': '「ut」を「läsa」より{少|すこ}し{強|つよ}く{発音|はつおん}します。「läsa klart」とも{言|い}います。'})
fix('s.låna.3', examples=[{'sv': 'Svenskan har lånat många ord från andra språk.', 'ja': 'スウェーデン{語|ご}はほかの{言語|げんご}から{多|おお}くの{言葉|ことば}を{借|か}りています。'},
                          {'sv': 'Ordet är lånat från engelskan.', 'ja': 'その{言葉|ことば}は{英語|えいご}から{借|か}りたものです。'}])
fix('s.tipsa-om.1', examples=[{'sv': 'Kan du tipsa om en bra bok?', 'ja': 'いい{本|ほん}を{教|おし}えてくれる？'}])

reading = ('Bokcirkeln på fredagar', [
 'Aiko är med i en bokcirkel med fem vänner. De träffas den första fredagen i varje månad, och varje gång är det någon annans tur att välja bok. Den här gången har Yuki valt en japansk bok som har kommit ut på svenska.',
 'Alla har läst boken på olika sätt. Karin har lånat den på biblioteket och läst ett kapitel varje kväll. Sara har lyssnat på den som ljudbok i bilen. Bara Lars har inte läst ut den. – Jag har femtio sidor kvar, säger han. Berätta inte hur den slutar!',
 'Karin och Aiko tycker helt olika om slutet. Först tar Karin övertaget i diskussionen, för hon har skrivit ner många bra exempel. Men sedan läser Aiko högt en sida på japanska och förklarar vad orden egentligen betyder, och då håller flera med henne.',
 'Efter en timme går de över till fika och boktips. Aiko tipsar om en japansk författare som kommer till Sverige i april. Lars får en idé: – Vi kan ordna en författarkväll tillsammans med biblioteket!',
 'Karin har också läst på bibliotekets hemsida. Där finns en helgkurs i att skriva, och på lördagen är det en workshop en halvdag, från tio till ett. Man arbetar i smågrupper och får hjälp av en författare. Sista anmälningsdag är på måndag, så Aiko och Yuki anmäler sig redan samma kväll.',
 ], [
  ch('q1', 'detail', 'Hur har Sara läst boken?', ['Hon har lyssnat på den som ljudbok', 'Hon har lånat den på biblioteket', 'Hon har läst den på japanska', 'Hon har inte läst den'],
     'Sara har lyssnat på den som ljudbok i bilen.', 'サラは{車|くるま}の{中|なか}でオーディオブックとして{聞|き}きました。'),
  ch('q2', 'detail', 'Vad har Lars inte gjort?', ['Läst ut boken', 'Valt bok', 'Fikat', 'Lånat boken'],
     'Bara Lars har inte läst ut den.', 'ラーシュだけがまだ{本|ほん}を{読|よ}み{終|お}えていません。'),
  ch('q3', 'usage', 'Varför tar Karin övertaget i diskussionen först?', ['Hon har skrivit ner många bra exempel', 'Hon pratar högst', 'Hon har valt boken', 'Hon kan japanska'],
     'Först tar Karin övertaget i diskussionen, för hon har skrivit ner många bra exempel.', 'カリンはいい{例|れい}をたくさん{書|か}き{出|だ}していたので、{最初|さいしょ}は{議論|ぎろん}で{優位|ゆうい}に{立|た}ちます。'),
  tf('q4', 'detail', 'På workshopen arbetar man ensam hela tiden.', False,
     'Man arbetar i smågrupper och får hjälp av en författare.', 'ワークショップでは{少人数|しょうにんずう}のグループで{作業|さぎょう}します。'),
  tf('q5', 'inference', 'Aiko och Yuki anmäler sig i tid.', True,
     'Sista anmälningsdag är på måndag, så Aiko och Yuki anmäler sig redan samma kväll.', '{締|し}め{切|き}りは{月曜日|げつようび}ですが、アイコとユキはその{日|ひ}の{夜|よる}のうちに{申|もう}し{込|こ}みます。'),
 ])
conv = ('Ni pratar om att läsa böcker och gå på kurser på fritiden.',
 ['Har du varit med i en bokcirkel? Hur gick det till?', 'Kan du tipsa om en bra bok från Japan eller Sverige?', 'Vilken workshop eller helgkurs skulle du vilja gå?', 'Lånar du böcker på biblioteket eller köper du dem?'])
v2(89, 'bokcirkel-och-workshop', 'Bokcirkel och workshop på biblioteket', '{図書館|としょかん}の{読書会|どくしょかい}とワークショップ',
   'Lär dig prata om en bok som du har läst, tipsa andra om böcker och förstå information om kurser och sista anmälningsdag.',
   '{読|よ}んだ{本|ほん}について{話|はな}し、ほかの{人|ひと}に{本|ほん}をすすめ、{講座|こうざ}や{申込締切日|もうしこみしめきりび}についての{案内|あんない}がわかるようになります。',
   'B1', reading, conv, tags=['fritid', 'böcker', 'kurser'])
