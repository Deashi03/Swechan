import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from gk import *
# Etapp 6: orden piga, husbonde, missväxt och nödår lärs ut först i tiomodul 187. Lästexten tar upp undersåte i stället.

reading = ('Bönderna i det medeltida Sverige', [
 'Under medeltiden bodde nästan alla människor i Sverige på landet, och de flesta var bönder. Alla var kungens undersåtar. En del bönder ägde sin egen gård. De kallades skattebönder, eftersom de betalade skatt till kungen. Skatten betalades oftast med smör, spannmål eller järn, inte med pengar.',
 'Andra bönder bodde på jord som någon annan ägde. Det kunde vara en adelsman, kyrkan eller kungen. Sådana bönder kallades landbor. De betalade arrende till godsägaren och måste också göra dagsverken på godset, till exempel när det var mycket arbete på åkrarna.',
 'På ett stort gods arbetade också drängar. En dräng var ofta en ung man som bodde på gården. Han fick mat och en plats att sova i stället för en hög lön.',
 'I många andra länder i Europa var bönderna livegna. De fick inte lämna godset och tillhörde nästan sin herre. I Sverige var bönderna aldrig livegna, och många ägde sin egen jord.',
 'Livet på landet var hårt, och alla i byn hjälptes åt med det stora arbetet. Byns djur gick på allmänningen, och där hämtade man också trä. Ingen enskild person ägde den marken.'],
 [ch('q1', 'detail', 'Hur betalade skattebönderna oftast sin skatt?', ['Med smör, spannmål eller järn', 'Med guld', 'Med pengar', 'Med arbete i staden'],
     'Skatten betalades oftast med smör, spannmål eller järn, inte med pengar.', 'たいていバター、{穀物|こくもつ}、{鉄|てつ}で{納|おさ}めました。'),
  ch('q2', 'usage', 'Vilket ord passar? ”Bonden ägde inte sin gård, utan hyrde den. Han var …”', ['landbo', 'godsägare', 'skattebonde', 'länsherre'],
     'Sådana bönder kallades landbor.', '{他人|たにん}の{土地|とち}に{住|す}む{農民|のうみん}は「landbo（{小作農|こさくのう}）」と{呼|よ}ばれました。'),
  ch('q3', 'detail', 'Vad gjorde landborna på godset, förutom att betala arrende?', ['De gjorde dagsverken', 'De tog emot skatt', 'De köpte godset', 'De bestämde över drängarna'],
     'De betalade arrende till godsägaren och måste också göra dagsverken på godset, till exempel när det var mycket arbete på åkrarna.', '{小作料|こさくりょう}を{払|はら}うだけでなく、{荘園|しょうえん}で{賦役|ふえき}もしなければなりませんでした。'),
  tf('q4', 'detail', 'Bönderna i Sverige var livegna under medeltiden.', False,
     'I Sverige var bönderna aldrig livegna, och många ägde sin egen jord.', 'スウェーデンの{農民|のうみん}は{一度|いちど}も{農奴|のうど}ではありませんでした。'),
  tf('q5', 'inference', 'Allmänningen ägdes av en godsägare.', False,
     'Ingen enskild person ägde den marken.', '{入会地|いりあいち}は{個人|こじん}のものではなく、{村|むら}のみんなで{使|つか}う{土地|とち}でした。')])
conv = ('Ni pratar om livet på landet förr och nu.',
 ['Skulle du hellre vara skattebonde eller landbo? Varför?', 'Hur levde bönderna i ditt hemland förr?',
  'Varför tror du att bönderna i Sverige aldrig blev livegna?', 'Finns det något i dag som liknar en allmänning?'])
gk(181, 'bonder-och-gods', 'Bönder och gods', '{農民|のうみん}と{荘園|しょうえん}',
   'Lär dig hur bönderna levde och arbetade på landet i det medeltida Sverige, vem som ägde jorden och hur det skilde sig från andra länder i Europa.',
   '{中世|ちゅうせい}スウェーデンの{農民|のうみん}が{田舎|いなか}でどのように{暮|く}らし{働|はたら}いていたか、{土地|とち}は{誰|だれ}のものだったか、そしてヨーロッパの{他|ほか}の{国|くに}とどう{違|ちが}っていたかを{学|まな}びます。',
   'B2', reading, conv, tags=['historia', 'medeltiden'],
   factSources=[('I det medeltida Sverige fanns skattebönder, som ägde sin jord och betalade skatt till kronan, och landbor, som brukade jord som ägdes av frälset, kyrkan eller kronan. Skatter och avgifter betalades mest in natura (till exempel smör, spannmål och järn), och landbor gjorde dagsverken.', 'Nationalencyklopedin, artiklarna skattebonde och landbo', 'aldrig'),
                ('Livegenskap var vanlig i stora delar av Europa, men svenska bönder var aldrig livegna.', 'Nationalencyklopedin, artikeln livegenskap', 'aldrig')])
