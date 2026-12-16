import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v3 import *
fix('s.simfot.1', defSv='En platt fot som vissa djur som lever i havet använder när de simmar.',
    defJa='{海|うみ}にすむある{種類|しゅるい}の{動物|どうぶつ}が{泳|およ}ぐときに{使|つか}う、{平|たい}らな{足|あし}。',
    examples=[{'sv': 'Djuret simmar snabbt med sina korta simfötter.', 'ja': 'その{動物|どうぶつ}は{短|みじか}いひれ{足|あし}で{速|はや}く{泳|およ}ぎます。'}])
fix('s.säkerhetsgenomgång.1', defSv='En kort genomgång före starten, där kabinpersonalen visar hur man använder bältet och flytvästen och var man kommer ut om något händer.',
    defJa='{離陸|りりく}の{前|まえ}に、{客室乗務員|きゃくしつじょうむいん}がシートベルトや{救命胴衣|きゅうめいどうい}の{使|つか}い{方|かた}、{何|なに}かあったときにどこから{外|そと}に{出|で}るかを{見|み}せる{短|みじか}い{説明|せつめい}。')
reading = ('En dag under vattnet', [
 'I augusti är Yuki och Anna på västkusten. På morgonen rider de en tur längs stranden. Efter en timme stannar de. De sitter av och ger hästarna vatten.',
 'På eftermiddagen ska de simma med snorkel vid några klippor. Anna har med sig snorklar, cykloper och simfötter. Vattnet är kallt, så de har våtdräkt. – Med våtdräkt flyter man nästan av sig själv, säger Anna.',
 'Längre ut ser de en båt med dykare. Yuki blir nyfiken. Vid hamnen finns en dykskola, och där kan man boka en provdykning med en instruktör.',
 'Dagen efter börjar provdykningen med en säkerhetsgenomgång. Instruktören berättar om regler och risker och visar hur man tryckutjämnar: man håller för näsan och blåser försiktigt. Det gör man så att det inte gör ont i öronen när man går djupare.',
 'Under vattnet ser Yuki fiskar och stora stenar med grön tång. Efteråt säger instruktören att hon kan gå en kurs och ta dykcertifikat. – Då kan du hyra utrustning och dyka med en vän, säger han.'],
 [ch('q1', 'detail', 'Vad gör Yuki och Anna efter en timme på hästarna?', ['De sitter av och ger hästarna vatten.', 'De simmar ut till klipporna.', 'De bokar en provdykning.', 'De köper simfötter.'],
     'De sitter av och ger hästarna vatten.', '{一時間|いちじかん}{後|ご}、{二人|ふたり}は{馬|うま}から{降|お}りて{馬|うま}に{水|みず}をやります。'),
  tf('q2', 'detail', 'Provdykningen börjar med en säkerhetsgenomgång.', True,
     'Dagen efter börjar provdykningen med en säkerhetsgenomgång.', '{体験|たいけん}ダイビングは{安全説明|あんぜんせつめい}から{始|はじ}まります。'),
  ch('q3', 'usage', 'Varför tryckutjämnar man när man dyker?', ['Så att det inte gör ont i öronen.', 'Så att man flyter bättre.', 'Så att vattnet blir varmare.', 'Så att man ser fiskarna bättre.'],
     'Det gör man så att det inte gör ont i öronen när man går djupare.', '{深|ふか}く{潜|もぐ}っても{耳|みみ}が{痛|いた}くならないように{耳抜|みみぬ}きをします。'),
  tf('q4', 'inference', 'Yuki kan redan dyka på egen hand.', False,
     'Efteråt säger instruktören att hon kan gå en kurs och ta dykcertifikat.', 'ユキはまだライセンスを{持|も}っていません。{一人|ひとり}で{潜|もぐ}るには、まず{講習|こうしゅう}を{受|う}けてライセンスを{取|と}る{必要|ひつよう}があります。'),
  ch('q5', 'detail', 'Vad säger Anna om våtdräkten?', ['Man flyter nästan av sig själv.', 'Den är för kall.', 'Den är för stor.', 'Man sjunker lätt med den.'],
     '– Med våtdräkt flyter man nästan av sig själv, säger Anna.', 'アンナは、ウェットスーツを{着|き}ているとほとんど{自然|しぜん}に{浮|う}くと{言|い}っています。')])
conv = ('Ni pratar om att bada, snorkla och dyka.',
 ['Har du snorklat eller dykt någon gång? Var?', 'Skulle du vilja göra en provdykning? Varför eller varför inte?',
  'Vad är viktigt att tänka på för att vara säker i vattnet?', 'Var i Japan och i Sverige kan man se mycket under vattnet?'])
v3(190, 'dykning-och-snorkling', 'Dykning och snorkling', 'ダイビングとシュノーケリング',
   'Lär dig prata om att snorkla och dyka: vilken utrustning man behöver, hur en provdykning går till och vad man måste kunna för att dyka själv.',
   'シュノーケリングやダイビングについて、{必要|ひつよう}な{道具|どうぐ}、{体験|たいけん}ダイビングの{流|なが}れ、{一人|ひとり}で{潜|もぐ}るために{必要|ひつよう}なことを{話|はな}せるようになります。',
   'B1', reading, conv, tags=['fritid', 'dykning', 'sommar'])
