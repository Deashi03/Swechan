import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v3 import *
fix('s.sele.2', defSv='Remmar runt midjan och benen som man sätter fast ett rep i när man klättrar eller arbetar högt upp.')
fix('s.rep.1', examples=[{'sv': 'Repet sitter fast högst upp på väggen.', 'ja': 'ロープは{壁|かべ}のいちばん{上|うえ}に{固定|こてい}されています。'}])
fix('s.karbinhake.1', defSv='En ring av metall med en öppning som går igen av sig själv. Man använder den för att snabbt sätta fast ett rep.')
reading = ('En regnig dag i klätterhallen', [
 'Det regnar i Göteborg, så Yuki och Anna går till en klätterhall. Där har de bokat en introduktion för nybörjare. Instruktören Ingrid visar dem runt. Klätterväggarna är höga och fulla av grepp i olika färger.',
 'Först hyr de klätterskor och selar. Ingrid visar hur man knyter repet i selen med en åttaknut, och hur man låser karbinhaken. Sedan lär de sig att säkra: den som står på golvet håller repet hela tiden och drar in det när klättraren klättrar uppåt.',
 '– Innan ni börjar gör ni alltid en kamratkontroll, säger Ingrid. Titta på varandras sele, knut och karbinhake. Det tar bara en halv minut.',
 'Yuki är lite höjdrädd. Halvvägs upp tittar hon ner, och hjärtat slår snabbt. – Titta på nästa grepp, inte på golvet! ropar Anna. Om du faller håller repet dig. Yuki klättrar vidare och når toppen.',
 'Där uppe ska hon släppa greppen och luta sig bakåt i selen. Det känns konstigt, men Anna firar ner henne lugnt och säkert. – Nästa gång vill jag klättra på riktiga klippor, säger Yuki. – Då behöver du hjälm också, säger Ingrid.'],
 [ch('q1', 'detail', 'Varför går Yuki och Anna till klätterhallen?', ['Det regnar', 'Det är för varmt ute', 'Anna jobbar där', 'De ska se en tävling'],
     'Det regnar i Göteborg, så Yuki och Anna går till en klätterhall.', '{雨|あめ}が{降|ふ}っているので、{屋内|おくない}のクライミングジムに{行|い}きます。'),
  ch('q2', 'detail', 'Vad gör man vid en kamratkontroll?', ['Tittar på varandras sele, knut och karbinhake', 'Klättrar så fort man kan', 'Betalar för skorna', 'Tränar på att falla'],
     'Titta på varandras sele, knut och karbinhake.', 'お{互|たが}いのハーネス、{結|むす}び{目|め}、カラビナを{確認|かくにん}します。'),
  ch('q3', 'detail', 'Vad säger Anna att Yuki ska titta på?', ['Nästa grepp', 'Golvet', 'Ingrid', 'Repet'],
     '– Titta på nästa grepp, inte på golvet! ropar Anna.', '{床|ゆか}ではなく、{次|つぎ}のホールドを{見|み}るように{言|い}います。'),
  tf('q4', 'usage', 'Den som säkrar håller repet hela tiden.', True,
     'Sedan lär de sig att säkra: den som står på golvet håller repet hela tiden och drar in det när klättraren klättrar uppåt.', '「säkra（ビレイする）」とは、{床|ゆか}に{立|た}ってずっとロープを{持|も}ち、{登|のぼ}る{人|ひと}が{落|お}ちないようにすることです。'),
  tf('q5', 'inference', 'Yuki gav upp innan hon kom till toppen.', False,
     'Yuki klättrar vidare och når toppen.', 'ユキはあきらめずに{登|のぼ}り{続|つづ}け、いちばん{上|うえ}まで{着|つ}きます。')])
conv = ('Ni pratar om att klättra och om att våga.',
 ['Har du klättrat i en klätterhall eller ute på klippor?', 'Är du höjdrädd? Vad gör du då?',
  'Varför tror du att kamratkontrollen är viktig?', 'Vilket känns läskigast: att klättra upp, att släppa greppet eller att firas ner?'])
v3(256, 'klattring', 'Klättring', 'クライミング',
   'Lär dig berätta hur det går till att prova klättring för första gången: vilken utrustning man hyr, hur man säkrar varandra och hur man pratar om att vara rädd för höjder.',
   '{初|はじ}めてクライミングを{体験|たいけん}するときの{流|なが}れを{話|はな}せるようになります。{借|か}りる{道具|どうぐ}、お{互|たが}いのビレイの{仕方|しかた}、そして{高|たか}い{所|ところ}が{怖|こわ}いことについての{話|はな}し{方|かた}です。',
   'B1', reading, conv, tags=['äventyr', 'klättring', 'säkerhet'])
