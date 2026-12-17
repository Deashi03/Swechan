import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
fix('s.skyndsam.1', examples=[
    {'sv': 'Polisen ska arbeta skyndsamt med utredningen.', 'ja': '{警察|けいさつ}は{捜査|そうさ}を{迅速|じんそく}に{進|すす}めなければなりません。'},
    {'sv': 'Eftersom den misstänkta mannen är häktad krävs en skyndsam utredning.', 'ja': '{容疑者|ようぎしゃ}の{男|おとこ}が{勾留|こうりゅう}されているので、{迅速|じんそく}な{捜査|そうさ}が{求|もと}められます。'}],
    explanation={'sv': 'Skyndsam är ett formellt ord, och man använder det oftast som skyndsamt. Lagen säger att en förundersökning ska vara skyndsam, särskilt när den som är misstänkt är häktad.',
                 'ja': '「skyndsam」はかたい{言葉|ことば}で、ふつうは「skyndsamt（{迅速|じんそく}に）」の{形|かたち}で{使|つか}います。{法律|ほうりつ}は、{特|とく}に{容疑者|ようぎしゃ}が{勾留|こうりゅう}されているとき、{予備捜査|よびそうさ}を{迅速|じんそく}に{進|すす}めるよう{定|さだ}めています。'})
fix('s.ta-del-av.1', examples=[
    {'sv': 'Alla kan ta del av informationen på kommunens hemsida.', 'ja': '{誰|だれ}でも{市|し}のホームページでその{情報|じょうほう}を{見|み}ることができます。'},
    {'sv': 'Den misstänkta mannen har nu tagit del av hela utredningen.', 'ja': '{容疑者|ようぎしゃ}の{男|おとこ}は、すでに{捜査資料|そうさしりょう}{全体|ぜんたい}に{目|め}を{通|とお}しました。'}],
    explanation={'sv': 'Ta del av är lite formellt. När en förundersökning är nästan klar har den som är misstänkt rätt att ta del av det som polisen har kommit fram till.',
                 'ja': '「ta del av」は{少|すこ}しかたい{表現|ひょうげん}です。{予備捜査|よびそうさ}がほぼ{終|お}わると、{容疑者|ようぎしゃ}には{警察|けいさつ}がつかんだ{内容|ないよう}に{目|め}を{通|とお}す{権利|けんり}があります。'})
fix('s.delge.1', explanation={
    'sv': 'Delge är ett ord från lagen. När polisen förhör någon som är skäligen misstänkt ska personen delges misstanke. När förundersökningen är nästan klar delges den som är misstänkt också allt material, så att hen kan ta del av det.',
    'ja': '「delge」は{法律|ほうりつ}の{言葉|ことば}です。{合理的|ごうりてき}な{嫌疑|けんぎ}のある{人|ひと}を{取|と}り{調|しら}べるときは、その{人|ひと}に{容疑|ようぎ}を{告知|こくち}しなければなりません。{予備捜査|よびそうさ}がほぼ{終|お}わると、{捜査資料|そうさしりょう}も{容疑者|ようぎしゃ}に{告知|こくち}され、{目|め}を{通|とお}せるようになります。'})
reading = ('När utredningen är klar', [
 'En förundersökning ska vara skyndsam. Polisen ska utreda saken utan att vänta i onödan, särskilt om den som är misstänkt sitter häktad. Allt som har betydelse skrivs in i ett protokoll, till exempel förhör, spår och beslag.',
 'Den som är misstänkt har rättigheter under utredningen. Redan i det första förhöret ska polisen delge personen misstanken, så att hen formellt får veta vad hen är misstänkt för. När utredningen är nästan klar får hen ta del av allt material och be polisen att göra fler förhör eller undersöka mer.',
 'Polisen kan inte klara upp alla brott. Om polisen inte hittar någon som kan misstänkas, eller om bevisen inte räcker, måste man lägga ner förundersökningen. Saken är då ouppklarad. Men den kan öppnas igen om polisen får nya tips eller nya spår, och ibland händer det att polisen kan klara upp ett brott efter många år.',
 'Om bevisen räcker går saken vidare till domstol, och det blir en rättegång. Rättegången hålls i en rättssal. De som dömer sitter framme vid ett bord, och de två sidorna sitter på var sin sida. Den som vill lyssna sitter längst bak, eftersom de flesta rättegångar är öppna för alla.',
 'Under rättegången får båda sidor berätta, och vittnen kan få vittna. Man får inte ta bilder eller filma i rättssalen. Efter rättegången kommer domstolen fram till en dom.'],
 [tf('q1', 'detail', 'Den misstänkta personen ska få veta vad hen är misstänkt för.', True,
     'Redan i det första förhöret ska polisen delge personen misstanken, så att hen formellt får veta vad hen är misstänkt för.', '{最初|さいしょ}の{取|と}り{調|しら}べで、{何|なに}の{容疑|ようぎ}なのかを{正式|せいしき}に{告知|こくち}されます。'),
  ch('q2', 'usage', 'Vilket ord passar? Polisen har inte hittat vem som gjorde det, så saken är …', ['ouppklarad', 'skyndsam', 'häktad', 'öppen för alla'],
     'Saken är då ouppklarad.', '{犯人|はんにん}がわからない{事件|じけん}は「ouppklarad（{未解決|みかいけつ}）」です。'),
  tf('q3', 'inference', 'En ouppklarad sak kan aldrig öppnas igen.', False,
     'Men den kan öppnas igen om polisen får nya tips eller nya spår, och ibland händer det att polisen kan klara upp ett brott efter många år.', '{新|あたら}しい{情報|じょうほう}や{痕跡|こんせき}があれば、{捜査|そうさ}は{再開|さいかい}されることがあります。'),
  ch('q4', 'detail', 'Var sitter de som vill lyssna på en rättegång?', ['Längst bak', 'Framme vid bordet', 'Bredvid den som dömer', 'Utanför rättssalen'],
     'Den som vill lyssna sitter längst bak, eftersom de flesta rättegångar är öppna för alla.', '{傍聴|ぼうちょう}する{人|ひと}はいちばん{後|うし}ろに{座|すわ}ります。'),
  ch('q5', 'inference', 'När blir det en rättegång?', ['När bevisen räcker', 'När förundersökningen läggs ner', 'När saken är ouppklarad', 'När polisen inte hittar någon misstänkt'],
     'Om bevisen räcker går saken vidare till domstol, och det blir en rättegång.', '{証拠|しょうこ}が{十分|じゅうぶん}あれば、{事件|じけん}は{裁判所|さいばんしょ}に{送|おく}られ、{裁判|さいばん}が{開|ひら}かれます。')])
conv = ('Ni pratar om vad som händer när polisens utredning är klar.',
 ['Varför tror du att lagen säger att en förundersökning ska vara skyndsam?', 'Varför är det viktigt att den misstänkta personen får ta del av utredningen?',
  'Känner du till ett brott som har varit ouppklarat länge?', 'Skulle du vilja lyssna på en rättegång? Varför eller varför inte?'])
fd(83, 'fran-utredning-till-rattegang', 'Från utredning till rättegång', '{捜査|そうさ}から{裁判|さいばん}まで',
   'Lär dig förklara vilka rättigheter en misstänkt person har under utredningen, varför vissa brott aldrig klaras upp och hur en rättegång går till.',
   '{捜査中|そうさちゅう}に{容疑者|ようぎしゃ}にどんな{権利|けんり}があるか、なぜ{解決|かいけつ}しない{事件|じけん}があるのか、そして{裁判|さいばん}がどのように{進|すす}むかを{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['juridik', 'domstol'])
