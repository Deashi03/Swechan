import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v4 import *
fix('s.diagnostisera.1', examples=[{'sv': 'Han diagnostiserades med diabetes som barn.', 'ja': '{彼|かれ}は{子|こ}どものころに{糖尿病|とうにょうびょう}と{診断|しんだん}されました。'},
    {'sv': 'Sjukdomen är svår att diagnostisera.', 'ja': 'その{病気|びょうき}は{診断|しんだん}が{難|むずか}しいです。'}])
reading = ('Varför är Lars så trött?', [
 'Lars är 58 år och har varit trött i flera månader. Han är ofta törstig och måste gå på toaletten många gånger på natten. Till slut bokar han en tid på vårdcentralen.',
 'Läkaren Ingrid lyssnar och ställer många frågor. – Trötthet är ett symtom, inte en diagnos, säger hon. Det kan finnas många bakomliggande orsaker. Men när du också är törstig väcker det en misstanke. Jag misstänker att det kan vara diabetes.',
 '– Kan du inte bara ställa diagnos nu? frågar Lars. – Nej, säger Ingrid. Först gör vi en utredning med blodprov. Det är blodproven som kan fastställa om det är diabetes eller inte.',
 'Ingrid förklarar att många sjukdomar har en sjukdomsbild som liknar andra sjukdomars. Ibland passar symtomen inte en enda sjukdom, och då talar läkarna om ett syndrom, alltså en grupp symtom som ofta kommer tillsammans. Därför är det viktigt att diagnostisera noga.',
 'En vecka senare får Lars svaret: han har diabetes typ 2. – Många går länge och är symtomfria, säger Ingrid. Det är bra att vi hittade det nu. Lars får medicin och börjar promenera varje dag.'],
 [ch('q1', 'detail', 'Vilka symtom har Lars?', ['Han är trött och törstig.', 'Han har ont i ryggen.', 'Han hostar mycket.', 'Han har feber.'],
     'Han är ofta törstig och måste gå på toaletten många gånger på natten.', 'ラーシュは{疲|つか}れていて、よくのどが{渇|かわ}き、{夜|よる}に{何度|なんど}もトイレに{行|い}きます。'),
  ch('q2', 'usage', 'Vad menar Ingrid med att trötthet är ett symtom, inte en diagnos?', ['Trötthet säger inte vilken sjukdom man har.', 'Trötthet är inte farligt.', 'Lars är inte trött på riktigt.', 'Trötthet går inte att behandla.'],
     '– Trötthet är ett symtom, inte en diagnos, säger hon.', '{疲|つか}れは{症状|しょうじょう}で、どの{病気|びょうき}かを{示|しめ}す{診断|しんだん}ではない、という{意味|いみ}です。'),
  tf('q3', 'detail', 'Ingrid ställer diagnos direkt vid första besöket.', False,
     'Först gör vi en utredning med blodprov.', 'まず{血液検査|けつえきけんさ}で{詳|くわ}しく{調|しら}べます。すぐには{診断|しんだん}しません。'),
  tf('q4', 'detail', 'Blodproven visar att Lars har diabetes.', True,
     'En vecka senare får Lars svaret: han har diabetes typ 2.', '1{週間後|しゅうかんご}、2{型糖尿病|がたとうにょうびょう}だと{分|わ}かりました。'),
  ch('q5', 'inference', 'Varför säger Ingrid att det är bra att de hittade sjukdomen nu?', ['Man kan ha diabetes länge utan att märka det.', 'Lars ska flytta snart.', 'Medicinen blir dyrare senare.', 'Lars vill börja arbeta igen.'],
     '– Många går länge och är symtomfria, säger Ingrid.', '{症状|しょうじょう}がないまま{長|なが}く{過|す}ごす{人|ひと}が{多|おお}いので、{今|いま}{見|み}つかってよかったのです。')],
)
conv = ('Ni pratar om att gå till läkaren och om skillnaden mellan symtom och diagnos.',
 ['Vad gör du när du har varit trött länge?', 'Varför tror du att det ibland tar lång tid att få en diagnos?',
  'Har du eller någon du känner gått igenom en utredning? Hur var det?', 'Hur går ett läkarbesök till i Japan jämfört med i Sverige?'])
v4(50, 'fran-symtom-till-diagnos', 'Skillnaden mellan symtom och diagnos', '{症状|しょうじょう}と{診断|しんだん}の{違|ちが}い',
   'Lär dig förstå hur en läkare går från symtom till diagnos och prata om misstankar, undersökningar och svar.',
   '{医師|いし}が{症状|しょうじょう}から{診断|しんだん}にたどり{着|つ}く{流|なが}れを{理解|りかい}し、{疑|うたが}い・{検査|けんさ}・{結果|けっか}について{話|はな}せるようになります。',
   'B2', reading, conv, tags=['vardag', 'hälsa', 'vården'],
   factSources=[('Vid diabetes typ 2 kan man vara trött och törstig och behöva kissa ofta, men många har inga symtom länge.', '1177: Diabetes typ 2', 'årligen')])
