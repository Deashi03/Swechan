import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v2 import *

reading = ('En lördag i centrum', [
 'Sara och Maja ska gå i affärer på lördag. De tar bussen in till centrum, där det finns ett stort köpcentrum med över tjugo klädbutiker.',
 '– Jag har inte så mycket pengar den här månaden, säger Maja. Jag tänker mest fönstershoppa. – Det gör inget, svarar Sara. Det är roligt att titta också.',
 'Många butiker hör till stora butikskedjor som finns i hela Sverige, och några finns i Japan också. Men det finns också en liten butik som bara säljer kläder från svenska märken.',
 'I ett skyltfönster står tre skyltdockor i ljusa kläder. – Nu har vårens nya kollektion kommit, säger Sara. Hon vill se mer, så de går in.',
 'Damavdelningen ligger på övervåningen. Sara provar en grön jacka och en vit tröja. Jackan passar perfekt, och hon köper den.',
 'Maja köper ingenting, men hon har haft en rolig dag. – Det är skönt att shoppa utan att köpa, säger hon och skrattar. Då blir man inte fattig.',
 ], [
  ch('q1', 'detail', 'Hur många klädbutiker finns det i köpcentrumet?', ['Över tjugo', 'Tre', 'Tio', 'En'],
     'De tar bussen in till centrum, där det finns ett stort köpcentrum med över tjugo klädbutiker.', 'ショッピングセンターには{洋服店|ようふくてん}が20{軒|けん}{以上|いじょう}あります。'),
  ch('q2', 'usage', 'Vad betyder det att Maja ska fönstershoppa?', ['Hon tittar men köper inget.', 'Hon köper fönster.', 'Hon handlar på nätet.', 'Hon köper mycket.'],
     'Jag har inte så mycket pengar den här månaden, säger Maja.', 'お{金|かね}があまりないので、マヤは{買|か}わずに{見|み}るだけにするつもりです。'),
  ch('q3', 'detail', 'Vad ser de i skyltfönstret?', ['Tre skyltdockor i ljusa kläder', 'En stor skylt med priser', 'En gammal jacka', 'Många skor'],
     'I ett skyltfönster står tre skyltdockor i ljusa kläder.', 'ショーウィンドウには、{明|あか}るい{色|いろ}の{服|ふく}を{着|き}たマネキンが3{体|たい}{立|た}っています。'),
  tf('q4', 'detail', 'Damavdelningen ligger längst ner i huset.', False,
     'Damavdelningen ligger på övervåningen.', '{婦人服|ふじんふく}{売|う}り{場|ば}は{上|うえ}の{階|かい}にあります。'),
  tf('q5', 'inference', 'Maja är glad fast hon inte köper något.', True,
     'Maja köper ingenting, men hon har haft en rolig dag.', 'マヤは{何|なに}も{買|か}いませんでしたが、{楽|たの}しい{一日|いちにち}を{過|す}ごしました。'),
 ])
conv = ('Ni ska gå och shoppa kläder tillsammans.',
 ['Var brukar du köpa kläder?', 'Tycker du om att fönstershoppa?', 'Handlar du hellre i stora butikskedjor eller i små butiker?', 'Vilka butikskedjor finns både i Sverige och i Japan?'])
v2(236, 'shoppa-klader-i-stan', 'Shoppa kläder i stan', '{街|まち}で{服|ふく}を{買|か}う',
   'Lär dig prata om att gå i affärer och köpa kläder, och berätta vad du ser i butikerna.',
   '{店|みせ}を{回|まわ}って{服|ふく}を{買|か}うことについて{話|はな}し、{店|みせ}で{見|み}たものを{説明|せつめい}できるようになります。',
   'A2', reading, conv, tags=['handla', 'kläder', 'köpcentrum'])
