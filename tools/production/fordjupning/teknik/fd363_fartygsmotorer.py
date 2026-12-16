import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
fix('s.hjälpmotor.1', defSv='En mindre motor på ett fartyg som driver en generator och ger el till allt på fartyget.',
 defJa='{船|ふね}で{発電機|はつでんき}を{回|まわ}して、{船内|せんない}のすべてに{電気|でんき}を{送|おく}る{小|ちい}さめのエンジン。')
fix('s.skrubber.1', explanation={
 'sv': 'En skrubber sprutar vatten genom avgaserna, och svavlet följer med vattnet i stället för att gå ut i luften. Med skrubber får ett fartyg fortsätta att använda billig tjockolja. Men tvättvattnet innehåller farliga ämnen, och därför får det inte släppas ut i vissa hamnar.',
 'ja': 'スクラバーは{排|はい}ガスに{水|みず}を{吹|ふ}きかけ、{硫黄|いおう}を{空気|くうき}ではなく{水|みず}のほうに{移|うつ}します。スクラバーがあれば、{船|ふね}は{安|やす}い{重油|じゅうゆ}を{使|つか}い{続|つづ}けることができます。しかし{洗浄|せんじょう}に{使|つか}った{水|みず}には{有害|ゆうがい}な{物質|ぶっしつ}が{含|ふく}まれているので、それを{流|なが}してはいけない{港|みなと}もあります。'})
reading = ('Fartygets hjärta', [
 'Ett fartyg byggs på ett varv, en plats med stora hallar och kranar där man bygger och lagar fartyg och båtar. När skrovet är klart sjösätter man fartyget, alltså låter det glida ner i vattnet för första gången. Det är en stor dag, och ofta krossar någon en flaska mot skrovet för att önska lycka. Sedan sätter man upp masten, där lampor, flaggor och antenner sitter.',
 'Passagerare och besättning går mellan land och fartyg på en landgång, en bro eller trappa från kajen. Få passagerare ser någonsin den viktigaste delen av fartyget: maskinrummet längst ner, där motorerna står. Där är det varmt och bullrigt, och där arbetar maskinisterna, som tar hand om och lagar maskinerna.',
 'I maskinrummet finns två sorters motorer. Huvudmotorn får fartyget att gå framåt. På ett stort lastfartyg kan den vara flera våningar hög. Hjälpmotorerna är mindre. De driver generatorer som gör el till lampor, pumpar, kök och datorer.',
 'Många stora fartyg har länge använt tjockolja som bränsle. Det är en tjock och billig olja som blir kvar när man har gjort bensin och diesel. Den innehåller mycket svavel, och när den brinner blir luften smutsig. Därför finns det i dag hårda regler i Östersjön och Nordsjön om hur mycket svavel bränslet får innehålla.',
 'Det finns två vägar att följa reglerna. Man kan byta till ett renare och dyrare bränsle. Eller så kan man bygga in en skrubber, en maskin som tvättar avgaserna med vatten, så att svavlet följer med vattnet i stället för att gå ut i luften. Men tvättvattnet innehåller farliga ämnen, och därför får det inte släppas ut i vissa hamnar.'],
 [ch('q1', 'usage', 'Vad betyder det att man sjösätter ett fartyg?', ['Det glider ner i vattnet för första gången', 'Det får en ny motor', 'Det åker till ett varv', 'Det tankar bränsle'],
     'När skrovet är klart sjösätter man fartyget, alltså låter det glida ner i vattnet för första gången.', '「sjösätta」とは、{新|あたら}しい{船|ふね}を{初|はじ}めて{水|みず}に{浮|う}かべることです。'),
  ch('q2', 'detail', 'Var arbetar maskinisterna?', ['I maskinrummet', 'På landgången', 'Uppe i masten', 'På kajen'],
     'Där är det varmt och bullrigt, och där arbetar maskinisterna, som tar hand om och lagar maskinerna.', '{機関士|きかんし}は{機関室|きかんしつ}で{働|はたら}いています。'),
  tf('q3', 'detail', 'Hjälpmotorerna får fartyget att gå framåt.', False,
     'Huvudmotorn får fartyget att gå framåt.', '{船|ふね}を{前|まえ}に{進|すす}めるのは{主機|しゅき}です。{補機|ほき}は{電気|でんき}を{作|つく}ります。'),
  tf('q4', 'inference', 'Tjockolja är ett problem för luften eftersom den innehåller mycket svavel.', True,
     'Den innehåller mycket svavel, och när den brinner blir luften smutsig.', '{重油|じゅうゆ}は{硫黄|いおう}を{多|おお}く{含|ふく}むので、{燃|も}やすと{空気|くうき}が{汚|よご}れます。'),
  ch('q5', 'inference', 'Varför kan ett fartyg med skrubber fortsätta att använda tjockolja?', ['Skrubbern tar bort svavlet ur avgaserna', 'Skrubbern gör oljan billigare', 'Skrubbern ger el till fartyget', 'Skrubbern gör motorn större'],
     'Eller så kan man bygga in en skrubber, en maskin som tvättar avgaserna med vatten, så att svavlet följer med vattnet i stället för att gå ut i luften.', 'スクラバーが{排|はい}ガスから{硫黄|いおう}を{取|と}り{除|のぞ}くので、{重油|じゅうゆ}を{使|つか}い{続|つづ}けられます。')])
conv = ('Ni pratar om fartyg och om miljön till sjöss.',
 ['Har du sett ett stort fartyg från nära håll? Vad tänkte du?', 'Skulle du vilja arbeta i ett maskinrum? Varför eller varför inte?',
  'Vem tycker du ska betala för renare bränsle till fartygen?', 'Vet du om det finns stora varv i Japan i dag?'])
fd(363, 'fartygsmotorer', 'Fartygsmotorer', '{船|ふね}のエンジン',
   'Lär dig förklara hur ett fartyg byggs och drivs, vem som arbetar i maskinrummet och hur fartygen minskar sina utsläpp.',
   '{船|ふね}がどのように{造|つく}られ{動|うご}くのか、{機関室|きかんしつ}で{誰|だれ}が{働|はたら}いているのか、そして{船|ふね}が{排出|はいしゅつ}をどう{減|へ}らしているのかを{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['sjöfart', 'teknik', 'miljö'])
