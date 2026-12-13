import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from vd import *
reading = ('Har ni den i lager?', [
 'Aiko går in i en skobutik. Ett butiksbiträde kommer fram. – Hej! Kan jag hjälpa dig med något? – Nej tack, jag tittar bara.',
 'Aiko vill titta runt lite först. Sedan ser hon ett par fina skor för vintern. Hon tar en sko och går till en expedit.',
 '– Är de här bra när det är kallt och blött ute? frågar hon. – Ja, de är mycket bra, säger expediten. – Finns de i storlek 37? – Jag ska kolla upp det.',
 'Expediten går ut på lagret. När hon kommer tillbaka säger hon: – Tyvärr har vi inte storlek 37 i lager. Jag ska kolla med min kollega. Kollegan säger att de kan beställa hem skorna till fredag.',
 '– Förlåt att det tar tid, säger expediten. – Ingen fara, säger Aiko. Jag kan vänta till fredag. Hon skriver sitt namn och sitt telefonnummer på en lapp.'],
 [ch('q1', 'usage', 'Vad betyder det när Aiko säger ”jag tittar bara”?', ['Hon behöver ingen hjälp nu.', 'Hon vill köpa skor direkt.', 'Hon letar efter en expedit.', 'Hon vill gå hem.'],
     'Nej tack, jag tittar bara.', '「jag tittar bara」は、{今|いま}は{手伝|てつだ}いがいらないという{意味|いみ}です。'),
  ch('q2', 'detail', 'Vilken storlek vill Aiko ha?', ['37', '36', '38', '39'],
     'Finns de i storlek 37?', '37のサイズがほしいです。'),
  tf('q3', 'detail', 'Butiken har storlek 37 i lager.', False,
     'Tyvärr har vi inte storlek 37 i lager.', 'あいにく37のサイズは{在庫|ざいこ}がありません。'),
  ch('q4', 'detail', 'När kan skorna komma till butiken?', ['På fredag', 'I morgon', 'Nästa månad', 'I dag'],
     'Kollegan säger att de kan beställa hem skorna till fredag.', '{同僚|どうりょう}によると、{金曜日|きんようび}までに{取|と}り{寄|よ}せられます。'),
  tf('q5', 'inference', 'Aiko är arg för att det tar tid.', False,
     'Jag kan vänta till fredag.', 'アイコは{怒|おこ}っていません。{金曜日|きんようび}まで{待|ま}てると{言|い}っています。')])
conv = ('Du är i en butik och letar efter något. En av er är kund och den andra är expedit.',
 ['Vad säger du när du bara vill titta runt?', 'Frågar du gärna personalen om råd?',
  'Har en butik någon gång beställt hem något åt dig?', 'Hur hälsar personalen på kunderna i japanska butiker?'])
vd(44, 'hjalp-i-butiken', 'Hjälp i butiken', 'お{店|みせ}で{助|たす}けてもらう',
   'Lär dig svara när personalen vill hjälpa dig, fråga om en vara finns och säga att det inte gör något om det tar tid.',
   'スタッフに{声|こえ}をかけられたときに{答|こた}え、{商品|しょうひん}があるかを{聞|き}き、{時間|じかん}がかかっても{大丈夫|だいじょうぶ}だと{言|い}えるようになります。',
   'A2', reading, conv, tags=['handla', 'butik'])
