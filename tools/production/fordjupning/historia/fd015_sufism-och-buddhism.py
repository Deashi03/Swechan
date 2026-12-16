import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
reading = ('Två vägar inåt', [
 'Inom islam finns en riktning som kallas sufism. Där vill man inte bara följa regler, utan känna Gud i sitt eget hjärta. Man samlas i grupper runt en lärare, upprepar Guds namn och lyssnar på musik. De mest kända är dervischerna i Turkiet. De snurrar långsamt runt i vita kläder, och dansen är ett sätt att be.',
 'Även i buddhismen söker man sanningen inom sig själv. Buddhismen började i norra Indien för ungefär 2 500 år sedan. Enligt traditionen var Siddhartha Gautama en rik prins. När han såg sjuka, gamla och döda människor förstod han att alla måste lida. Han lämnade sitt rika liv, och efter lång meditation under ett träd fick han upplysning. Sedan dess kallas han Buddha, som betyder ”den som har vaknat”.',
 'Buddha lärde att livet innehåller lidande och att lidandet kommer från våra begär. Vi vill hela tiden ha mer, och därför blir vi aldrig riktigt nöjda. För att bli fri ska man följa den åttafaldiga vägen: åtta råd om hur man ska tänka, tala och leva.',
 'Enligt buddhismen ger allt man gör något tillbaka. Goda handlingar ger god karma, och karman påverkar nästa liv. Därför tror många buddhister på återfödelse. Målet är att nå nirvana, där lidandet och återfödelsen tar slut.',
 'Sufism och buddhism är mycket olika. Inom sufismen tror man på en Gud, men buddhismen har ingen gud som har skapat världen. Ändå har de något gemensamt: båda menar att människan kan bli fri genom ett enkelt liv och andliga övningar.',
 ], [
  ch('q1', 'detail', 'Vad gör dervischerna i Turkiet?', ['De snurrar runt i vita kläder', 'De sitter tysta under ett träd', 'De läser lagen högt', 'De reser till Indien'],
     'De snurrar långsamt runt i vita kläder, och dansen är ett sätt att be.', '{白|しろ}い{服|ふく}を{着|き}てゆっくりと{回|まわ}ります。その{踊|おど}りは{祈|いの}りの{一|ひと}つの{形|かたち}です。'),
  ch('q2', 'detail', 'Var kommer lidandet ifrån enligt Buddha?', ['Från våra begär', 'Från gudarna', 'Från naturen', 'Från andra människor'],
     'Buddha lärde att livet innehåller lidande och att lidandet kommer från våra begär.', '{仏陀|ぶっだ}は、{苦|くる}しみは{欲望|よくぼう}から{生|う}まれると{教|おし}えました。'),
  tf('q3', 'usage', 'Nirvana är ett tillstånd där återfödelsen fortsätter för alltid.', False,
     'Målet är att nå nirvana, där lidandet och återfödelsen tar slut.', '{涅槃|ねはん}では{苦|くる}しみも{生|う}まれ{変|か}わりも{終|お}わります。'),
  ch('q4', 'usage', 'Vilket ord passar? Buddha fick sin … under ett träd.', ['upplysning', 'karma', 'återfödelse', 'begär'],
     'Han lämnade sitt rika liv, och efter lång meditation under ett träd fick han upplysning.', '{長|なが}い{瞑想|めいそう}のあと、{木|き}の{下|した}で{悟|さと}りを{開|ひら}きました。'),
  tf('q5', 'inference', 'I sufismen och i buddhismen tror man på samma gud.', False,
     'Inom sufismen tror man på en Gud, men buddhismen har ingen gud som har skapat världen.', 'スーフィズムでは{神|かみ}を{信|しん}じていますが、{仏教|ぶっきょう}には{世界|せかい}を{創|つく}った{神|かみ}はいません。'),
 ])
conv = ('Ni pratar om andliga traditioner i olika delar av världen.',
 ['Har du sett en buddhistisk eller muslimsk ceremoni? Hur var den?', 'Är det möjligt att leva helt utan begär?',
  'Har du hört någon säga ”karma” på ditt språk? När?', 'Varför tror du att musik och dans finns i så många religioner?'])
fd(15, 'sufism-och-buddhism', 'Sufism och buddhism', 'スーフィズムと{仏教|ぶっきょう}',
   'Lär dig förklara hur sufier och buddhister söker ett andligt liv, varför människor lider enligt Buddha och vilken väg som ska leda bort från lidandet.',
   'スーフィーと{仏教徒|ぶっきょうと}がどのように{精神的|せいしんてき}な{生|い}き{方|かた}を{求|もと}めるか、{仏陀|ぶっだ}によれば{人|ひと}はなぜ{苦|くる}しむのか、そして{苦|くる}しみから{抜|ぬ}け{出|だ}す{道|みち}について{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['historia', 'religion', 'buddhism', 'islam'])
