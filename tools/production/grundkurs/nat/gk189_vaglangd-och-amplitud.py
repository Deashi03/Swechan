import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from gk import *
fix('s.amplitud.1', examples=[
    {'sv': 'Ett starkt ljud har stor amplitud.', 'ja': '{大|おお}きな{音|おと}は{振幅|しんぷく}が{大|おお}きいです。'},
    {'sv': 'När musiken blir tystare, blir ljudets amplitud mindre.', 'ja': '{音楽|おんがく}が{静|しず}かになると、{音|おと}の{振幅|しんぷく}は{小|ちい}さくなります。'}])
fix('s.skvalpa.1',
    defSv='Om vatten: röra sig i små vågor och ge ett mjukt ljud, till exempel mot en båt eller i ett badkar.',
    defJa='{水|みず}が{小|ちい}さく{波立|なみだ}って、ボートに{当|あ}たったり{浴槽|よくそう}の{中|なか}で{揺|ゆ}れたりして、やわらかい{音|おと}を{立|た}てる。',
    examples=[{'sv': 'Vattnet skvalpade mot båten hela natten.', 'ja': '{一晩中|ひとばんじゅう}、{水|みず}がボートに{当|あ}たってちゃぷちゃぷ{音|おと}を{立|た}てていました。'},
              {'sv': 'Vattnet skvalpar i badkaret när barnet leker.', 'ja': '{子|こ}どもが{遊|あそ}ぶと、{浴槽|よくそう}の{水|みず}がちゃぷちゃぷ{揺|ゆ}れます。'}],
    explanation={'sv': 'Skvalpa beskriver både rörelsen och ljudet när vatten rör sig lite, till exempel mot stranden, mot en båt eller i ett badkar. Ordet låter lite som ljudet självt.',
                 'ja': '「skvalpa」は、{岸|きし}やボート、{浴槽|よくそう}などで{水|みず}が{少|すこ}し{動|うご}くときの、{動|うご}きと{音|おと}の{両方|りょうほう}を{表|あらわ}します。{言葉|ことば}そのものが、その{音|おと}に{少|すこ}し{似|に}ています。'})
fix('s.guppa.1', examples=[
    {'sv': 'Ankan guppar på vågorna men flyttar sig nästan inte.', 'ja': 'アヒルは{波|なみ}の{上|うえ}でぷかぷか{上下|じょうげ}しますが、ほとんど{移動|いどう}しません。'},
    {'sv': 'Den lilla båten guppade vid stranden.', 'ja': '{小|ちい}さなボートが、{岸|きし}のそばでぷかぷか{揺|ゆ}れていました。'}])
reading = ('Vågor i skärgården', [
 'Kenji och hans dotter Saki åker båt ut i skärgården. I hamnen är vattnet nästan stilla. Det blåser bara lite, och på vattenytan syns små krusningar. Vattnet skvalpar mot båtarna.',
 'Saki kastar en boll i vattnet. Bollen guppar upp och ner på vågorna men flyttar sig nästan inte. – Vågen går framåt, men vattnet går mest upp och ner, säger Kenji. En våg där delarna rör sig upp och ner medan vågen går framåt kallas i fysiken för en transversell våg, och vattenvågor liknar den. Ljud är i stället en longitudinell våg.',
 'När båten kommer ut från hamnen, blir vågorna högre. Båten lyfter på varje vågtopp och sjunker ner i varje vågdal. Avståndet från en vågtopp till nästa är våglängden, och hur högt vågen går från mittläget är amplituden.',
 'Ute vid det öppna havet kommer långa, jämna vågor. De kan komma från en hård vind långt borta. Vid klipporna slår vågorna sönder och blir vita av skum.',
 '– Kan vågorna bli ännu större? frågar Saki. – Ja, när det blåser mycket hårt kan de bli flera meter höga, säger Kenji. Men i dag är amplituden liten, så vi kan åka lugnt.'],
 [ch('q1', 'detail', 'Vad händer med bollen som Saki kastar i vattnet?', ['Den guppar upp och ner men flyttar sig nästan inte', 'Den följer med vågen långt bort', 'Den sjunker', 'Den hamnar på klipporna'],
     'Bollen guppar upp och ner på vågorna men flyttar sig nästan inte.', 'ボールは{波|なみ}の{上|うえ}で{上下|じょうげ}しますが、ほとんど{移動|いどう}しません。'),
  ch('q2', 'detail', 'Vad är våglängden?', ['Avståndet från en vågtopp till nästa', 'Hur högt vågen går från mittläget', 'Hur snabbt båten åker', 'Hur länge det blåser'],
     'Avståndet från en vågtopp till nästa är våglängden, och hur högt vågen går från mittläget är amplituden.', '{波|なみ}の{山|やま}から{次|つぎ}の{山|やま}までの{距離|きょり}が{波長|はちょう}です。'),
  tf('q3', 'inference', 'Vattnet i hamnen är lugnare än utanför hamnen.', True,
     'När båten kommer ut från hamnen, blir vågorna högre.', '{港|みなと}を{出|で}ると{波|なみ}が{高|たか}くなるので、{港|みなと}の{中|なか}のほうが{穏|おだ}やかです。'),
  ch('q4', 'usage', 'Vilket ord passar? ”Det blåser lite, och på sjön syns små …”', ['krusningar', 'vågdalar', 'amplituder', 'våglängder'],
     'Det blåser bara lite, och på vattenytan syns små krusningar.', '{弱|よわ}い{風|かぜ}で{水面|すいめん}にできる{小|ちい}さな{波|なみ}は「krusningar（さざ{波|なみ}）」です。'),
  tf('q5', 'inference', 'I dag är vågorna mycket höga vid det öppna havet.', False,
     'Men i dag är amplituden liten, så vi kan åka lugnt.', '{今日|きょう}は{振幅|しんぷく}が{小|ちい}さいので、{波|なみ}は{高|たか}くありません。')])
conv = ('Ni pratar om vatten, vågor och båtar.',
 ['Har du åkt båt när det var höga vågor? Hur kändes det?', 'Vilket ljud tycker du om: vatten som skvalpar, regn eller vind?',
  'Varför tror du att vattnet går mest upp och ner, fast vågen går framåt?', 'Var i ditt land kan man se stora vågor från havet?'])
facts = [
 {'text': 'Våglängden är avståndet mellan två vågtoppar, och amplituden är största utslaget från jämviktsläget. I en transversell våg rör sig delarna vinkelrätt mot vågens riktning, i en longitudinell våg längs med den.', 'source': 'Nationalencyklopedin, uppslaget ”våg (fysik)”', 'checked': '2026-12-02', 'recheck': 'aldrig'},
 ('Ett flytande föremål på vattenvågor rör sig främst upp och ner (i små cirklar) och följer inte med vågen framåt. Ljud i luft är en longitudinell våg.', 'Nationalencyklopedin, uppslagen ”vattenvågor” och ”ljud”', 'aldrig'),
]
gk(189, 'vaglangd-och-amplitud', 'Våglängd och amplitud', '{波長|はちょう}と{振幅|しんぷく}',
   'Lär dig beskriva en vågs delar, skillnaden mellan olika sorters vågor och hur vatten rör sig när en våg passerar.',
   '{波|なみ}の{各部分|かくぶぶん}の{名前|なまえ}、{波|なみ}の{種類|しゅるい}の{違|ちが}い、そして{波|なみ}が{通|とお}るときに{水|みず}がどう{動|うご}くかを{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['fysik', 'vågor'], factSources=facts)
