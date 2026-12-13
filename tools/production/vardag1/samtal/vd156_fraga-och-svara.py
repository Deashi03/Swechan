import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from vd import *
reading = ('Frågor till morfar', [
 'Ida går i nian. I skolan ska hon ställa frågor till en äldre person om hur livet var förr. Hon väljer sin morfar Lars. Hon skriver ner några frågeord för att komma ihåg: vem, vad, var, när, hur och varför.',
 '– Var bodde du när du var barn? frågar Ida. – På en gård utanför Umeå, svarar Lars. Ida ställer en följdfråga: – Hur var det att bo där? – Kallt på vintern, säger Lars och skrattar. Men vi hade det bra.',
 '– Hade ni inte tv? frågar Ida. – Jo, men den var liten och svartvit, säger Lars. – Var skolan svår? – Nja, inte så svår, men lärarna var stränga. Ida frågar hur många elever det fanns i hans klass. – Ingen aning! säger morfar. Kanske tjugo.',
 'Sedan frågar Ida om livet var bättre förr. – Hur så? säger Lars. Vad tror du själv? – Morfar, det är jag som ska fråga! säger Ida. Du får inte svara med en motfråga. Lars tänker efter. – Det beror på vad man menar med bättre, säger han till slut.',
 'Veckan efter ska alla i klassen berätta vad de har fått veta. Ida är lite nervös, men hon tar ordet först. Hon berättar om gården, kylan och de stränga lärarna. Alla lyssnar, och läraren säger att hon har ställt bra frågor.'],
 [ch('q1', 'detail', 'Var bodde Lars när han var barn?', ['På en gård utanför Umeå', 'I centrala Stockholm', 'I en lägenhet i Umeå', 'Hos sin morfar'],
     '– På en gård utanför Umeå, svarar Lars.', 'ラーシュは{子|こ}どものころ、ウメオ{郊外|こうがい}の{農場|のうじょう}に{住|す}んでいました。'),
  ch('q2', 'usage', 'Varför säger Lars ”jo” och inte ”ja”?', ['Frågan har ordet inte i sig', 'Han är inte säker', 'Han vill inte svara', 'Han tycker inte om tv'],
     '– Hade ni inte tv? frågar Ida. – Jo, men den var liten och svartvit, säger Lars.', '「inte」の{入|はい}った{質問|しつもん}に「ある」と{答|こた}えるので、「jo」を{使|つか}います。'),
  tf('q3', 'detail', 'Lars vet exakt hur många elever det fanns i hans klass.', False,
     '– Ingen aning! säger morfar. Kanske tjugo.', '「ingen aning」と{言|い}っているので、{正確|せいかく}には{覚|おぼ}えていません。'),
  ch('q4', 'usage', 'Vad gör Lars när Ida frågar om livet var bättre förr?', ['Han svarar med en motfråga', 'Han svarar ja direkt', 'Han ställer en följdfråga till läraren', 'Han säger att han inte vill prata'],
     '– Hur så? säger Lars. Vad tror du själv?', 'ラーシュは{答|こた}える{代|か}わりに「どうして？{君|きみ}はどう{思|おも}う？」と{質問|しつもん}で{返|かえ}します。'),
  tf('q5', 'inference', 'Ida väntar inte på att någon annan i klassen ska börja.', True,
     'Ida är lite nervös, men hon tar ordet först.', 'イーダは{緊張|きんちょう}していますが、{自分|じぶん}から{最初|さいしょ}に{話|はな}し{始|はじ}めます。')])
conv = ('Du ska intervjua en vän eller en äldre släkting om hens liv.',
 ['Vilka frågor vill du ställa? Vilka frågeord använder du?', 'Ge ett exempel på en bra följdfråga.',
  'När svarar du nja eller det beror på?', 'Är det svårt för dig att ta ordet i en grupp? Varför?'])
vd(156, 'fraga-och-svara', 'Fråga och svara', '{質問|しつもん}と{答|こた}え',
   'Lär dig ställa frågor och följdfrågor, och svara på olika sätt när du inte vet, inte är säker eller när svaret kan bli olika.',
   '{質問|しつもん}や{追加|ついか}の{質問|しつもん}をし、わからないとき、{自信|じしん}がないとき、{場合|ばあい}によって{答|こた}えが{変|か}わるときに、いろいろな{言|い}い{方|かた}で{答|こた}えられるようになります。',
   'B1', reading, conv, tags=['samtal', 'frågor'])
