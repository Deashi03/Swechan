import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v4 import *
fix('s.morrhår.1', defSv='Långa, styva hår vid munnen på till exempel katter och hundar. Djuret känner saker med dem.',
    defJa='ネコやイヌなどの{口|くち}のまわりにある、{長|なが}くて{硬|かた}い{毛|け}。{動物|どうぶつ}はこれでものを{感|かん}じとる。')

reading = ('Att klara vintern', [
 'Läraren Karin frågar klassen hur däggdjuren klarar den långa, kalla vintern i Sverige. – Däggdjur är varmblodiga, säger hon. De måste hålla kroppstemperaturen uppe, även när det är minus trettio grader ute. Därför har de många olika anpassningar.',
 'En viktig anpassning är pälsen. På hösten får många djur en tjock vinterpäls som isolerar mot kylan. Skogsharen, hermelinen och fjällräven får dessutom vit päls, så att de syns mindre i snön. Fjällräven har också små, runda öron, så att den inte förlorar så mycket värme.',
 'Andra djur sparar på energin. Björnen äter mycket på hösten och får ett tjockt fettlager innan den går i ide. Igelkotten och fladdermössen ligger i vinterdvala: kroppen blir kall och hjärtat slår mycket långsamt.',
 'Många däggdjur är aktiva på natten, och då behöver de andra sinnen än synen. Mullvaden lever under jorden och ser nästan ingenting, men den känner lukter mycket bra. Katter känner med sina morrhår. Den lilla vesslan är så smal att den kan jaga möss i deras gångar under snön.',
 'Fladdermössen använder ekolokalisering: de skickar ut höga ljud och lyssnar på ekot. På så sätt kan de fånga insekter i helt mörker. Till sist berättar Karin om ett problem för djuren. Många djur blir dödade i viltolyckor, särskilt när det är mörkt. Därför finns det viltstängsel längs de stora vägarna.',
 ],
 [
  ch('q1', 'detail', 'Varför får skogsharen och fjällräven vit päls på vintern?', ['Så att de syns mindre i snön', 'Så att de blir varmblodiga', 'Så att de kan gå i ide', 'Så att de hör bättre'],
     'Skogsharen, hermelinen och fjällräven får dessutom vit päls, så att de syns mindre i snön.', '{雪|ゆき}の{中|なか}で{目立|めだ}たないようにするためです。', correct=0),
  ch('q2', 'detail', 'Varför kan vesslan jaga möss i deras gångar under snön?', ['Den är mycket smal', 'Den har vit päls', 'Den ser bra i mörker', 'Den går i ide'],
     'Den lilla vesslan är så smal att den kan jaga möss i deras gångar under snön.', 'イイズナはとても{細|ほそ}いので、{雪|ゆき}の{下|した}のネズミのトンネルの{中|なか}でも{狩|か}りができます。', correct=0),
  ch('q3', 'usage', 'Vad händer med kroppen i vinterdvala?', ['Den blir kall och hjärtat slår långsamt', 'Den blir varmare än vanligt', 'Den får vit päls', 'Den växer snabbare'],
     'Igelkotten och fladdermössen ligger i vinterdvala: kroppen blir kall och hjärtat slår mycket långsamt.', '{体|からだ}が{冷|つめ}たくなり、{心臓|しんぞう}がゆっくり{打|う}ちます。', correct=2),
  tf('q4', 'detail', 'Längs de stora vägarna finns det staket som stoppar vilda djur.', True,
     'Därför finns det viltstängsel längs de stora vägarna.', '{大|おお}きな{道路|どうろ}に{沿|そ}って、{野生動物|やせいどうぶつ}よけの{柵|さく}があります。'),
  tf('q5', 'inference', 'Fladdermössen behöver ljus för att hitta insekter.', False,
     'På så sätt kan de fånga insekter i helt mörker.', '{真|ま}っ{暗|くら}でも{昆虫|こんちゅう}を{捕|つか}まえられます。'),
 ])
conv = ('Ni pratar om hur djur och människor anpassar sig till kyla och mörker.',
 ['Vilken anpassning hos däggdjur tycker du är mest intressant?', 'Hur anpassar du dig själv till den svenska vintern?', 'Skulle du vilja gå i ide på vintern? Varför eller varför inte?', 'Finns det viltstängsel och skyltar om vilda djur längs vägarna där du kommer ifrån?'])
v4(166, 'daggdjurens-anpassningar', 'Däggdjurens anpassningar', '{哺乳類|ほにゅうるい}の{適応|てきおう}',
   'Lär dig hur däggdjur klarar kyla, mörker och brist på mat, till exempel med päls och fett, vinterdvala och särskilt goda sinnen, och hur man skyddar djuren mot trafiken.',
   '{哺乳類|ほにゅうるい}が{寒|さむ}さや{暗|くら}やみ、{食|た}べ{物|もの}の{少|すく}ない{時期|じき}をどう{乗|の}りこえるのかを、{毛|け}や{脂肪|しぼう}、{冬眠|とうみん}、とくにすぐれた{感覚|かんかく}などの{例|れい}から{学|まな}び、{交通|こうつう}から{動物|どうぶつ}を{守|まも}る{方法|ほうほう}についても{知|し}ります。',
   'B2', reading, conv, tags=['natur', 'djur', 'däggdjur'], factSources=[('Däggdjur och fåglar är jämnvarma (varmblodiga) och håller en kroppstemperatur på ungefär 36–40 °C.', 'Nationalencyklopedin, ”jämnvarma djur”', 'aldrig'), ('Skogshare, hermelin och fjällräv får vit vinterpäls. Fjällräven har små, runda öron och mycket tät päls, och den är starkt hotad i Sverige.', 'Naturvårdsverket, ”Fjällräv”; SLU Artdatabanken, ”Fjällräv”', 'aldrig'), ('Igelkott och fladdermöss går i vinterdvala, och kroppstemperaturen kan då sjunka till några få grader. Björnens kroppstemperatur sjunker bara några grader i idet, och därför kallas det ofta vintervila.', 'Nationalencyklopedin, ”dvala”; Naturvårdsverket, ”Fakta om björn”', 'aldrig'), ('Björnen lägger på sig ett tjockt fettlager under hösten.', 'Nationalencyklopedin, ”brunbjörn”', 'aldrig'), ('Fladdermöss och tandvalar använder ekolokalisering med höga ljud, ofta över den gräns där människor kan höra dem.', 'Nationalencyklopedin, ”ekolokalisering”', 'aldrig')])
