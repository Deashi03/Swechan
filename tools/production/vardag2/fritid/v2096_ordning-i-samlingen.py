import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v2 import *

fix('s.i-bokstavsordning.1', explanation={'sv': 'Det svenska alfabetet slutar med å, ä och ö. Ord som börjar på å, ä eller ö kommer därför sist i en lista i bokstavsordning. Man ordnar ofta namn, ord och böcker på det sättet.',
    'ja': 'スウェーデン{語|ご}のアルファベットは å、ä、ö で{終|お}わります。そのため、å、ä、ö で{始|はじ}まる{言葉|ことば}は、アルファベット{順|じゅん}のリストでは{最後|さいご}に{来|き}ます。{名前|なまえ}や{言葉|ことば}、{本|ほん}をよくこの{順|じゅん}に{並|なら}べます。'})
fix('s.handarbete.1', defSv='Att sticka eller sy för hand, eller det som man gör på det sättet.',
    defJa='{手|て}で{編|あ}み{物|もの}や{縫|ぬ}い{物|もの}をすること。また、そうして{作|つく}ったもの。')

reading = ('Ordning i samlingen', [
 'Lisa samlar på figurer från japanska filmer. Länge stod de överallt i lägenheten, och hon visste inte ens hur många hon hade. En dag köpte hon samma figur två gånger. Då bestämde hon sig för att katalogisera hela samlingen.',
 'Lisa är systematisk. Först gav hon varje figur ett nummer och satte en liten etikett under foten. Sedan gjorde hon ett register i ett kalkylblad. Där skriver hon nummer, namn, kategori, inköpspris och datum. Hon tar också ett foto av varje figur.',
 'I kalkylbladet kan hon ordna listan som hon vill: i bokstavsordning efter namn, eller efter året då figuren gavs ut. En tryckt katalog från Japan hjälper henne att hitta rätt namn och år. En vän som samlar på mynt har en hel databas, men för Lisa räcker en enkel förteckning.',
 'Registret visar också vilka luckor som finns i samlingen. De figurer som saknas skriver hon upp på en önskelista. Ibland hittar hon en av dem på en auktion på nätet, men då är priset ofta högt.',
 'De finaste figurerna står nu i ett vitrinskåp med lampor. Resten har hon i lådor med nummer på locket. – Nu hittar jag allt på en minut, säger Lisa nöjd. Hennes mormor har också en stor samling, av gamla handarbeten. Lisa har lovat att hjälpa henne att göra ordning på dem också.',
 ], [
  ch('q1', 'detail', 'Varför bestämde sig Lisa för att katalogisera samlingen?', ['Hon köpte samma figur två gånger', 'Hon skulle sälja alla figurer', 'Hon fick en katalog från Japan', 'Hon flyttade till en ny lägenhet'],
     'En dag köpte hon samma figur två gånger.', 'ある{日|ひ}、{同|おな}じフィギュアを{二回|にかい}{買|か}ってしまったからです。'),
  ch('q2', 'detail', 'Vad skriver Lisa i registret?', ['Nummer, namn, kategori, inköpspris och datum', 'Bara namn och pris', 'Vem som har sålt figuren', 'Hur många figurer vännen har'],
     'Där skriver hon nummer, namn, kategori, inköpspris och datum.', '{番号|ばんごう}、{名前|なまえ}、カテゴリー、{買|か}い{値|ね}、{日付|ひづけ}を{書|か}きます。'),
  ch('q3', 'usage', 'Vad är en lucka i samlingen?', ['En figur som saknas', 'En figur som hon har två av', 'En låda med lock', 'En dörr på vitrinskåpet'],
     'De figurer som saknas skriver hon upp på en önskelista.', 'コレクションの「lucka」とは、{足|た}りないフィギュアのことです。'),
  tf('q4', 'detail', 'Lisa har en stor databas, precis som sin vän.', False,
     'En vän som samlar på mynt har en hel databas, men för Lisa räcker en enkel förteckning.', 'リサには{簡単|かんたん}な{一覧表|いちらんひょう}で{十分|じゅうぶん}です。'),
  tf('q5', 'inference', 'Det kan kosta mycket att köpa en figur på auktion.', True,
     'Ibland hittar hon en av dem på en auktion på nätet, men då är priset ofta högt.', 'ネットオークションでは、{値段|ねだん}が{高|たか}くなることが{多|おお}いです。'),
 ])
conv = ('Ni pratar om att samla på saker och hålla ordning på dem.',
 ['Samlar du på något? Vad?', 'Hur håller du ordning på dina saker hemma?', 'Har du köpt eller sålt något på en auktion?', 'Vad samlar många på i Japan?'])
v2(96, 'ordning-i-samlingen', 'Ordning i samlingen', 'コレクションの{整理|せいり}',
   'Lär dig berätta hur du ordnar en samling, skriver upp vad du har och hittar det som saknas.',
   'コレクションをどう{整理|せいり}し、{持|も}っているものを{記録|きろく}し、{足|た}りないものを{見|み}つけるかを{話|はな}せるようになります。',
   'B1', reading, conv, tags=['fritid', 'samlingar'])
