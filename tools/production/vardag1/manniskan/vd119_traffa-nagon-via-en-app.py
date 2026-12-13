import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from vd import *
reading = ('Daniel dejtar', [
 'Daniel är singel. Hans kompisar säger att han ska prova en dejtingapp. Han väljer en ny profilbild och börjar swipea.',
 'Daniel bjuder ut Anna efter två veckor i appen. Den första dejten är på ett kafé. Daniel är nervös, men det går bra. De pratar och skrattar i tre timmar.',
 'Anna berättar att hon har varit på en blind date en gång. – Han kom en timme för sent och pratade bara om sig själv, säger hon. Daniel lovar att aldrig komma för sent.',
 'Snart dejtar de varje vecka. På den tredje dejten lagar Daniel middag hemma, med levande ljus på bordet. Efteråt går de genom parken och håller hand.',
 'Daniels mormor skrattar när hon hör om appen. – När jag var ung fick man fråga chans i skolan, säger hon. Din morfar gav mig en lapp i klassrummet. Det var det finaste jag har fått.'],
 [ch('q1', 'detail', 'Hur hittade Daniel Anna?', ['Via en dejtingapp', 'På jobbet', 'I skolan', 'På en blind date'],
     'Daniel bjuder ut Anna efter två veckor i appen.', 'アプリを{使|つか}って2{週間|しゅうかん}{後|ご}に、ダニエルはアンナをデートに{誘|さそ}います。'),
  ch('q2', 'detail', 'Var var den första dejten?', ['På ett kafé', 'På en restaurang', 'I parken', 'Hemma hos Daniel'],
     'Den första dejten är på ett kafé.', '{初|はじ}めてのデートはカフェでした。'),
  tf('q3', 'detail', 'Annas blind date var trevlig.', False,
     '– Han kom en timme för sent och pratade bara om sig själv, säger hon.', '{相手|あいて}は1{時間|じかん}{遅|おく}れて{来|き}て、{自分|じぶん}のことばかり{話|はな}しました。'),
  ch('q4', 'usage', 'Mormor säger att man ”frågade chans” förr. Vad betyder det?', ['Man frågade om den andra ville bli ens pojkvän eller flickvän', 'Man frågade om man fick låna pengar', 'Man spelade ett spel', 'Man frågade läraren om lov'],
     '– När jag var ung fick man fråga chans i skolan, säger hon.', '「fråga chans」は、{恋人|こいびと}になってくれるかどうか{相手|あいて}に{聞|き}く、つまり{告白|こくはく}することです。'),
  tf('q5', 'inference', 'Mormor tycker om att tänka på hur hon och morfar träffades.', True,
     'Det var det finaste jag har fått.', 'おばあさんは、おじいさんからもらったメモを「{今|いま}までにもらった{中|なか}でいちばんすてきなもの」と{言|い}っています。')])
conv = ('Ni pratar om att dejta och träffa någon ny.',
 ['Vad tycker du om dejtingappar?', 'Var skulle du vilja gå på en första dejt?', 'Skulle du vilja gå på en blind date? Varför eller varför inte?', 'Hur träffades människor förr i ditt land?'])
vd(119, 'traffa-nagon-via-en-app', 'Träffa någon via en app', 'アプリで{出会|であ}う',
   'Lär dig prata om att träffa någon ny, från appen och den första dejten till hur man visar att man är intresserad.',
   '{新|あたら}しい{人|ひと}との{出会|であ}いについて、アプリや{初|はじ}めてのデートから、{相手|あいて}に{気持|きも}ちを{伝|つた}える{方法|ほうほう}まで{話|はな}せるようになります。',
   'B1', reading, conv, tags=['kärlek', 'dejting', 'relationer'])
