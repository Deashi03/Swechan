import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
fix('s.dyngbagge.1', defSv='En skalbagge som lever av bajs från andra djur.',
    examples=[{'sv': 'Dyngbaggen gräver ner bajs från kor i marken.', 'ja': '{糞虫|ふんちゅう}はウシのふんを{地面|じめん}に{埋|う}めます。'}])
fix('s.asätare.1', examples=[{'sv': 'Räven är en asätare som gärna äter döda djur vid vägen.', 'ja': 'キツネは、{道|みち}ばたの{死|し}んだ{動物|どうぶつ}をよく{食|た}べる{腐肉食|ふにくしょく}の{動物|どうぶつ}です。'},
 {'sv': 'Örnar och rävar blir ofta asätare på vintern.', 'ja': 'ワシやキツネは、{冬|ふゆ}にはよく{死|し}んだ{動物|どうぶつ}を{食|た}べます。'}],
    explanation={'sv': 'En asätare äter kroppar av djur som redan är döda. Korpar, örnar och rävar äter ofta döda djur, särskilt på vintern. Asätare gör nytta i naturen, eftersom de tar bort döda djur.',
 'ja': '「asätare」は、すでに{死|し}んでいる{動物|どうぶつ}の{体|からだ}を{食|た}べる{動物|どうぶつ}です。ワタリガラス、ワシ、キツネなどは、{特|とく}に{冬|ふゆ}によく{死|し}がいを{食|た}べます。{死|し}んだ{動物|どうぶつ}を{片付|かたづ}けてくれるので、{自然|しぜん}の{中|なか}で{役|やく}に{立|た}っています。'})
fix('s.nedbrytning.2', explanation={'sv': 'Nedbrytning i naturen betyder att något som har dött bryts ner till mindre och mindre delar, tills bara näringsämnen och mörk jord finns kvar. Nedbrytningen är snabb i värme och fukt och långsam i kyla och torka. I en kall myr kan det ta tusentals år.',
 'ja': '{自然|しぜん}の「nedbrytning（{分解|ぶんかい}）」は、{死|し}んだものがだんだん{小|ちい}さく{分|わ}けられ、{最後|さいご}には{栄養素|えいようそ}と{黒|くろ}っぽい{土|つち}だけが{残|のこ}ることです。{暖|あたた}かく{湿|しめ}っていると{速|はや}く、{寒|さむ}く{乾|かわ}いていると{遅|おそ}く{進|すす}みます。{冷|つめ}たい{湿原|しつげん}では{何千年|なんぜんねん}もかかることがあります。'})
fix('s.nedbrytning.1', examples=[{'sv': 'Ljus och fukt gör att nedbrytningen går snabbare.', 'ja': '{光|ひかり}と{湿気|しっけ}は{劣化|れっか}を{早|はや}めます。'},
 {'sv': 'Museet försöker bromsa nedbrytningen av det gamla papperet.', 'ja': '{博物館|はくぶつかん}は{古|ふる}い{紙|かみ}の{劣化|れっか}を{遅|おく}らせようとしています。'}])
fix('s.näringsämne.2', explanation={'sv': 'Växter behöver näringsämnen, till exempel kväve och kalium, för att växa. De tar upp dem med rötterna ur jorden eller ur vattnet. Näringsämnena kommer bland annat från nedbrytningen av döda växter och djur.',
 'ja': '{植物|しょくぶつ}は{育|そだ}つために、{窒素|ちっそ}やカリウムなどの{栄養素|えいようそ}を{必要|ひつよう}とします。{根|ね}で{土|つち}や{水|みず}から{吸|す}い{上|あ}げます。これらの{栄養素|えいようそ}は、{死|し}んだ{植物|しょくぶつ}や{動物|どうぶつ}の{分解|ぶんかい}などから{来|き}ます。'})
reading = ('Vad händer med det som dör?', [
 'Varje år dör miljontals växter och djur i en svensk skog. Ändå ligger skogen inte full av döda löv och djur. Det beror på att andra arter tar hand om det som har dött. Varje art har en ekologisk nisch, alltså en roll i ekosystemet, och många arter har som roll att städa.',
 'När ett större djur dör blir kadavret snabbt mat åt andra. Korpar, örnar och rävar är asätare, som äter av döda djur som de inte själva har dödat. Sedan kommer flugor och skalbaggar. Till slut finns det bara ben kvar.',
 'Även spillning från djur tas om hand. En dyngbagge lever av bajs från kor, hästar och andra djur. Den gräver ner det i marken eller lägger sina ägg i det. På så sätt hamnar näringen i jorden i stället för att ligga kvar ovanpå.',
 'Det mesta arbetet görs ändå av mycket små nedbrytare: maskar, svampar och bakterier. Nedbrytningen går snabbt när det är varmt och fuktigt och långsamt när det är kallt och torrt. Av löv, rötter och döda djur blir till slut humus, den mörka delen av jorden.',
 'Nedbrytarna återför alltså näringsämnen till jorden, så att nya växter kan använda dem. Det kallas naturens kretslopp. Utan nedbrytare skulle näringen bli kvar i döda växter och djur, och till slut skulle det inte finnas något kvar för nya växter att leva av.'],
 [ch('q1', 'detail', 'Vad gör en asätare?', ['Äter döda djur som den inte själv har dödat', 'Äter bara växter', 'Gräver ner bajs i marken', 'Gör humus av löv'],
     'Korpar, örnar och rävar är asätare, som äter av döda djur som de inte själva har dödat.', '{腐肉食|ふにくしょく}の{動物|どうぶつ}は、{自分|じぶん}で{殺|ころ}したのではない{死|し}んだ{動物|どうぶつ}を{食|た}べます。'),
  tf('q2', 'detail', 'Nedbrytningen går snabbast när det är kallt och torrt.', False,
     'Nedbrytningen går snabbt när det är varmt och fuktigt och långsamt när det är kallt och torrt.', '{分解|ぶんかい}は{暖|あたた}かく{湿|しめ}っていると{速|はや}く、{寒|さむ}く{乾|かわ}いていると{遅|おそ}く{進|すす}みます。'),
  ch('q3', 'usage', 'Vilket ord passar? ”Svamparna … näringen till jorden.”', ['återför', 'äter', 'dödar', 'gräver'],
     'Nedbrytarna återför alltså näringsämnen till jorden, så att nya växter kan använda dem.', '{分解者|ぶんかいしゃ}は{栄養素|えいようそ}を{土|つち}に{戻|もど}します。これを「återföra」と{言|い}います。'),
  ch('q4', 'detail', 'Vad är humus?', ['Den mörka delen av jorden', 'En sorts svamp', 'Spillning från kor', 'Ett dött djur'],
     'Av löv, rötter och döda djur blir till slut humus, den mörka delen av jorden.', '{落|お}ち{葉|ば}や{根|ね}、{死|し}んだ{動物|どうぶつ}から、{最後|さいご}に{土|つち}の{黒|くろ}っぽい{部分|ぶぶん}である{腐植|ふしょく}ができます。'),
  tf('q5', 'inference', 'Utan nedbrytare skulle nya växter få svårt att växa.', True,
     'Utan nedbrytare skulle näringen bli kvar i döda växter och djur, och till slut skulle det inte finnas något kvar för nya växter att leva av.', '{分解者|ぶんかいしゃ}がいなければ、{栄養|えいよう}は{死|し}んだ{生|い}き{物|もの}の{中|なか}に{残|のこ}ったままになり、{新|あたら}しい{植物|しょくぶつ}が{育|そだ}ちにくくなります。')])
conv = ('Ni pratar om döden och nedbrytningen i naturen.',
 ['Har du sett ett dött djur i naturen? Vad hände med det?', 'Gör du kompost hemma eller på jobbet?',
  'Vilka djur tycker du gör mest nytta i naturen?', 'Hur kan vi människor få fler saker att gå i kretslopp?'])
fd(213, 'nedbrytarnas-roll-i-kretsloppet', 'Nedbrytarnas roll i kretsloppet', '{循環|じゅんかん}の{中|なか}の{分解者|ぶんかいしゃ}の{役割|やくわり}',
   'Lär dig förklara vad som händer med döda växter och djur i naturen och hur olika arter hjälper till att föra näringen tillbaka till jorden.',
   '{自然|しぜん}の{中|なか}で{死|し}んだ{植物|しょくぶつ}や{動物|どうぶつ}がどうなるか、そしていろいろな{種|しゅ}が{栄養|えいよう}を{土|つち}に{戻|もど}すのをどう{助|たす}けているかを{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['biologi', 'ekologi'])
