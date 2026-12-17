import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
reading = ('Medeltidens kyrkor och adelns hus på landet', [
 'De största byggnaderna i det medeltida Sverige var kyrkorna. De skulle vara höga och ljusa, eftersom kyrkan skulle påminna om himlen. Men ett tak av sten är mycket tungt, och därför behövde byggmästarna nya sätt att bära det.',
 'En viktig lösning var kryssvalvet. Två valv möts i taket och bildar ett kryss, och då går trycket från taket ner mot fyra hörn i stället för mot hela väggen. Men trycket går också utåt. Därför byggde man strävpelare på utsidan av kyrkan. De stöder väggen så att den inte faller ut, och tack vare dem kunde väggarna få stora fönster.',
 'I fönstren satt glasmålningar med berättelser ur Bibeln. Högt upp på de stora katedralerna i Frankrike finns rosettfönster, runda fönster med ett mönster som liknar en blomma. I Sveriges små kyrkor på landet var fönstren mindre. Där målade man i stället bilder direkt på väggar och valv. Många kalkmålningar målades över med vit färg efter reformationen, men i dag har man tagit fram många av dem igen.',
 'Inne i kyrkan finns också predikstolen, där prästen står högt upp och talar, så att alla kan höra. Under golvet i en del kyrkor finns en krypta. Där lade man förr döda helgon, biskopar och kungar. Domkyrkan i Lund har en känd krypta från 1100-talet.',
 'Adeln byggde andra sorters hus. En herrgård är ett stort hus på landet, med mycket mark runt omkring. På 1600-talet slapp adelsmän betala skatt för den gård där de själva bodde, och en sådan gård kallades säteri. Därför byggdes många säterier under den tiden. Kungen hade dessutom lustslott, som inte var byggda för att försvara landet, utan för fester och vila på sommaren. Drottningholm utanför Stockholm är ett exempel.'],
 [ch('q1', 'detail', 'Varför byggde man strävpelare på utsidan av kyrkan?', ['För att väggen inte skulle falla ut', 'För att kyrkan skulle se större ut', 'För att det skulle bli varmare inne', 'För att man skulle kunna gå upp på taket'],
     'De stöder väggen så att den inte faller ut, och tack vare dem kunde väggarna få stora fönster.', '{控|ひか}え{壁|かべ}は{壁|かべ}が{外|そと}に{倒|たお}れないように{支|ささ}え、そのおかげで{壁|かべ}に{大|おお}きな{窓|まど}をつけることができました。'),
  tf('q2', 'detail', 'I ett kryssvalv går trycket från taket ner mot fyra hörn.', True,
     'Två valv möts i taket och bildar ett kryss, och då går trycket från taket ner mot fyra hörn i stället för mot hela väggen.', '{交差|こうさ}ヴォールトでは、{天井|てんじょう}の{重|おも}さが{壁|かべ}{全体|ぜんたい}ではなく{四|よっ}つの{角|かど}に{向|む}かいます。'),
  ch('q3', 'usage', 'Vad kallas en gård där en adelsman bodde och inte behövde betala skatt på 1600-talet?', ['Ett säteri', 'Ett lustslott', 'En krypta', 'En predikstol'],
     'På 1600-talet slapp adelsmän betala skatt för den gård där de själva bodde, och en sådan gård kallades säteri.', '1600{年代|ねんだい}、{貴族|きぞく}が{自分|じぶん}で{住|す}む{屋敷|やしき}には{税|ぜい}がかからず、そのような{屋敷|やしき}を「säteri」と{呼|よ}びました。'),
  tf('q4', 'inference', 'Kalkmålningarna i svenska kyrkor har alltid gått att se sedan medeltiden.', False,
     'Många kalkmålningar målades över med vit färg efter reformationen, men i dag har man tagit fram många av dem igen.', '{多|おお}くのしっくい{壁画|へきが}は{宗教改革|しゅうきょうかいかく}の{後|あと}に{白|しろ}く{塗|ぬ}られ、{今|いま}になって{再|ふたた}び{見|み}えるようにされたものです。'),
  ch('q5', 'inference', 'Vad skiljer ett lustslott från andra slott, enligt texten?', ['Det var byggt för fester och vila', 'Det låg alltid i en stad', 'Det var byggt av trä', 'Det hade en krypta'],
     'Kungen hade dessutom lustslott, som inte var byggda för att försvara landet, utan för fester och vila på sommaren.', '{離宮|りきゅう}は{国|くに}を{守|まも}るためではなく、{夏|なつ}の{宴会|えんかい}や{休息|きゅうそく}のために{建|た}てられました。')])
conv = ('Ni pratar om gamla kyrkor och hus som ni har besökt.',
 ['Har du varit i en medeltida kyrka? Vad lade du märke till?', 'Varför tror du att man ville bygga så höga kyrkor?',
  'Finns det något som liknar ett lustslott eller en herrgård i Japan?', 'Skulle du vilja bo i en gammal herrgård? Varför eller varför inte?'])
fd(424, 'kyrkans-rum-och-adelns-hus', 'Kyrkans rum och adelns hus', '{教会|きょうかい}の{空間|くうかん}と{貴族|きぞく}の{屋敷|やしき}',
   'Lär dig förklara hur man byggde de medeltida kyrkorna höga och ljusa, och vad man ser inne i en kyrka. Du kan också beskriva vilka hus adeln och kungen byggde på landet.',
   '{中世|ちゅうせい}の{教会|きょうかい}をどのように{高|たか}く{明|あか}るく{建|た}てたのか、{教会|きょうかい}の{中|なか}に{何|なに}があるのかを{説明|せつめい}できるようになります。また、{貴族|きぞく}や{王|おう}が{田舎|いなか}にどんな{建物|たてもの}を{建|た}てたかも{説明|せつめい}できます。',
   'C1', reading, conv, tags=['historia', 'arkitektur', 'medeltiden'])
