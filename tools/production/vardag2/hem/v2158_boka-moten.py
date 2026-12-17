import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v2 import *

reading = ('När ska vi ses?', [
 'Johan och hans gamla vänner från gymnasiet vill ses igen. Deras senaste träff var för över ett år sedan. – Kan alla skicka några tidsförslag? skriver Johan i gruppen.',
 'Det är inte lätt att få ihop en tid. Lisa jobbar sent på tisdagar, och Omar har ett viktigt möte på jobbet hela onsdagen. – Torsdag kväll funkar för mig, skriver Elin. – För mig också, svarar Omar.',
 'Till slut bestämmer de sig. De stämmer träff på en restaurang i stan på torsdag klockan sju. Johan bokar in middagen i kalendern i mobilen direkt, så att han inte glömmer den.',
 'På torsdagen sitter de länge vid bordet. De har inte bråttom, så de äter i lugn och ro och pratar om allt som har hänt sedan sist.',
 'Efter middagen går Johan hem till fots. En kvällspromenad är hans bästa sätt att varva ner efter en lång dag. Luften är kall och skön.',
 'Hemma skickar han ett meddelande till gruppen: – Tack för i kväll! Ska vi ses igen till våren?',
 ], [
  ch('q1', 'detail', 'Varför passar inte onsdagen för Omar?', ['Han har ett möte på jobbet.', 'Han jobbar sent.', 'Han är bortrest.', 'Han är sjuk.'],
     'Lisa jobbar sent på tisdagar, och Omar har ett viktigt möte på jobbet hela onsdagen.', 'オマルは{水曜日|すいようび}に{一日中|いちにちじゅう}、{仕事|しごと}で{大事|だいじ}な{会議|かいぎ}があるからです。'),
  tf('q2', 'detail', 'De träffas på en restaurang på torsdag kväll.', True,
     'Till slut bestämmer de sig. De stämmer träff på en restaurang i stan på torsdag klockan sju.', '{木曜日|もくようび}の7{時|じ}に{町|まち}のレストランで{会|あ}う{約束|やくそく}をします。'),
  ch('q3', 'usage', 'Vad betyder det att de äter ”i lugn och ro”?', ['De har inte bråttom.', 'De äter fort.', 'De äter utan att prata.', 'De äter hemma.'],
     'De har inte bråttom, så de äter i lugn och ro och pratar om allt som har hänt sedan sist.', '「i lugn och ro」は{急|いそ}がないでゆっくりするという{意味|いみ}です。'),
  ch('q4', 'inference', 'Varför går Johan hem till fots?', ['Han vill bli lugn efter dagen.', 'Det går ingen buss.', 'Han har ingen cykel.', 'Han vill träffa en vän.'],
     'En kvällspromenad är hans bästa sätt att varva ner efter en lång dag.', '{夜|よる}の{散歩|さんぽ}は、ヨハンが{長|なが}い{一日|いちにち}のあとで{落|お}ち{着|つ}くためのいちばんの{方法|ほうほう}です。'),
  tf('q5', 'inference', 'Johan vill att gruppen ska ses fler gånger.', True,
     'Ska vi ses igen till våren?', 'ヨハンは「{春|はる}にまた{会|あ}おうか」と{書|か}いているので、また{会|あ}いたいと{思|おも}っています。'),
 ])
conv = ('Du och dina vänner försöker hitta en tid att ses.',
 ['Hur brukar du och dina vänner bestämma när ni ska ses?', 'Är det svårt att hitta en tid som passar alla?', 'Använder du en kalender i mobilen?', 'Hur varvar du ner efter en lång dag?'])
v2(158, 'boka-moten', 'Boka möten', '{会|あ}う{約束|やくそく}をする',
   'Lär dig föreslå tider, komma överens om när ni ska ses och berätta hur du tar det lugnt efteråt.',
   '{日時|にちじ}を{提案|ていあん}して、いつ{会|あ}うかを{決|き}め、そのあとどうやってのんびり{過|す}ごすかを{話|はな}せるようになります。',
   'B1', reading, conv, tags=['vardag', 'kalender', 'vänner'])
