import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
fix('s.nedbrytare.1', explanation={
 'sv': 'Nedbrytare är organismer som lever av döda växter och djur, till exempel svampar, bakterier och daggmaskar. De bryter ner det döda materialet till små delar och till slut till mörk jord och näring. Utan nedbrytare skulle näringen aldrig komma tillbaka till jorden.',
 'ja': '「nedbrytare（{分解者|ぶんかいしゃ}）」は、{死|し}んだ{植物|しょくぶつ}や{動物|どうぶつ}を{食|た}べて{生|い}きる{生物|せいぶつ}で、きのこ、{細菌|さいきん}、ミミズなどがいます。{死|し}んだものを{細|こま}かくし、{最後|さいご}には{黒|くろ}っぽい{土|つち}や{養分|ようぶん}にします。{分解者|ぶんかいしゃ}がいなければ、{養分|ようぶん}が{土|つち}に{戻|もど}ることはありません。'})
fix('s.förna.1', explanation={
 'sv': 'Förna är det översta lagret på marken i en skog: löv, barr, små grenar och andra döda delar av växter som har fallit ner men ännu inte har brutits ner. Med tiden äter maskar, svampar och bakterier upp förnan, och den blir till mörk, näringsrik jord. Ordet används mest i biologi och skogsbruk.',
 'ja': '「förna」は、{森|もり}の{地面|じめん}のいちばん{上|うえ}にある{層|そう}で、{落|お}ちてきたけれどまだ{分解|ぶんかい}されていない{葉|は}・{針葉|しんよう}・{小枝|こえだ}などのことです。やがてミミズやきのこ、{細菌|さいきん}がこれを{分解|ぶんかい}して、{養分|ようぶん}の{多|おお}い{黒|くろ}っぽい{土|つち}になります。おもに{生物学|せいぶつがく}や{林業|りんぎょう}で{使|つか}う{言葉|ことば}です。'})
reading = ('Allt som dör blir ny näring', [
 'En näringskedja kan delas upp i steg. Varje steg kallas en näringsnivå. Producenterna är på den första nivån, växtätarna på den andra och de djur som äter växtätare på den tredje. Ett djur kan också höra till flera nivåer. Björnen är en allätare: den äter både bär och kött.',
 'På varje näringsnivå försvinner en stor del av energin. Därför är biomassan oftast störst hos producenterna. Allt gräs på en äng väger mycket mer än alla harar som äter det, och hararna väger mer än rävarna.',
 'Men vad händer med allt som dör? Här kommer nedbrytarna in. Det är små organismer som lever av döda växter och djur. De bryter ner det döda till mycket små delar, så att näringen kommer tillbaka till jorden och kan tas upp av nya växter.',
 'I skogen ligger det ett lager av döda löv, barr och små grenar på marken. Det kallas förna. Daggmaskar drar ner löv i jorden och äter dem. Under stenar och i fuktiga högar av löv lever gråsuggor, som också äter döda växter.',
 'De viktigaste nedbrytarna kan man ofta inte se. Det är mikroorganismer, till exempel bakterier, och svampar. En svamp består mest av ett mycel, tunna trådar som växer i jorden eller inne i trä. Det vi plockar i skogen är bara en liten del av svampen. Utan nedbrytare skulle skogen snart vara full av döda löv och träd.'],
 [ch('q1', 'detail', 'Varför kallas björnen en allätare?', ['Den äter både bär och kött', 'Den äter bara kött', 'Den äter döda löv', 'Den gör sin egen mat'],
     'Björnen är en allätare: den äter både bär och kött.', 'クマはベリーも{肉|にく}も{食|た}べるので、{雑食動物|ざっしょくどうぶつ}です。'),
  tf('q2', 'detail', 'Rävarna på en äng väger mer än gräset.', False,
     'Allt gräs på en äng väger mycket mer än alla harar som äter det, och hararna väger mer än rävarna.', '{草原|そうげん}の{草|くさ}はノウサギよりずっと{重|おも}く、ノウサギはキツネより{重|おも}いです。'),
  ch('q3', 'usage', 'Vad kallas lagret av döda löv och barr på marken i skogen?', ['Förna', 'Mycel', 'Biomassa', 'Näringsnivå'],
     'Det kallas förna.', '{森|もり}の{地面|じめん}に{積|つ}もった{落|お}ち{葉|ば}や{針葉|しんよう}の{層|そう}を「förna」と{言|い}います。'),
  ch('q4', 'inference', 'Vad skulle hända om det inte fanns några nedbrytare?', ['Döda löv och träd skulle samlas i skogen', 'Det skulle bli fler björnar', 'Gräset skulle växa snabbare', 'Svamparna skulle bli större'],
     'Utan nedbrytare skulle skogen snart vara full av döda löv och träd.', '{分解者|ぶんかいしゃ}がいなければ、{森|もり}はすぐに{枯|か}れ{葉|は}や{枯|か}れ{木|き}でいっぱいになるでしょう。'),
  tf('q5', 'inference', 'Det mesta av en svamp syns inte ovanför marken.', True,
     'Det vi plockar i skogen är bara en liten del av svampen.', '{森|もり}で{採|と}るきのこは、{菌類|きんるい}のほんの{一部|いちぶ}にすぎません。')])
conv = ('Ni pratar om vad som händer med det som dör i naturen.',
 ['Har du en kompost hemma eller har du sett en? Vad händer där?', 'Vilka djur hittar man under en sten i trädgården?',
  'Plockar du svamp? Var och vilka sorter?', 'Är människan en allätare? Hur äter du själv?'])
fd(93, 'nedbrytare', 'Nedbrytare', '{分解者|ぶんかいしゃ}',
   'Lär dig förklara hur energin minskar för varje steg i en näringskedja och hur svampar, maskar och bakterier gör döda växter och djur till ny näring.',
   '{食物連鎖|しょくもつれんさ}の{段階|だんかい}ごとにエネルギーがどう{減|へ}るか、そしてきのこやミミズ、{細菌|さいきん}が{死|し}んだ{植物|しょくぶつ}や{動物|どうぶつ}をどのように{新|あたら}しい{養分|ようぶん}に{変|か}えるかを{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['biologi', 'ekologi'])
