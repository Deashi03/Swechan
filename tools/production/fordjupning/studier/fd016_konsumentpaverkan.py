import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *

fix('s.ledare.2', explanation={
    'sv': 'En ledare skrivs av journalister som bara arbetar med tidningens åsikter, och den står på en egen sida. Många svenska tidningar har en politisk inriktning på ledarsidan, men nyheterna i samma tidning ska vara neutrala. Ordet ledare betyder också en person som leder en grupp.',
    'ja': '{社説|しゃせつ}は、{新聞|しんぶん}の{意見|いけん}だけを{担当|たんとう}する{記者|きしゃ}が{書|か}き、{専用|せんよう}のページに{載|の}ります。スウェーデンの{多|おお}くの{新聞|しんぶん}は{社説|しゃせつ}ページに{政治的|せいじてき}な{立場|たちば}を{持|も}っていますが、{同|おな}じ{新聞|しんぶん}のニュースは{中立|ちゅうりつ}でなければなりません。「ledare」はグループを{率|ひき}いる{人|ひと}という{意味|いみ}もあります。'})

reading = ('Eva och köpsuget', [
 'Det är slutet av november, och köphetsen är som störst. Överallt står det att rabatterna bara gäller i tre dagar. Eva får mejl från sin kundklubb flera gånger om dagen, och på nätet ser hon reklam för samma jacka hela tiden.',
 'Eva märker att hon får köpsug. Hon behöver egentligen ingen ny jacka, men lusten är stor. På väg hem går hon in i en butik som har ett lockpris på mössor. När hon kommer ut har hon också köpt en halsduk och en tröja. Det blev ett impulsköp igen.',
 'På kvällen pratar hon med sin vän Sara. – Jag tror att jag är för mycket under påverkan av reklam, säger Eva. Och alla mina kollegor köper nya saker. Det är nästan som ett grupptryck. – Fundera på om det är ett behov eller bara en lust, svarar Sara. Ta inga köpbeslut när du är trött.',
 'Sara berättar att hon själv har köpstopp i ett år. Hon tycker inte om slit och släng. – Överkonsumtion är dåligt för miljön och för plånboken, säger hon. Nu köper hon bara saker som hon verkligen behöver, eller begagnat.',
 'Eva bestämmer sig för att bli en mer medveten konsument. Hon går ur kundklubben och väntar alltid en dag innan hon köper något. Nu ser hon lättare vad reklamen vill. – Min konsumtion har blivit mindre, och jag mår bättre, säger hon.',
 'Eva skriver också en text på tidningens debattsida om köphetsen före jul. Några dagar senare tar tidningen upp samma fråga i en ledare och håller med henne.',
 ], [
  ch('q1', 'detail', 'Varför får Eva mejl flera gånger om dagen?', ['Hon är medlem i en kundklubb', 'Hon har fått ett nytt jobb', 'Sara skriver till henne', 'Hon har beställt en jacka'],
     'Eva får mejl från sin kundklubb flera gånger om dagen, och på nätet ser hon reklam för samma jacka hela tiden.', '{会員|かいいん}クラブに{入|はい}っているからです。'),
  ch('q2', 'usage', 'Vad är ett lockpris i texten?', ['Ett mycket lågt pris på mössor som får Eva att gå in i butiken', 'Ett högt pris på en jacka', 'En rabatt i kundklubben', 'Ett pris som Eva hittar på nätet'],
     'På väg hem går hon in i en butik som har ett lockpris på mössor.', '{客|きゃく}を{店|みせ}に{入|い}れるための、{帽子|ぼうし}のとても{安|やす}い{値段|ねだん}です。'),
  ch('q3', 'detail', 'Vilket råd ger Sara?', ['Fundera på om det är ett behov eller bara en lust', 'Köp allt på rea', 'Gå med i fler kundklubbar', 'Lyssna på kollegorna'],
     '– Fundera på om det är ett behov eller bara en lust, svarar Sara.', '{必要|ひつよう}なのか、ただほしいだけなのかを{考|かんが}えるように{言|い}っています。'),
  tf('q4', 'detail', 'Sara har köpstopp i ett år.', True,
     'Sara berättar att hon själv har köpstopp i ett år.', 'サラは{一年間|いちねんかん}、{買|か}い{物|もの}{断|だ}ちをしています。'),
  tf('q5', 'inference', 'Eva köper mer än förut i slutet av texten.', False,
     '– Min konsumtion har blivit mindre, och jag mår bättre, säger hon.', '{消費|しょうひ}が{減|へ}ったと{言|い}っています。'),
 ])
conv = ('Ni pratar om vad som påverkar era köpbeslut.',
 ['När får du köpsug, och vad gör du då?', 'Är du medlem i någon kundklubb? Varför?', 'Har du någon gång känt grupptryck när det gäller kläder eller saker?', 'Vad kan man göra för att bli en mer medveten konsument?'])
fd(16, 'konsumentpaverkan', 'Konsumentpåverkan', '{消費者|しょうひしゃ}への{影響|えいきょう}',
   'Lär dig prata om vad som får dig att köpa saker, hur reklam försöker påverka dig och hur frågan diskuteras i tidningarna.',
   '{何|なに}があなたに{物|もの}を{買|か}わせるのか、{広告|こうこく}がどのように{影響|えいきょう}を{与|あた}えようとするのか、そしてこの{問題|もんだい}が{新聞|しんぶん}でどう{議論|ぎろん}されるのかを{話|はな}せるようになります。',
   'B2', reading, conv, tags=['medier', 'reklam'])
