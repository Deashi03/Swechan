import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v2 import *

fix('s.överhettad.1', usageNote={'sv': 'Motsatsen är att vara för kall. Värmeslag är en farlig sjukdom som kan komma om kroppen är överhettad för länge.',
                                 'ja': '{反対|はんたい}は{冷|ひ}えすぎていることです。{体|からだ}が{長|なが}い{時間|じかん}{熱|あつ}くなりすぎると、{熱中症|ねっちゅうしょう}という{危険|きけん}な{病気|びょうき}になることがあります。'},
    synonyms=[{'senseId': 's.nedkyld.1', 'relation': 'antonym'}])

reading = ('Hjälp, datorn fryser!', [
 'Maja arbetar som lärare i Lund. En morgon fryser hennes dator mitt i en lektion. Hon startar om den, men efter tio minuter händer samma sak igen. Datorn är också överhettad och brummar högt.',
 'Efter lektionen ringer hon skolans support. – Vi kan felsöka tillsammans, säger Ali, som svarar i telefon. Blir datorn varm när du använder den? – Ja, väldigt varm. – Då kan det vara damm inne i datorn. Du kan blåsa bort det med tryckluft.',
 'Ali frågar också om batteriet. – Batteritiden har blivit mycket kortare, säger Maja. Förut räckte batteriet en hel dag, nu bara två timmar. Dessutom fungerar styrplattan bara ibland, så hon måste använda en mus.',
 'Sedan berättar Maja att hon spillde kaffe på tangentbordet förra veckan. Skärmen är också lite sprucken, sedan hon tappade datorn i januari. – Då är det bäst att du lämnar in datorn, säger Ali.',
 'Datorn är ganska ny, så den har fortfarande garanti. Maja letar fram kvittot och tar med det till butiken. Där byter de batteriet. Men skärmen får Maja betala själv, eftersom garantin inte gäller när man har tappat datorn. De måste beställa en reservdel, så det tar en vecka.',
 '– Du kan låna en begagnad dator av oss så länge, säger mannen i butiken. Den är gammal, men den fungerar.',
 ], [
  ch('q1', 'detail', 'Vad händer med Majas dator mitt i lektionen?', ['Den fryser', 'Den börjar pipa', 'Den blir blöt', 'Den går sönder helt'],
     'En morgon fryser hennes dator mitt i en lektion.', '{授業中|じゅぎょうちゅう}にマヤのパソコンがフリーズします。'),
  ch('q2', 'detail', 'Vad tror Ali att det kan vara när datorn blir så varm?', ['Damm inne i datorn', 'Kaffe på tangentbordet', 'En sprucken skärm', 'Ett gammalt batteri'],
     '– Då kan det vara damm inne i datorn.', 'パソコンの{中|なか}にほこりがたまっているのかもしれない、とアリは{言|い}います。'),
  ch('q3', 'usage', 'Vad menar Maja när hon säger att batteritiden har blivit kortare?', ['Datorn fungerar kortare tid innan hon måste ladda den.', 'Batteriet har blivit mindre.', 'Det tar längre tid att ladda.', 'Datorn startar långsamt.'],
     'Förut räckte batteriet en hel dag, nu bara två timmar.', '{前|まえ}は{一日|いちにち}{持|も}ったバッテリーが、{今|いま}は2{時間|じかん}しか{持|も}ちません。'),
  tf('q4', 'detail', 'Maja har kvar kvittot.', True,
     'Maja letar fram kvittot och tar med det till butiken.', 'マヤはレシートを{探|さが}し{出|だ}して、{店|みせ}に{持|も}って{行|い}きます。'),
  tf('q5', 'inference', 'Garantin betalar den nya skärmen.', False,
     'Men skärmen får Maja betala själv, eftersom garantin inte gäller när man har tappat datorn.', 'パソコンを{落|お}とした{場合|ばあい}は{保証|ほしょう}が{効|き}かないので、{画面|がめん}は{自分|じぶん}で{払|はら}います。'),
 ])
conv = ('Ni pratar om problem med datorer och mobiler och om vad man kan göra.',
 ['Vad gör du först när datorn eller mobilen fryser?', 'Har du någon gång spillt något på en dator eller en mobil? Vad hände?',
  'Har du lämnat in något på garanti? Hur gick det?', 'Skulle du köpa en begagnad dator eller mobil? Varför eller varför inte?'])
v2(7, 'felsoka-hardvara', 'Felsöka hårdvara', 'ハードウェアのトラブルを{調|しら}べる',
   'Lär dig beskriva vanliga fel på en dator, vad du själv kan prova först och hur det går till när du lämnar in en dator på garanti.',
   'パソコンのよくあるトラブルを{説明|せつめい}し、まず{自分|じぶん}で{試|ため}せることや、{保証|ほしょう}でパソコンを{修理|しゅうり}に{出|だ}すときの{流|なが}れがわかるようになります。',
   'B1', reading, conv, tags=['datorer', 'teknik', 'hårdvara'],
   factSources=[('Damm inne i en dator kan göra att den blir för varm.', 'Nationalencyklopedin, uppslaget ”dator”', 'aldrig'),
                ('En garanti gäller oftast inte skador som köparen själv har orsakat, till exempel när man har tappat varan.', 'Hallå konsument (Konsumentverket), ”Garanti”', 'årligen')])
