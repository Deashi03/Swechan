import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
fix('s.spottkörtel.1', defSv='Ett litet organ i och runt munnen som gör saliv.',
 defJa='{口|くち}の{中|なか}やまわりにあって、{唾液|だえき}をつくる{小|ちい}さな{器官|きかん}。')
reading = ('Syre och näring till cellerna', [
 'Kroppens celler behöver två saker för att kunna arbeta: syre och näring. Syret får vi när vi andas, och näringen får vi från maten.',
 'När vi andas in, drar mellangärdet ihop sig. Det är en stor platt muskel under lungorna. Den går nedåt, så att lungorna får plats att fyllas med luft. Längst in i lungorna sker gasutbytet. Syre går från luften in i blodet, och koldioxid går ut ur blodet. I blodet binds syret till hemoglobin, ett rött protein i de röda blodkropparna. Hur stor del av hemoglobinet som bär syre kallas syremättnad. Hos en frisk människa är den oftast mellan 95 och 100 procent.',
 'Näringen tar en längre väg. Maten går genom matsmältningskanalen, ett rör som är åtta till nio meter långt hos en vuxen. Matsmältningen börjar redan i munnen. Spottkörtlarna gör ungefär en liter saliv om dagen. Saliven gör maten mjuk, och den innehåller ett enzym som börjar bryta ner stärkelse.',
 'Från magsäcken går maten vidare till tolvfingertarmen, den första delen av tunntarmen. Hit kommer galla från levern. Gallan hjälper till att dela fettet i maten i små bitar. Levern är det största organet i magen, och den rensar också blodet från farliga ämnen.',
 'I resten av tunntarmen tas näringen upp i blodet. På insidan sitter tarmludd, miljontals små utskott som ser ut som fingrar. Tack vare tarmluddet blir tarmens yta mycket stor, och näringen kan tas upp snabbt. Sedan för blodet både syret och näringen vidare till kroppens alla celler.'],
 [ch('q1', 'detail', 'Vad gör mellangärdet när vi andas in?', ['Det drar ihop sig och går nedåt', 'Det gör saliv', 'Det binder syre', 'Det rensar blodet'],
     'När vi andas in, drar mellangärdet ihop sig.', '{息|いき}を{吸|す}うとき、{横隔膜|おうかくまく}は{縮|ちぢ}んで{下|さ}がります。'),
  ch('q2', 'usage', 'Vad betyder syremättnad?', ['Hur stor del av hemoglobinet som bär syre', 'Hur mycket luft lungorna rymmer', 'Hur fort man andas', 'Hur mycket koldioxid man andas ut'],
     'Hur stor del av hemoglobinet som bär syre kallas syremättnad.', '{酸素飽和度|さんそほうわど}は、ヘモグロビンのうち{酸素|さんそ}と{結|むす}びついているものの{割合|わりあい}です。'),
  tf('q3', 'detail', 'Matsmältningen börjar i magsäcken.', False,
     'Matsmältningen börjar redan i munnen.', '{消化|しょうか}は{口|くち}の{中|なか}で{始|はじ}まります。'),
  ch('q4', 'detail', 'Vad gör gallan?', ['Den hjälper till att dela fettet i små bitar', 'Den bryter ner stärkelse', 'Den tar upp näring i blodet', 'Den binder syre'],
     'Gallan hjälper till att dela fettet i maten i små bitar.', '{胆汁|たんじゅう}は、{食|た}べ{物|もの}の{脂肪|しぼう}を{小|ちい}さく{分|わ}けるのを{助|たす}けます。'),
  tf('q5', 'inference', 'Utan tarmludd skulle kroppen ta upp näring långsammare.', True,
     'Tack vare tarmluddet blir tarmens yta mycket stor, och näringen kan tas upp snabbt.', '{腸絨毛|ちょうじゅうもう}があるおかげで{表面積|ひょうめんせき}が{大|おお}きくなり、{栄養|えいよう}をすばやく{吸収|きゅうしゅう}できます。')])
conv = ('Ni pratar om andning, mat och hur kroppen fungerar.',
 ['Har du mätt din syremättnad någon gång? Var och varför?', 'Vilka japanska ord för kroppens delar liknar de svenska, som tolvfingertarm?',
  'Hur andas du när du sjunger eller tränar?', 'Vilken mat tycker du är tung för magen?'])
fd(379, 'andning-och-matsmaltning', 'Andning och matsmältning', '{呼吸|こきゅう}と{消化|しょうか}',
   'Lär dig förklara hur kroppen tar upp syre i lungorna och näring i tarmen, och beskriva vägen som maten tar genom kroppen.',
   '{体|からだ}が{肺|はい}で{酸素|さんそ}を、{腸|ちょう}で{栄養|えいよう}をどのように{取|と}り{込|こ}むかを{説明|せつめい}し、{食|た}べ{物|もの}が{体|からだ}の{中|なか}を{通|とお}る{道|みち}すじを{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['biologi', 'kroppen'])
