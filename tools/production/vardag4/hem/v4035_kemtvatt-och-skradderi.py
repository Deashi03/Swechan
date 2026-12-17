import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v4 import *
fix('s.tvätteri.1',
    defSv='Ett företag eller en butik som tvättar kläder, mattor och täcken åt kunder.',
    defJa='{客|きゃく}の{服|ふく}やじゅうたん、{掛|か}け{布団|ぶとん}を{洗|あら}う{会社|かいしゃ}や{店|みせ}。',
    explanation={'sv': 'Ett tvätteri tvättar till exempel skjortor, mattor och täcken åt kunder. Man lämnar in det som ska tvättas och hämtar det några dagar senare. Vissa tvätterier tvättar också utan vatten, med särskilda medel.',
                 'ja': 'クリーニング{店|てん}は、{客|きゃく}のためにワイシャツやじゅうたん、{掛|か}け{布団|ぶとん}などを{洗|あら}います。{洗|あら}うものを{預|あず}けて、{数日後|すうじつご}に{受|う}け{取|と}ります。{水|みず}を{使|つか}わず、{特別|とくべつ}な{薬剤|やくざい}で{洗|あら}う{店|みせ}もあります。'})
fix('s.fläckbehandling.1', explanation={
    'sv': 'Fläckbehandling är när tvätteriet eller man själv tar bort en fläck med särskilda medel innan plagget tvättas. På tvätteriet kostar det ofta extra.',
    'ja': 'しみ{抜|ぬ}きとは、{服|ふく}を{洗|あら}う{前|まえ}に、クリーニング{店|てん}や{自分|じぶん}で{特別|とくべつ}な{薬剤|やくざい}を{使|つか}ってしみを{取|と}ることです。クリーニング{店|てん}ではよく{追加|ついか}{料金|りょうきん}がかかります。'})
fix('s.skrädderi.1', examples=[{'sv': 'Skrädderiet ligger bredvid tvätteriet.', 'ja': '{洋服|ようふく}{直|なお}しの{店|みせ}はクリーニング{店|てん}の{隣|となり}です。'}])
reading = ('Två butiker i samma hus', [
 'Johan har fått ett nytt jobb på ett kontor. Han behöver se fin ut, men han har inte tid att stryka skjortor varje kväll. I huset där han bor finns ett tvätteri och ett skrädderi bredvid varandra.',
 'På måndag lämnar han fem skjortor till skjorttvätt. En av dem har en fläck av rödvin. – Vi kan göra en fläckbehandling, säger kvinnan i kassan. Det kostar lite extra. Johan får en inlämningslapp och ska hämta skjortorna på torsdag.',
 'Sedan går han in i skrädderiet. På skylten i fönstret står det ”Ändringssömnad – snabbt och billigt”. Han har med sig ett par byxor som är för långa och en kavaj som är för stor.',
 'Skräddaren heter Omar. Han mäter benen och kavajen. – Jag kan korta byxorna och sy in kavajen lite i midjan, säger han. Det tar en vecka.',
 'Johan visar också en gammal kostym som han fick av sin pappa. – Kan du sy om den så att den passar mig? Omar tittar på den länge. – Ja, men det blir ett stort jobb, säger han.'],
 [ch('q1', 'detail', 'Varför lämnar Johan skjortorna till tvätteriet?', ['Han har inte tid att stryka dem.', 'Han har ingen tvättmaskin.', 'De är för stora.', 'De är nya.'],
     'Han behöver se fin ut, men han har inte tid att stryka skjortor varje kväll.', '{毎晩|まいばん}ワイシャツにアイロンをかける{時間|じかん}がないからです。'),
  ch('q2', 'usage', 'Vad ska Johan göra med inlämningslappen?', ['Visa den när han hämtar skjortorna', 'Sätta den på skjortan', 'Slänga den direkt', 'Ge den till skräddaren'],
     'Johan får en inlämningslapp och ska hämta skjortorna på torsdag.', '{預|あず}かり{証|しょう}は、{品物|しなもの}を{受|う}け{取|と}るときに{見|み}せるものです。'),
  tf('q3', 'detail', 'Fläckbehandlingen ingår i priset för skjorttvätten.', False,
     'Det kostar lite extra.', 'しみ{抜|ぬ}きには{追加|ついか}{料金|りょうきん}がかかります。'),
  ch('q4', 'usage', 'Vad betyder det att korta byxorna?', ['Göra dem kortare', 'Göra dem smalare', 'Göra dem längre', 'Tvätta dem'],
     '– Jag kan korta byxorna och sy in kavajen lite i midjan, säger han.', '「korta」は{短|みじか}くするという{意味|いみ}です。{細|ほそ}くするのは「sy in」です。'),
  tf('q5', 'inference', 'Det är mer arbete att sy om kostymen än att korta byxorna.', True,
     '– Ja, men det blir ett stort jobb, säger han.', 'スーツを{仕立|した}て{直|なお}すのは{大|おお}きな{仕事|しごと}だと{言|い}っています。')])
conv = ('Ni pratar om att lämna kläder till tvätteri och skrädderi.',
 ['Har du lämnat kläder till ett tvätteri någon gång? Vad var det?', 'Vad gör du när ett par byxor är för långa?',
  'Skulle du låta sy om ett gammalt plagg?', 'Är det vanligt att lämna skjortor till tvätt i Japan?'])
v4(35, 'kemtvatt-och-skradderi', 'Kemtvätt och skrädderi', 'クリーニング{店|てん}と{洋服|ようふく}{直|なお}し',
   'Lär dig lämna in kläder på ett tvätteri och förklara för en skräddare hur ett plagg ska ändras.',
   'クリーニング{店|てん}に{服|ふく}を{預|あず}けたり、{仕立|した}て{屋|や}にどう{直|なお}してほしいか{説明|せつめい}したりできるようになります。',
   'B1', reading, conv, tags=['vardag', 'kläder', 'service'])
