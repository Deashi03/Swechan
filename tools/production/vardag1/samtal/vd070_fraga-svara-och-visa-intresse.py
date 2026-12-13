import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from vd import *
fix('s.slingra-sig.1', defSv='Inte ge ett rakt svar, utan prata om annat för att inte behöva svara.')
fix('s.slingra-sig.2', defSv='Om en väg eller en flod: gå åt höger och åt vänster många gånger.',
    defJa='{道|みち}や{川|かわ}などが、{何度|なんど}も{右|みぎ}へ{左|ひだり}へと{曲|ま}がって{続|つづ}く。')
fix('s.svarslös.1', synonyms=[{'senseId': 's.ingen-aning.1', 'relation': 'related'}],
    explanation={'sv': 'Den som blir svarslös hittar inga ord, till exempel när någon ställer en mycket svår eller konstig fråga. Den som inte vet svaret säger: Jag vet inte. Men den som är svarslös vet kanske svaret och hittar ändå inte orden. Det är inte heller samma sak som att slingra sig: man vill svara, men man kan inte.',
                 'ja': '{答|こた}えに{詰|つ}まった{人|ひと}は、たとえばとても{難|むずか}しい{質問|しつもん}や{変|へん}な{質問|しつもん}をされたときに、{言葉|ことば}が{見|み}つかりません。{答|こた}えを{知|し}らない{人|ひと}は「わからない」と{言|い}いますが、{答|こた}えに{詰|つ}まった{人|ひと}は{答|こた}えを{知|し}っていても{言葉|ことば}が{出|で}てこないことがあります。はぐらかすのとも{違|ちが}います。{答|こた}えたいのに、{答|こた}えられないのです。'})
reading = ('Var har Albin varit?', [
 'Albin är 16 år och kommer hem sent en fredag kväll. Hans mamma Eva sitter i köket. – Var har du varit? frågar hon. – Ute, svarar Albin och låtsas att han är trött.',
 'Eva vill ha ett rakt svar, men Albin slingrar sig. Han pratar om bussen, om vädret och om en film som han har sett. Till sist säger Eva: – Jag tänker inte fråga ut dig. Men jag vill veta att du är okej.',
 'Då kommer Albins lillasyster Elsa in i köket. Hon är tio år och har hört allt. – Jag vet var han har varit! Han har träffat en tjej som heter Saki! Eva spetsar öronen. Albin blir helt svarslös.',
 '– Är hon trevlig? frågar Eva. Albin tänker efter en stund. – Hon är fascinerande, säger han. Hon vet allt om stjärnor, och hon spelar piano.',
 '– Varför har du inte berättat något? frågar Eva. – Bra fråga, säger Albin och ler. Förut såg han alltid ointresserad ut när hans mamma frågade om hans liv. Nu vill han plötsligt berätta allt.'],
 [ch('q1', 'detail', 'Vad svarar Albin först när Eva frågar var han har varit?', ['Ute', 'Hos Saki', 'På bio', 'Hos en kompis'],
     '– Ute, svarar Albin och låtsas att han är trött.', 'アルビンは「{外|そと}」とだけ{答|こた}え、{疲|つか}れているふりをします。'),
  ch('q2', 'usage', 'Hur slingrar sig Albin?', ['Han pratar om andra saker', 'Han säger hela sanningen', 'Han går och lägger sig', 'Han ringer Saki'],
     'Han pratar om bussen, om vädret och om en film som han har sett.', 'アルビンはバスや{天気|てんき}、{見|み}た{映画|えいが}の{話|はなし}をして、はぐらかします。'),
  tf('q3', 'inference', 'Albin är egentligen inte så trött.', True,
     '– Ute, svarar Albin och låtsas att han är trött.', 'アルビンは{疲|つか}れている「ふり」をしているだけです。'),
  ch('q4', 'usage', 'Varför spetsar Eva öronen?', ['Hon hör något nytt och spännande om Albin', 'Hon hör dåligt', 'Telefonen ringer', 'Elsa pratar för tyst'],
     'Han har träffat en tjej som heter Saki!', 'アルビンがサキという{女|おんな}の{子|こ}と{会|あ}っていたと{聞|き}いて、エヴァは{耳|みみ}をそばだてます。'),
  tf('q5', 'inference', 'Albin vill gärna prata om Saki.', True,
     'Nu vill han plötsligt berätta allt.', '{今|いま}、アルビンは{急|きゅう}に{何|なに}もかも{話|はな}したくなっています。')])
conv = ('Någon frågar dig om något som du inte vill prata om.',
 ['Vad gör du när någon vill fråga ut dig?', 'Har du någon gång blivit helt svarslös? När?',
  'Hur ser man att någon är ointresserad av det man säger?', 'Vad tycker du är fascinerande?'])
vd(70, 'fraga-svara-och-visa-intresse', 'Fråga, svara och visa intresse', '{質問|しつもん}・{答|こた}え・{興味|きょうみ}',
   'Lär dig prata om hur någon svarar på frågor, rakt eller otydligt, och hur man visar att man är intresserad.',
   '{人|ひと}が{質問|しつもん}にはっきり、またはあいまいに{答|こた}える{様子|ようす}や、{興味|きょうみ}を{示|しめ}すしかたについて{話|はな}せるようになります。',
   'B1', reading, conv, tags=['samtal', 'kommunikation'])
