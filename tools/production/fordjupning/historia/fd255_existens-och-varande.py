import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
fix('s.autonom.1', explanation={'sv': 'Autonom betyder att något klarar sig och bestämmer själv. Om teknik säger man att en bil, en drönare eller en robot är autonom när den kan fatta egna beslut utan en människa. Ordet används också i politiken: en autonom region har rätt att bestämma mycket själv.',
    'ja': '「autonom」は、{自分|じぶん}の{力|ちから}でやっていき、{自分|じぶん}で{決|き}めるという{意味|いみ}です。{技術|ぎじゅつ}では、{車|くるま}やドローン、ロボットが{人間|にんげん}なしで{自分|じぶん}で{判断|はんだん}できるとき「autonom」と{言|い}います。{政治|せいじ}でも「en autonom region（{自治区|じちく}）」のように、{多|おお}くのことを{自分|じぶん}で{決|き}められる{地域|ちいき}に{使|つか}います。'})
fix('s.metafysik.1', explanation={'sv': 'Metafysik är den del av filosofin som ställer de mest grundläggande frågorna: Vad finns? Vad är tid? Har allt en orsak? Ordet kommer från grekiska och betyder ungefär ”efter fysiken”.',
    'ja': '「metafysik（{形而上学|けいじじょうがく}）」は、「{何|なに}が{存在|そんざい}するか」「{時間|じかん}とは{何|なに}か」「すべてに{原因|げんいん}があるか」など、もっとも{根本的|こんぽんてき}な{問|と}いを{扱|あつか}う{哲学|てつがく}の{分野|ぶんや}です。ギリシャ{語|ご}で「{自然学|しぜんがく}の{後|あと}」という{意味|いみ}から{来|き}ています。'})
reading = ('Vad finns, och vem kan känna?', [
 'Den kanske äldsta frågan i filosofin är enkel att ställa men svår att svara på: Vad finns? Den del av filosofin som arbetar med sådana frågor kallas metafysik. Ordet kommer från grekiska. Böckerna där Aristoteles skrev om de här frågorna låg efter hans böcker om fysik, och därför fick de namnet ”efter fysiken”.',
 'I metafysiken skiljer man mellan att något existerar och vad det är. Drakar finns i sagor, men de existerar inte på riktigt. En sten och ett träd finns till, men de är olika ting. Filosofer talar också om varandet, alltså det att något över huvud taget är. Varför finns det något i stället för ingenting?',
 'Frågan om existens handlar inte bara om saker. Den handlar också om människans tillvaro. Vi vet att vi ska dö, och vi måste själva bestämma vad vårt liv ska betyda. Många filosofer på 1900-talet menade att det är just detta som skiljer människan från tingen.',
 'I dag ställer tekniken nya frågor. Det finns autonoma bilar och robotar som fattar beslut utan människor. År 1950 beskrev en engelsk matematiker ett test: en människa skriver med en dator och med en annan människa och ska gissa vem som är datorn. Om hon inte kan säga det säkert, klarar datorn turingtestet.',
 'Men att klara turingtestet är inte samma sak som att vara kännande. En dator kan svara som en människa utan att känna smärta eller glädje. Kan en maskin någon gång få en egen inre tillvaro? Det är en gammal fråga från metafysiken i en ny form.',
 ], [
  ch('q1', 'detail', 'Varför fick metafysiken sitt namn?', ['Böckerna låg efter Aristoteles böcker om fysik', 'Den är svårare än fysik', 'Den kommer före fysiken', 'Aristoteles var fysiker'],
     'Böckerna där Aristoteles skrev om de här frågorna låg efter hans böcker om fysik, och därför fick de namnet ”efter fysiken”.', 'アリストテレスのその{本|ほん}が{自然学|しぜんがく}の{本|ほん}の{後|あと}に{置|お}かれていたので、「{自然学|しぜんがく}の{後|あと}」と{呼|よ}ばれるようになりました。'),
  tf('q2', 'usage', 'Enligt texten existerar drakar på riktigt.', False,
     'Drakar finns i sagor, men de existerar inte på riktigt.', '{竜|りゅう}はおとぎ{話|ばなし}には{出|で}てきますが、{本当|ほんとう}には{存在|そんざい}しません。'),
  ch('q3', 'detail', 'Vad ska människan gissa i turingtestet?', ['Vem som är datorn', 'Vad datorn känner', 'Hur gammal datorn är', 'Vem som skrev testet'],
     'År 1950 beskrev en engelsk matematiker ett test: en människa skriver med en dator och med en annan människa och ska gissa vem som är datorn.', '{人間|にんげん}がコンピューターともう{一人|ひとり}の{人間|にんげん}と{文字|もじ}でやりとりし、どちらがコンピューターかを{当|あ}てます。'),
  ch('q4', 'usage', 'Vilket ord betyder att man kan känna smärta och glädje?', ['Kännande', 'Autonom', 'Varande', 'Ting'],
     'En dator kan svara som en människa utan att känna smärta eller glädje.', '「kännande」は、{痛|いた}みや{喜|よろこ}びを{感|かん}じることができるという{意味|いみ}です。'),
  tf('q5', 'inference', 'En dator som klarar turingtestet behöver inte kunna känna något.', True,
     'Men att klara turingtestet är inte samma sak som att vara kännande.', 'チューリングテストに{合格|ごうかく}することと、{感覚|かんかく}を{持|も}つことは{同|おな}じではありません。'),
 ])
conv = ('Ni pratar om vad som finns och om maskiner som tänker.',
 ['Har du någon gång funderat över varför något över huvud taget finns?', 'Tror du att en dator kan bli kännande? Varför eller varför inte?', 'Skulle du åka i en autonom bil? Varför?', 'Vad tycker du gör en människas tillvaro meningsfull?'])
fd(255, 'existens-och-varande', 'Existens och varande', '{存在|そんざい}とあること',
   'Lär dig tala om filosofins frågor om vad som finns och vad det betyder att existera. Du kan också diskutera på svenska om en maskin kan tänka eller känna, och vad turingtestet visar.',
   '{何|なに}が{存在|そんざい}するのか、{存在|そんざい}するとはどういうことかという{哲学|てつがく}の{問|と}いについて{話|はな}せるようになります。また、{機械|きかい}が{考|かんが}えたり{感|かん}じたりできるか、チューリングテストが{何|なに}を{示|しめ}すかを、スウェーデン{語|ご}で{議論|ぎろん}できるようになります。',
   'C1', reading, conv, tags=['historia', 'filosofi', 'teknik'])
