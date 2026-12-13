import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from vd import *
fix('s.famn.1', defSv='Platsen framför kroppen mellan armarna, där man håller något eller någon.',
    defJa='{何|なに}かや{誰|だれ}かを{抱|かか}える、{体|からだ}の{前|まえ}の{両腕|りょううで}の{間|あいだ}。')
fix('s.kånka.1', examples=[
    {'sv': 'Vi kånkade på soffan uppför trapporna.', 'ja': '{私|わたし}たちはソファを{苦労|くろう}して{階段|かいだん}の{上|うえ}まで{運|はこ}びました。'},
    {'sv': 'Jag kånkade hem alla påsar från affären själv.', 'ja': '{私|わたし}は{店|みせ}から{全部|ぜんぶ}の{袋|ふくろ}を{一人|ひとり}でやっと{家|いえ}まで{運|はこ}びました。'}],
    explanation={'sv': 'Att kånka betyder att bära något som är tungt och svårt att hålla, så att det blir jobbigt. Man säger ofta att man kånkar på något, till exempel kånkar på påsar hem från affären. Ordet är lite vardagligt och visar att man tycker att det är tungt och tråkigt att bära.',
                 'ja': '「kånka」は、{重|おも}くて{持|も}ちにくいものを、{大変|たいへん}な{思|おも}いをして{運|はこ}ぶことです。「kånka på påsar（{買|か}い{物袋|ものぶくろ}を{苦労|くろう}して{運|はこ}ぶ）」のように「kånka på ～」の{形|かたち}でよく{使|つか}います。{少|すこ}しくだけた{言葉|ことば}で、{重|おも}くて{面倒|めんどう}だという{気持|きも}ちが{表|あらわ}れます。'})
fix('s.lyft.4', defSv='I sporter där man lyfter mycket tunga saker: ett försök att lyfta stången, eller en av övningarna.')
reading = ('Flyttdagen', [
 'Sara och Johan ska flytta till en större lägenhet. Johan har haft ont i ryggen, så han vill att alla som hjälper till använder rätt lyftteknik. – Böj på knäna och lyft med benen, inte med ryggen! säger han.',
 'Deras vän Kenji bär en stor låda med böcker i famnen. Den är tung, men han orkar. Han ställer ner lådan försiktigt i flyttbilen.',
 'Sara och Anna kånkar på en tung soffa nerför trappan. – Håll i ordentligt, säger Sara. Bara ett lyft till!',
 'Det gamla pianot är för tungt att bära. Tre grannar kommer och hjälper till. Alla måste anstränga sig när de baxar pianot genom dörren.',
 'Till sist ska Johan ta med en gammal matta. Den ligger under ett tungt bord. Han rycker i mattan, men den sitter kvar. – Lyft bordet först! säger Sara och skrattar.',
 'På kvällen är alla trötta. Sara bjuder alla på mat i den nya lägenheten. – Tack för hjälpen, säger hon. Utan er hade vi aldrig klarat det.'],
 [ch('q1', 'detail', 'Hur ska man lyfta, enligt Johan?', ['Med benen', 'Med ryggen', 'Med en hand', 'Snabbt'],
     '– Böj på knäna och lyft med benen, inte med ryggen! säger han.', '{膝|ひざ}を{曲|ま}げて、{背中|せなか}ではなく{脚|あし}の{力|ちから}で{持|も}ち{上|あ}げます。'),
  ch('q2', 'usage', 'Sara och Anna ”kånkar på” en soffa. Vad betyder det?', ['De bär den, och det är tungt och jobbigt', 'De säljer den', 'De sitter i den', 'De tvättar den'],
     'Sara och Anna kånkar på en tung soffa nerför trappan.', '「kånka på」は、{重|おも}いものを{苦労|くろう}して{運|はこ}ぶことです。'),
  tf('q3', 'detail', 'Kenji bär pianot själv.', False,
     'Tre grannar kommer och hjälper till.', 'ピアノは{重|おも}すぎるので、{近所|きんじょ}の{人|ひと}が3{人|にん}{手伝|てつだ}いに{来|き}ます。'),
  ch('q4', 'detail', 'Vad händer när Johan rycker i mattan?', ['Den sitter kvar', 'Den går sönder', 'Bordet faller', 'Mattan kommer med'],
     'Han rycker i mattan, men den sitter kvar.', 'ヨハンがじゅうたんをぐいっと{引|ひ}いても、じゅうたんは{動|うご}きません。'),
  tf('q5', 'inference', 'Sara är glad att vännerna hjälpte till.', True,
     '– Tack för hjälpen, säger hon.', 'サラは「{手伝|てつだ}ってくれてありがとう」と{言|い}って、みんなに{食事|しょくじ}をごちそうしています。')])
conv = ('Ni pratar om att lyfta och bära tunga saker, till exempel när någon flyttar.',
 ['Har du hjälpt någon att flytta? Vad var tyngst?', 'Hur lyfter du något tungt?', 'Vad bjuder man på när vänner har hjälpt till i Japan?', 'Har du någon gång skadat ryggen när du lyfte något?'])
vd(57, 'tunga-lyft-pa-flyttdagen', 'Tunga lyft på flyttdagen', '{引|ひ}っ{越|こ}しの{日|ひ}の{重|おも}い{荷物|にもつ}',
   'Lär dig förklara hur man lyfter och bär tunga saker på ett säkert sätt och be andra hålla i och ställa ner.',
   '{重|おも}いものを{安全|あんぜん}に{持|も}ち{上|あ}げて{運|はこ}ぶ{方法|ほうほう}を{説明|せつめい}し、ほかの{人|ひと}に「しっかり{持|も}って」「{降|お}ろして」と{頼|たの}めるようになります。',
   'B1', reading, conv, tags=['kroppen', 'flytta'])
