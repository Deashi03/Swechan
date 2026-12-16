import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
fix('s.kulvert.1', explanation={
 'sv': 'En kulvert är en gång eller kanal under marken för ledningar. På ett sjukhus kan kulverten vara så stor att personalen går där mellan husen. I fjärrvärmenätet är kulverten oftast bara ett skydd runt rören i marken. Ordet används också om ett stort rör som leder en bäck under en väg.',
 'ja': '「kulvert」は、{配管|はいかん}や{電線|でんせん}を{通|とお}すための{地下|ちか}の{通路|つうろ}や{溝|みぞ}です。{病院|びょういん}では、{職員|しょくいん}が{建物|たてもの}の{間|あいだ}を{歩|ある}けるほど{大|おお}きいこともあります。{地域暖房|ちいきだんぼう}{網|もう}では、たいてい{地中|ちちゅう}の{管|くだ}を{覆|おお}って{守|まも}る{外側|そとがわ}の{部分|ぶぶん}にすぎません。{道路|どうろ}の{下|した}に{小川|おがわ}を{通|とお}す{大|おお}きな{管|くだ}のことも、この{言葉|ことば}で{言|い}います。'})
reading = ('Värme genom rör under gatan', [
 'I Sverige får de flesta lägenheter sin värme från fjärrvärme. Det betyder att man inte värmer huset med en egen panna, utan köper värme som görs någon annanstans i staden. Värmen görs i ett värmeverk, eller i ett kraftvärmeverk som gör både el och värme.',
 'Från värmeverket går värmen ut i fjärrvärmenätet, ett nät av isolerade rör under gatorna. Nätet har alltid två rör bredvid varandra. I framledningen går hetvatten ut till husen. Vattnet kan vara över 100 grader, men det kokar inte, eftersom trycket i rören är högt. När vattnet har gett ifrån sig sin värme går det tillbaka i returledningen för att värmas igen.',
 'Rören ligger ofta i en kulvert, en kanal under marken som skyddar dem. På vissa platser, till exempel på stora sjukhus, kan kulvertarna vara så stora att man kan gå i dem.',
 'Ett hus som ska få fjärrvärme behöver en anslutning till nätet. I källaren eller tvättstugan sitter en fjärrvärmecentral. Där går värmen över från nätets heta vatten till husets eget vatten i elementen och kranarna. Vattnet i nätet kommer alltså aldrig ut i huset. I fjärrvärmecentralen sitter också mätaren som visar hur mycket värme man har använt.',
 'Fjärrvärme hänger ihop med stadens avfallshantering. Många värmeverk eldar med sopor som inte kan återvinnas. Därför är det viktigt att sortera rätt. I många villor finns fyrfackskärl, stora soptunnor med fyra fack, där man sorterar matavfall, papper, plast och annat. Det som inte kan återvinnas kan sedan bli värme i någons lägenhet.'],
 [ch('q1', 'detail', 'Hur många rör har ett fjärrvärmenät bredvid varandra?', ['Två', 'Ett', 'Tre', 'Fyra'],
     'Nätet har alltid två rör bredvid varandra.', '{地域暖房|ちいきだんぼう}{網|もう}には、いつも{二本|にほん}の{管|くだ}が{並|なら}んでいます。'),
  ch('q2', 'usage', 'I vilket rör går det svalare vattnet tillbaka?', ['Returledningen', 'Framledningen', 'Kulverten', 'Anslutningen'],
     'När vattnet har gett ifrån sig sin värme går det tillbaka i returledningen för att värmas igen.', '{冷|さ}めた{水|みず}は{戻|もど}りの{配管|はいかん}を{通|とお}って{戻|もど}ります。'),
  tf('q3', 'inference', 'Hetvattnet i rören kokar inte, trots att det är över 100 grader.', True,
     'Vattnet kan vara över 100 grader, men det kokar inte, eftersom trycket i rören är högt.', '{管|くだ}の{中|なか}の{圧力|あつりょく}が{高|たか}いので、100{度|ど}を{超|こ}えても{沸騰|ふっとう}しません。'),
  tf('q4', 'detail', 'Vattnet från fjärrvärmenätet går direkt ut i husets element.', False,
     'Vattnet i nätet kommer alltså aldrig ut i huset.', '{地域暖房|ちいきだんぼう}{網|もう}の{水|みず}が{家|いえ}の{中|なか}に{入|はい}ることはありません。'),
  ch('q5', 'inference', 'Varför är det viktigt att sortera soporna rätt, enligt texten?', ['Bara det som inte kan återvinnas ska eldas', 'Värmeverket vill ha mer plast', 'Fyrfackskärlen blir annars för tunga', 'Kulverten kan annars gå sönder'],
     'Många värmeverk eldar med sopor som inte kan återvinnas.', '{熱供給|ねつきょうきゅう}プラントでは、リサイクルできないごみを{燃|も}やすからです。')])
conv = ('Ni pratar om hur man värmer bostäder och om sopsortering.',
 ['Hur värms bostaden där du bor?', 'Hur sorterar du dina sopor hemma?',
  'Tycker du att det är bra att elda sopor för att göra värme? Varför eller varför inte?', 'Hur värmer man hus i Japan jämfört med i Sverige?'])
fd(390, 'fjarrvarmenat', 'Fjärrvärmenät', '{地域暖房|ちいきだんぼう}{網|もう}',
   'Lär dig förklara hur fjärrvärme kommer från värmeverket till lägenheten och hur den hänger ihop med sopsorteringen.',
   '{地域暖房|ちいきだんぼう}の{熱|ねつ}が{熱供給|ねつきょうきゅう}プラントからどう{住|す}まいまで{届|とど}くのか、そしてそれがごみの{分別|ぶんべつ}とどうつながっているのかを{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['energi', 'värme', 'infrastruktur'])
