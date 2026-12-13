import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from vd import *
fix('s.himmel.2', defSv='Den plats där många tror att man kommer efter döden.',
    defJa='{多|おお}くの{人|ひと}が、{死|し}んだ{後|あと}に{行|い}くと{信|しん}じているところ。')
reading = ('En dag på stranden', [
 'Det är lördag i juli. När Ida vaknar skiner solen in genom fönstret. Himlen är klar och det finns inte ett enda moln. – Vilket strålande väder! säger hon till sin bror Omar.',
 'De tar bussen till stranden. Där är det redan mycket folk. Några solar på filtar och några badar. Mitt på dagen gassar solen, och Ida tar på sig solglasögon. Omar vill hellre sitta i skuggan under ett träd.',
 'Vid tre går ett stort grått moln för solen, och det blir lite kallt. – Tänk om det blir gråväder nu, säger Omar.',
 'Men efter en halvtimme tittar solen fram igen. En solstråle lyser på vattnet, och snart är det halvklart. Ida och Omar stannar i solskenet till sju.',
 'På kvällen säger Omar: – Hoppas att det blir fint i morgon också. Vädret i Sverige kan ändra sig snabbt. Men Ida har tittat i telefonen: i morgon blir det också en solig dag.'],
 [ch('q1', 'detail', 'Hur var himlen när Ida vaknade?', ['Klar, utan moln', 'Grå och kall', 'Halvklar', 'Mörk'],
     'Himlen är klar och det finns inte ett enda moln.', '{空|そら}は{晴|は}れていて、{雲|くも}がひとつもありませんでした。'),
  ch('q2', 'detail', 'Var ville Omar sitta mitt på dagen?', ['I skuggan under ett träd', 'I solen på en filt', 'I vattnet', 'På bussen'],
     'Omar vill hellre sitta i skuggan under ett träd.', 'オマルは{木|き}の{下|した}の{日陰|ひかげ}に{座|すわ}りたがりました。'),
  ch('q3', 'inference', 'Varför blev det lite kallt vid tre?', ['Ett moln gick för solen', 'Det började regna', 'Solen gick ner', 'De badade'],
     'Vid tre går ett stort grått moln för solen, och det blir lite kallt.', '{大|おお}きな{雲|くも}が{太陽|たいよう}をさえぎったので、{少|すこ}し{寒|さむ}くなりました。'),
  tf('q4', 'detail', 'Solen tittade fram igen efter en halvtimme.', True,
     'Men efter en halvtimme tittar solen fram igen.', '30{分|ぷん}{後|ご}に{太陽|たいよう}がまた{顔|かお}を{出|だ}しました。'),
  ch('q5', 'usage', 'Vad gör man när man solar?', ['Ligger eller sitter i solen', 'Badar i havet', 'Sitter i skuggan', 'Tar på sig en jacka'],
     'Några solar på filtar och några badar.', '「sola」は{日|ひ}なたで{横|よこ}になったり{座|すわ}ったりすることです。{浜辺|はまべ}には、{毛布|もうふ}の{上|うえ}で{日光浴|にっこうよく}をする{人|ひと}もいれば、{泳|およ}ぐ{人|ひと}もいました。')])
conv = ('Ni pratar om soliga dagar och vad ni gör i solen.',
 ['Vad gör du helst när solen skiner?', 'Sitter du hellre i solen eller i skuggan?', 'Hur känner du dig när det är gråväder länge?', 'När använder du solglasögon?'])
vd(10, 'sol-och-solsken', 'Sol och solsken', '{太陽|たいよう}と{日差|ひざ}し',
   'Lär dig att prata om soligt väder, säga hur starkt solen skiner och berätta vad du gör en varm dag ute.',
   '{晴|は}れた{天気|てんき}について{話|はな}し、{太陽|たいよう}がどのくらい{強|つよ}く{照|て}っているかを{言|い}い、{暖|あたた}かい{日|ひ}に{外|そと}で{何|なに}をするかを{話|はな}せるようになります。',
   'A2', reading, conv, tags=['natur', 'väder'])
