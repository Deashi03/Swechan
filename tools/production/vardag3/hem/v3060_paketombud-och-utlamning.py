import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v3 import *
fix('s.utlämningsställe.1', explanation={'sv': 'Ett utlämningsställe är den plats där man hämtar sitt paket, till exempel en mataffär eller ett paketskåp. När man handlar på nätet kan man ofta välja utlämningsställe.',
    'ja': '「utlämningsställe」は、スーパーや{宅配|たくはい}ロッカーなど、{荷物|にもつ}を{受|う}け{取|と}る{場所|ばしょ}です。ネットで{買|か}うとき、よく{選|えら}べます。'})
reading = ('Hämta ett paket', [
 'Aikos mamma har skickat ett paket från Japan. Aiko får ett sms: paketet finns på hennes paketombud. Ombudet är mataffären nära stationen.',
 'Man kan ofta välja utlämningsställe själv. Ibland kommer paket till ett paketskåp i stället. Då får man en hämtningskod, och luckan öppnar sig när man skriver koden.',
 'Aiko går för att hämta ut paketet. Utlämningen sker i kassan. – Kan jag få se din legitimation? frågar personalen. Aiko visar sitt id-kort.',
 'Nästa vecka kommer ett paket till, men Aiko är bortrest. Paketet måste hämtas av henne personligen eller av någon med fullmakt.',
 'Aiko skriver en fullmakt till Erik, och han hämtar paketet åt henne. Det var tur, för man har bara några dagar på sig. Om ingen hämtar paketet i tid skickas det tillbaka till den som skickade det.'],
 [ch('q1', 'detail', 'Var är Aikos paketombud?', ['I mataffären nära stationen', 'På ett postkontor', 'I ett paketskåp', 'Hemma hos grannen'],
     'Ombudet är mataffären nära stationen.', 'アイコの{荷物|にもつ}の{受|う}け{取|と}り{窓口|まどぐち}は、{駅|えき}の{近|ちか}くのスーパーです。'),
  ch('q2', 'detail', 'Vad behöver man för att öppna ett paketskåp?', ['En hämtningskod', 'En legitimation', 'En fullmakt', 'Ett kvitto'],
     'Då får man en hämtningskod, och luckan öppnar sig när man skriver koden.', '{宅配|たくはい}ロッカーを{開|あ}けるには{受取|うけとり}コードが{必要|ひつよう}です。'),
  ch('q3', 'usage', 'Vad betyder det att paketet måste hämtas av Aiko personligen?', ['Hon måste själv komma och hämta det.', 'Hon måste ringa ombudet.', 'Vem som helst får hämta det.', 'Paketet kommer hem till henne.'],
     'Paketet måste hämtas av henne personligen eller av någon med fullmakt.', '「personligen」は、ほかの{人|ひと}ではなく{本人|ほんにん}が{自分|じぶん}で{取|と}りに{行|い}くという{意味|いみ}です。'),
  tf('q4', 'detail', 'Erik kan hämta paketet utan fullmakt.', False,
     'Aiko skriver en fullmakt till Erik, och han hämtar paketet åt henne.', 'エリックはアイコの{委任状|いにんじょう}を{持|も}って{荷物|にもつ}を{受|う}け{取|と}ります。{委任状|いにんじょう}が{必要|ひつよう}です。'),
  tf('q5', 'inference', 'Paketet hade skickats tillbaka om ingen hade hämtat det i tid.', True,
     'Om ingen hämtar paketet i tid skickas det tillbaka till den som skickade det.', '{期限|きげん}までに{受|う}け{取|と}らないと、{荷物|にもつ}は{差出人|さしだしにん}に{送|おく}り{返|かえ}されます。')])
conv = ('Ni pratar om att hämta paket: paketombud, paketskåp, legitimation och vad man gör om man inte kan hämta själv.',
 ['Var ligger ditt närmaste paketombud?', 'Hämtar du hellre i ett paketskåp eller hos ett ombud?', 'Vilken legitimation har du med dig?', 'Hur hämtar man paket i Japan, till exempel på ett konbini?'])
v3(60, 'paketombud-och-utlamning', 'Paketombud och utlämning', '{荷物|にもつ}の{受|う}け{取|と}り',
   'Lär dig hämta ut ett paket hos ett ombud eller i ett paketskåp, visa vem du är och låta någon annan hämta åt dig.',
   '{取次店|とりつぎてん}や{宅配|たくはい}ロッカーで{荷物|にもつ}を{受|う}け{取|と}る{方法|ほうほう}、{本人|ほんにん}{確認|かくにん}の{仕方|しかた}、ほかの{人|ひと}に{代|か}わりに{受|う}け{取|と}ってもらう{方法|ほうほう}を{学|まな}びます。',
   'B1', reading, conv, tags=['post'],
   factSources=[{'text': 'Ett paket som ingen hämtar hos ombudet skickas tillbaka till avsändaren.', 'source': 'PostNord, PostNord Service Point (postnord.se)', 'checked': '2026-12-02', 'recheck': 'årligen'}])
