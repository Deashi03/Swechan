import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from vd import *
fix('s.vårdkontakt.1', explanation={
    'sv': 'Vårdkontakt är ett samlande ord för alla sätt man kan ha kontakt med vården: ett besök, ett telefonsamtal, ett videosamtal eller ett meddelande på nätet, till exempel på 1177.se. Ordet används mest i texter från vården och myndigheter, till exempel när det står hur man ska göra vid sin första vårdkontakt.',
    'ja': '「vårdkontakt」は、{受診|じゅしん}・{電話|でんわ}・ビデオ{通話|つうわ}・ネット（たとえば1177.se）でのメッセージなど、{医療機関|いりょうきかん}とのあらゆるやりとりをまとめて{言|い}う{言葉|ことば}です。おもに{医療機関|いりょうきかん}や{役所|やくしょ}の{文章|ぶんしょう}で、たとえば「{最初|さいしょ}にやりとりするときはどうするか」を{説明|せつめい}するときに{使|つか}われます。'})
reading = ('Att boka en läkartid', [
 'Leos pappa Erik har haft ont i knät länge och vill boka tid hos en läkare. Klockan åtta ringer han vårdcentralen.',
 'Det är lång telefonkö. En röst säger: – Tryck 1 för återuppringning. Erik trycker in sitt telefonnummer. – Du blir uppringd i dag mellan tio och elva.',
 'Sjuksköterskan ringer halv elva. – Det är inte bråttom, så du behöver ingen akuttid, säger hon. Första lediga tid är på torsdag om två veckor. Erik får en läkartid, och dagen innan får han ett sms om tiden.',
 'Hon berättar att han också kan boka tid på nätet, på 1177.se. Där kan han också få ett vårdbesök i ett videosamtal. Varje vårdkontakt sparas där, så att läkaren kan läsa om den.',
 'Erik minns förra året. Då väntade Aiko länge på svar efter ett vårdbesök, men ingen ringde tillbaka. Till slut skrev hon till Patientnämnden. Efter det fick hon svar från vården inom en vecka.'],
 [ch('q1', 'detail', 'Varför vill Erik träffa en läkare?', ['Han har ont i knät', 'Han har ont i örat', 'Han har ont i magen', 'Han är förkyld'],
     'Leos pappa Erik har haft ont i knät länge och vill boka tid hos en läkare.', 'エリックは{長|なが}い{間|あいだ}{膝|ひざ}が{痛|いた}いので、{医者|いしゃ}の{予約|よやく}をとりたいのです。'),
  ch('q2', 'detail', 'Vad gör Erik när det är lång telefonkö?', ['Han väljer återuppringning', 'Han lägger på', 'Han åker till vårdcentralen', 'Han skickar ett brev'],
     'Erik trycker in sitt telefonnummer.', 'エリックは{自分|じぶん}の{電話番号|でんわばんごう}を{入力|にゅうりょく}して、{折|お}り{返|かえ}し{電話|でんわ}を{選|えら}びます。'),
  tf('q3', 'detail', 'Erik får en akuttid samma dag.', False,
     'Första lediga tid är på torsdag om två veckor.', 'いちばん{早|はや}い{空|あ}きは2{週間後|しゅうかんご}の{木曜日|もくようび}です。'),
  ch('q4', 'usage', 'Rösten säger: ”Du blir uppringd.” Vad betyder det?', ['Någon ringer till Erik', 'Erik ska ringa till någon', 'Erik får ett brev', 'Erik ska vänta i kön'],
     '– Du blir uppringd i dag mellan tio och elva.', '「bli uppringd」は、{相手|あいて}から{電話|でんわ}がかかってくるという{意味|いみ}です。'),
  tf('q5', 'inference', 'Patientnämnden hjälpte Aiko att få svar.', True,
     'Efter det fick hon svar från vården inom en vecka.', '{患者委員会|かんじゃいいんかい}に{手紙|てがみ}を{書|か}いたあと、1{週間|しゅうかん}{以内|いない}に{医療機関|いりょうきかん}から{返事|へんじ}が{来|き}ました。')])
conv = ('Ni pratar om att boka tid i vården.',
 ['Hur bokar man en läkartid i Japan?', 'Har du varit med om ett vårdbesök i ett videosamtal?', 'Vad gör du när det är lång telefonkö?', 'Vad kan man göra om man inte är nöjd med vården?'])
vd(129, 'ringa-vardcentralen', 'Ringa vårdcentralen för en tid', '{診療所|しんりょうじょ}に{電話|でんわ}して{予約|よやく}する',
   'Lär dig boka en tid i vården på telefon eller på nätet, förstå vad rösten i telefonen säger och veta vart du vänder dig om du inte är nöjd.',
   '{電話|でんわ}やネットで{医療機関|いりょうきかん}の{予約|よやく}をとり、{電話|でんわ}の{音声案内|おんせいあんない}を{理解|りかい}し、{医療|いりょう}に{満足|まんぞく}できないときにどこに{相談|そうだん}すればよいかがわかるようになります。',
   'B1', reading, conv, tags=['hälsa', 'vård', 'vårdbesök'],
   factSources=[('Många vårdcentraler har återuppringning när man ringer, och man kan ofta boka tid och ha videosamtal via 1177.se. Patientnämnden finns i alla regioner och hjälper patienter att få svar från vården.',
                 '1177.se: Boka tid i vården; 1177.se: Patientnämnden', 'årligen')])
