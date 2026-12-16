import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fo import *
fix('s.nita.1', examples=[{'sv': 'På lektionen nitade hon ihop två bitar plåt.', 'ja': '{授業|じゅぎょう}で、{彼女|かのじょ}は{二枚|にまい}の{金属板|きんぞくばん}をリベットでつなぎました。'},
                          {'sv': 'Förr nitade man ihop stora fartyg av plåt.', 'ja': '{昔|むかし}は、{大|おお}きな{船|ふね}を{金属板|きんぞくばん}をリベットでつないで{造|つく}っていました。'}])
fix('s.rosta-fast.1', explanation={
    'sv': 'En skruv eller en mutter som har suttit ute i regn i många år kan rosta fast. Då kan lite olja hjälpa, men man måste ofta vänta en stund innan den går att lossa.',
    'ja': '{何年|なんねん}も{雨|あめ}に{当|あ}たっていたねじやナットは、さびついてしまうことがあります。そんなときは{少|すこ}しの{油|あぶら}が{役|やく}に{立|た}ちますが、ゆるめられるようになるまでしばらく{待|ま}つ{必要|ひつよう}があることも{多|おお}いです。'})
fix('s.hydraulik.1', explanation={
    'sv': 'I hydraulik trycker en pump en vätska, oftast olja, genom slangar till en cylinder. Trycket sprider sig lika mycket åt alla håll i vätskan, så en liten kraft vid pumpen kan bli en mycket stor kraft i en stor cylinder. Därför kan en grävmaskin lyfta flera ton.',
    'ja': '{油圧|ゆあつ}では、ポンプが{液体|えきたい}（たいていはオイル）をホースからシリンダーに{送|おく}ります。{圧力|あつりょく}は{液体|えきたい}の{中|なか}でどの{方向|ほうこう}にも{同|おな}じように{伝|つた}わるので、ポンプでの{小|ちい}さな{力|ちから}が、{大|おお}きなシリンダーではとても{大|おお}きな{力|ちから}になります。そのため、ショベルカーは{何|なん}トンもの{物|もの}を{持|も}ち{上|あ}げられます。'})
fix('s.hydraulolja.1', examples=[{'sv': 'Grävmaskinen behöver mer hydraulolja.', 'ja': 'ショベルカーには{作動油|さどうゆ}をもっと{入|い}れる{必要|ひつよう}があります。'},
                                 {'sv': 'Hydrauloljan hade runnit ut på marken.', 'ja': '{作動油|さどうゆ}が{地面|じめん}に{流|なが}れ{出|だ}していました。'}])

reading = ('Hydraulik: stor kraft med olja', [
 'En grävmaskin kan lyfta flera ton, men föraren behöver bara röra några små spakar. Det beror på hydraulik, en teknik där en vätska under tryck gör jobbet. Vätskan är oftast hydraulolja. Olja passar bra, eftersom den inte går att trycka ihop och samtidigt smörjer delarna.',
 'En pump trycker oljan genom slangar till en cylinder. Inne i cylindern sitter en kolv. När pumpen pumpar in mer olja, skjuts kolven ut, och då rör sig till exempel armen på grävmaskinen. Ventiler bestämmer vart oljan ska gå. Föraren öppnar och stänger ventilerna med sina spakar.',
 'Det viktiga med hydraulik är att trycket sprider sig lika mycket åt alla håll i vätskan. Om kolven i den stora cylindern har tio gånger större yta än kolven vid pumpen, blir kraften också tio gånger större. En liten kraft kan alltså lyfta något mycket tungt.',
 'Man måste ta hand om hydrauliken. Oljan ska vara ren, eftersom smuts kan skada pumpen och ventilerna. En slang som går sönder kan släppa ut mycket olja på marken, och då måste man byta den direkt.',
 'Många delar i en maskin sitter ihop med skruvar och bultar, och de kan rosta fast efter några år ute i regn. Andra delar, till exempel plåtar som inte ska tas isär, nitar man ihop. Den som arbetar med stora maskiner behöver därför kunna både hydraulik och vanligt arbete med verktyg.'],
 [ch('q1', 'detail', 'Varför passar olja bra i hydraulik?', ['Den går inte att trycka ihop och smörjer delarna', 'Den är billig', 'Den brinner lätt', 'Den blir tjock i kyla'],
     'Olja passar bra, eftersom den inte går att trycka ihop och samtidigt smörjer delarna.', 'オイルは{押|お}し{縮|ちぢ}められず、{同時|どうじ}に{部品|ぶひん}をなめらかにするので{適|てき}しています。'),
  tf('q2', 'detail', 'Ventilerna bestämmer vart oljan ska gå.', True,
     'Ventiler bestämmer vart oljan ska gå.', 'オイルがどこへ{流|なが}れるかはバルブが{決|き}めます。'),
  ch('q3', 'usage', 'Vilket ord passar? ”Muttern har suttit ute i regn i tio år och har ___.”', ['rostat fast', 'nitat', 'pumpat', 'lossat'],
     'Många delar i en maskin sitter ihop med skruvar och bultar, och de kan rosta fast efter några år ute i regn.', '{雨|あめ}に{長|なが}く{当|あ}たってさびて{動|うご}かなくなることを「rosta fast」と{言|い}います。'),
  tf('q4', 'inference', 'Med hydraulik kan en liten kraft bli en stor kraft.', True,
     'En liten kraft kan alltså lyfta något mycket tungt.', '{小|ちい}さな{力|ちから}で、とても{重|おも}いものを{持|も}ち{上|あ}げることができます。'),
  ch('q5', 'detail', 'Varför ska hydrauloljan vara ren?', ['Smuts kan skada pumpen och ventilerna', 'Annars blir den för tunn', 'Annars luktar den illa', 'Smuts gör kolven större'],
     'Oljan ska vara ren, eftersom smuts kan skada pumpen och ventilerna.', '{汚|よご}れがあるとポンプやバルブを{傷|いた}めるからです。')])
conv = ('Ni pratar om stora maskiner och om att arbeta med maskiner.',
 ['Vilka maskiner med hydraulik har du sett, till exempel på en byggarbetsplats?', 'Skulle du vilja köra en grävmaskin? Varför eller varför inte?',
  'Har du försökt lossa något som har rostat fast? Hur gick det?', 'Vilka yrken med maskiner finns det i din stad?'])
fo(50, 'hydraulik', 'Hydraulik', '{油圧|ゆあつ}',
   'Lär dig förklara hur en maskin med hydraulik kan lyfta tunga saker med en liten kraft, och vad man måste tänka på när man tar hand om den.',
   '{油圧|ゆあつ}{機械|きかい}がどのように{小|ちい}さな{力|ちから}で{重|おも}いものを{持|も}ち{上|あ}げるか、また{整備|せいび}するときに{何|なに}に{気|き}をつけるべきかを{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['teknik', 'maskiner'])
