import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v3 import *

reading = ('Stopp i badrummet', [
 'En söndag kväll märker Kenji att vattnet inte rinner ner i duschen. Det står fem centimeter smutsvatten på golvet. Golvbrunnen är full av hår, och det är stopp.',
 'Han ringer sin vän Johan, som är rörmokare. – Först kan du rensa golvbrunnen själv, säger Johan. Ta upp locket och dra ut håret. Det brukar räcka.',
 'Medan Kenji pratar ser han att det droppar från blandaren vid handfatet. Den läcker. – Och nu har jag tappat en ring i handfatet också, suckar han. – Den sitter säkert i vattenlåset, säger Johan. Sätt i proppen först, så att inget mer försvinner.',
 'Johan kommer över efter en timme. – Innan jag tar bort vattenlåset ska vi stänga av vattnet, säger han. Vet du var huvudkranen sitter? Kenji vet inte. De hittar den till slut i ett skåp i hallen.',
 'Johan tar bort den böjda delen av röret under handfatet, och där ligger ringen. Sedan byter han en liten del i blandaren. Han öppnar huvudkranen igen och vrider på vattenkranen. Kallvattnet rinner som det ska, och inget droppar längre.',
 ], [
  ch('q1', 'detail', 'Varför rinner vattnet inte ner i duschen?', ['Golvbrunnen är full av hår.', 'Huvudkranen är avstängd.', 'Blandaren läcker.', 'Ringen sitter i golvbrunnen.'],
     'Golvbrunnen är full av hår, och det är stopp.', '{排水口|はいすいこう}が{髪|かみ}の{毛|け}でいっぱいで、つまっています。'),
  tf('q2', 'detail', 'Johan tycker att Kenji ska ringa en rörmokare direkt.', False,
     '– Först kan du rensa golvbrunnen själv, säger Johan.', 'ヨハンは、まず{自分|じぶん}で{排水口|はいすいこう}を{掃除|そうじ}できると{言|い}います。'),
  ch('q3', 'usage', 'Varför ska Kenji sätta i proppen?', ['Så att inget mer försvinner ner i röret.', 'Så att vattnet blir varmt.', 'Så att det inte luktar.', 'Så att blandaren slutar droppa.'],
     'Sätt i proppen först, så att inget mer försvinner.', '{栓|せん}をすれば、それ{以上|いじょう}{何|なに}も{流|なが}れていきません。'),
  ch('q4', 'detail', 'Var sitter huvudkranen?', ['I ett skåp i hallen', 'Under handfatet', 'I köket', 'I källaren'],
     'De hittar den till slut i ett skåp i hallen.', '{元栓|もとせん}は{玄関|げんかん}の{戸棚|とだな}の{中|なか}にありました。'),
  tf('q5', 'inference', 'Efter Johans hjälp läcker blandaren inte längre.', True,
     'Kallvattnet rinner som det ska, och inget droppar längre.', 'ヨハンが{部品|ぶひん}を{交換|こうかん}したので、もう{水|みず}は{漏|も}れていません。'),
 ])
conv = ('Ni pratar om problem med vatten och avlopp hemma.',
 ['Har du haft stopp i avloppet någon gång? Vad gjorde du?', 'Vet du var huvudkranen sitter där du bor?', 'Lagar du små saker hemma själv, eller ringer du någon?', 'Hur ser badrummen ut i Japan och i Sverige? Har de golvbrunn?'])
v3(237, 'avlopp-och-vattenkranar', 'Avlopp och vattenkranar', '{排水|はいすい}と{蛇口|じゃぐち}',
   'Lär dig berätta om vanliga problem med vatten och avlopp hemma och förstå hur man gör när det är stopp eller läcker.',
   '{家|いえ}の{水|みず}まわりや{排水|はいすい}のよくある{問題|もんだい}について{話|はな}し、つまったり{漏|も}れたりしたときの{対処|たいしょ}を{理解|りかい}できるようになります。',
   'B1', reading, conv, tags=['vardag', 'boende', 'badrum'])
