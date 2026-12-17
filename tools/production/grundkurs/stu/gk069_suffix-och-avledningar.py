import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from gk import *
fix('s.suffix.1',
 defSv='En kort del som man sätter efter ett ord för att göra ett nytt ord, till exempel -het i svaghet.',
 defJa='{新|あたら}しい{言葉|ことば}を{作|つく}るために、{言葉|ことば}の{後|あと}につける{短|みじか}い{部分|ぶぶん}。たとえば「svaghet（{弱|よわ}さ）」の「-het」。',
 explanation={'sv': 'Ett suffix kan ändra ordklassen: adjektivet svag blir substantivet svaghet, och verbet tvätta blir adjektivet tvättbar. Ett annat vanligt suffix är -lig.',
              'ja': '{接尾辞|せつびじ}は{品詞|ひんし}を{変|か}えることがあります。{形容詞|けいようし} svag（{弱|よわ}い）は{名詞|めいし} svaghet（{弱|よわ}さ）に、{動詞|どうし} tvätta（{洗|あら}う）は{形容詞|けいようし} tvättbar（{洗濯|せんたく}できる）になります。ほかに「-lig」もよく{使|つか}います。'})
fix('s.avledning.1', examples=[
 {'sv': 'Lärare är en avledning av lära.', 'ja': 'lärare（{先生|せんせい}）は lära（{教|おし}える）の{派生語|はせいご}です。'},
 {'sv': 'Av ordet ”läsa” finns många avledningar, till exempel läsare och läsbar.', 'ja': '「läsa（{読|よ}む）」からは、läsare（{読者|どくしゃ}）や läsbar（{読|よ}める）など、たくさんの{派生語|はせいご}ができています。'}])
fix('s.avledning.2',
 defSv='Det att man för bort vatten, värme eller något annat.',
 defJa='{水|みず}や{熱|ねつ}などを、ほかの{場所|ばしょ}へ{流|なが}して{逃|に}がすこと。')
fix('s.oärlig.1', explanation={
 'sv': 'En oärlig person säger inte sanningen eller följer inte reglerna, till exempel på ett prov eller med pengar. Motsatsen är ärlig.',
 'ja': 'oärlig な{人|ひと}は、たとえば{試験|しけん}やお{金|かね}のことで、{本当|ほんとう}のことを{言|い}わなかったり、ルールを{守|まも}らなかったりします。{反対|はんたい}は ärlig です。'})
reading = ('Nya ord med små delar', [
 'En avledning är ett ord som har bildats av ett annat ord med ett prefix eller ett suffix. Ett prefix står före ordet, och ett suffix står efter. Delarna är inte egna ord, men de ändrar betydelsen eller ordklassen.',
 'Det vanligaste prefixet på svenska är o-. Det ger ordet motsatt betydelse. Den som är oärlig säger inte sanningen. Något som är ofarligt kan inte skada någon. En regel som är orättvis är inte lika bra för alla, och den som är otålig kan inte vänta.',
 'Ett annat prefix finns i ordet misslyckas. Det visar att något går fel. Om man misslyckas har man inte lyckats med det man har försökt.',
 'Suffix kan göra ett verb eller ett adjektiv till ett substantiv. Ordet vänlighet är byggt av ett adjektiv och suffixet -het. Med ett annat suffix blir verbet läsa till läsare, en person som läser. Ordet barndom är byggt av barn och ett suffix, och det betyder den tid i livet när man är barn.',
 'Den som känner igen delarna kan ofta förstå ett nytt ord utan att slå upp det. Därför är det bra att lära sig de vanligaste prefixen och suffixen.'],
 [ch('q1', 'detail', 'Var står ett suffix?', ['Efter ordet', 'Före ordet', 'Mitt i ordet', 'I en egen mening'],
     'Ett prefix står före ordet, och ett suffix står efter.', '{接尾辞|せつびじ}は{言葉|ことば}の{後|あと}につきます。'),
  ch('q2', 'usage', 'Vilket ord betyder ”som inte kan vänta”?', ['otålig', 'ofarlig', 'oärlig', 'orättvis'],
     'En regel som är orättvis är inte lika bra för alla, och den som är otålig kan inte vänta.', '{待|ま}てない{人|ひと}は「otålig（せっかちな）」です。'),
  tf('q3', 'detail', 'Prefixet o- ger ordet motsatt betydelse.', True,
     'Det ger ordet motsatt betydelse.', '{接頭辞|せっとうじ}「o-」は{反対|はんたい}の{意味|いみ}を{作|つく}ります。'),
  tf('q4', 'inference', 'Ordet ”läsare” är en avledning.', True,
     'Med ett annat suffix blir verbet läsa till läsare, en person som läser.', 'läsare は läsa に{接尾辞|せつびじ}をつけた{派生語|はせいご}です。'),
  ch('q5', 'usage', 'Vilket ord passar? ”Jag försökte, men jag … med provet.”', ['misslyckades', 'skrev', 'läste', 'började'],
     'Om man misslyckas har man inte lyckats med det man har försökt.', '{試|ため}したのにうまくいかなかったので、「misslyckades（{失敗|しっぱい}した）」です。')])
conv = ('Ni pratar om hur man kan förstå nya ord genom deras delar.',
 ['Vilka svenska ord med o- känner du till?', 'Finns det något i japanskan som fungerar som prefix och suffix?',
  'Berätta om en gång när du misslyckades med något och vad du lärde dig.', 'Vad minns du bäst från din barndom?'])
gk(69, 'suffix-och-avledningar', 'Suffix och avledningar', '{接尾辞|せつびじ}と{派生語|はせいご}',
   'Lär dig hur svenska ord kan byggas med små delar före och efter ordet, och hur du kan använda det för att förstå ord som du aldrig har sett.',
   'スウェーデン{語|ご}の{言葉|ことば}が、{前|まえ}や{後|あと}につく{小|ちい}さな{部分|ぶぶん}でどのように{作|つく}られるか、そしてそれを{使|つか}って{初|はじ}めて{見|み}る{言葉|ことば}をどう{理解|りかい}できるかを{学|まな}びます。',
   'B1', reading, conv, tags=['språk', 'ordbildning'])
