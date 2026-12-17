import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v2 import *

fix('s.datacenter.1', defSv='En stor byggnad med tusentals servrar, som måste ha el och hållas kall hela dagen och natten.')
fix('s.domän.1', explanation={'sv': 'Ett kafé som heter Solen kan till exempel ha domänen ”solen.se”. Två webbplatser kan aldrig ha samma domän, och man måste registrera den och betala, oftast för ett år i taget. Glömmer man att betala för nästa år kan någon annan ta den. Domänen är bara namnet; webbadressen är hela raden i adressfältet, med domänen och det som står före och efter.',
                              'ja': 'たとえば「Solen」という{名前|なまえ}のカフェは、「solen.se」というドメインを{持|も}つことができます。{二|ふた}つのウェブサイトが{同|おな}じドメインを{持|も}つことはできません。ドメインは{登録|とうろく}して{料金|りょうきん}を{払|はら}う{必要|ひつよう}があり、たいてい1{年|ねん}ごとに{払|はら}います。{次|つぎ}の{年|とし}の{分|ぶん}を{払|はら}い{忘|わす}れると、ほかの{人|ひと}に{取|と}られることがあります。ドメインは{名前|なまえ}の{部分|ぶぶん}だけで、「webbadress（ウェブアドレス）」はドメインとその{前後|ぜんご}を{含|ふく}む、アドレスバーの{一行|いちぎょう}{全体|ぜんたい}です。'})

reading = ('En ansökan som var för stor', [
 'Naoko söker jobb som lärare i Uppsala. Hon ska skicka sin ansökan, sina betyg och några andra papper till skolan med mejl. Men när hon försöker bifoga alla filerna kommer ett meddelande: bilagan är för stor.',
 'Mejlen har en storleksgräns för bilagor. Naokos filer är mer än dubbelt så stora som gränsen, eftersom hon har fotograferat papperen med mobilen.',
 'Hennes dotter Lisa visar hur man gör en zip-fil. Hon markerar alla dokument, högerklickar och väljer att komprimera dem. Zip-filen är mycket mindre än filerna var tillsammans. Lisa säger också att Naoko ska lösenordsskydda zip-filen, eftersom betygen innehåller personuppgifter.',
 'Sedan sparar Naoko en ny version av ansökan med samma namn som den gamla. – Vill du skriva över filen? frågar datorn. Hon klickar ja, och den gamla versionen försvinner.',
 'Några dagar senare svarar skolans rektor: – Vi kunde inte packa upp zip-filen. Kan du ladda upp filerna på vår webbsida i stället? Naoko går in på skolans domän och ser ett litet hänglås vid adressen. Det betyder att sidan är säker. Där kan hon dra och släppa filerna direkt i en ruta.',
 'Lisa berättar att filerna nu ligger på en server, kanske i ett stort datacenter i norra Sverige. – Så långt reser min ansökan! skrattar Naoko.',
 ], [
  ch('q1', 'inference', 'Varför kunde Naoko inte skicka mejlet först?', ['Bilagan var för stor.', 'Hon hade glömt lösenordet.', 'Skolan hade ingen mejladress.', 'Datorn var trasig.'],
     'Men när hon försöker bifoga alla filerna kommer ett meddelande: bilagan är för stor.', '{添付|てんぷ}ファイルが{大|おお}きすぎる、というメッセージが{出|で}ました。'),
  ch('q2', 'detail', 'Vad gör Lisa med dokumenten?', ['Hon gör en zip-fil av dem.', 'Hon raderar dem.', 'Hon skriver ut dem.', 'Hon skickar dem med vanlig post.'],
     'Hennes dotter Lisa visar hur man gör en zip-fil.', '{娘|むすめ}のリサは、ZIPファイルの{作|つく}り{方|かた}を{見|み}せます。'),
  ch('q3', 'usage', 'Vad visar hänglåset vid adressen?', ['Att sidan är säker', 'Att filen är för stor', 'Att sidan är stängd', 'Att man måste betala'],
     'Det betyder att sidan är säker.', '{錠|じょう}のマークは、そのページが{安全|あんぜん}だという{意味|いみ}です。'),
  tf('q4', 'detail', 'Naoko kan hitta den gamla versionen av ansökan efteråt.', False,
     'Hon klickar ja, och den gamla versionen försvinner.', '「はい」をクリックしたので、{古|ふる}いバージョンは{消|き}えてしまいました。'),
  tf('q5', 'inference', 'Rektorn hade problem med Naokos zip-fil.', True,
     '– Vi kunde inte packa upp zip-filen.', '{校長|こうちょう}はZIPファイルを{解凍|かいとう}できませんでした。'),
 ])
conv = ('Ni pratar om att skicka filer och om säkerhet på nätet.',
 ['Hur skickar du stora filer, till exempel många bilder?', 'Har du någon gång skrivit över en viktig fil av misstag?',
  'Tittar du efter hänglåset innan du skriver in personuppgifter på en webbsida?', 'Vilka filer tycker du att man ska lösenordsskydda?'])
v2(123, 'skicka-filer-och-saker-webb', 'Skicka filer och säkra webbsidor', 'ファイルの{送信|そうしん}と{安全|あんぜん}なウェブページ',
   'Lär dig berätta hur du skickar och skyddar stora filer och förstå hur du ser att en webbsida är säker.',
   '{大|おお}きなファイルを{送|おく}ったり{保護|ほご}したりする{方法|ほうほう}を{話|はな}し、ウェブページが{安全|あんぜん}かどうかを{見分|みわ}けられるようになります。',
   'B2', reading, conv, tags=['teknik', 'datorer', 'internet'])
