import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from vd import *
fix('s.dusch.1', defSv='En sak i badrummet där vatten kommer uppifrån. Man står under den och gör kroppen ren.',
    defJa='バスルームにある{設備|せつび}で、{上|うえ}から{水|みず}が{出|で}てくる。その{下|した}に{立|た}って{体|からだ}をきれいにする。')
fix('s.badmössa.1', defSv='En liten, tunn mössa som man har på huvudet när man simmar.',
    defJa='{泳|およ}ぐときに{頭|あたま}にかぶる、{小|ちい}さくて{薄|うす}い{帽子|ぼうし}。')
fix('s.simglasögon.1', examples=[{'sv': 'Jag har glömt mina simglasögon hemma.', 'ja': 'ゴーグルを{家|いえ}に{忘|わす}れてきました。'}])
reading = ('En lördag i hallen', [
 'På lördagar spelar Leo innebandy med sitt lag. De tränar i idrottshallen bredvid skolan. Leo byter om i omklädningsrummet och går in i hallen. På läktaren sitter några föräldrar och tittar.',
 'Efter träningen går Leo och hans syster Mia till simhallen. Först tar de en dusch, för det måste alla göra innan de badar. Mia sätter på sig badmössa och simglasögon.',
 'Mia simmar längder i den stora bassängen. Hon simmar en kilometer varje lördag. Leo tycker mer om att hoppa i vattnet och leka med en boll.',
 'I barnbassängen leker små barn med sina föräldrar. En man i röd tröja går runt och ser till att ingen är i fara.',
 'Till sist sitter syskonen en stund i bastun. – Det här är det bästa med hela dagen, säger Mia och skrattar.'],
 [ch('q1', 'detail', 'Var tränar Leos innebandylag?', ['I idrottshallen bredvid skolan', 'I simhallen', 'På skolgården', 'I en park'],
     'De tränar i idrottshallen bredvid skolan.', '{学校|がっこう}の{隣|となり}の{体育館|たいいくかん}で{練習|れんしゅう}します。'),
  ch('q2', 'detail', 'Varför tar Leo och Mia en dusch först?', ['Alla måste duscha innan de badar.', 'De är smutsiga efter träningen.', 'Vattnet i bassängen är kallt.', 'Mannen i röd tröja säger det.'],
     'Först tar de en dusch, för det måste alla göra innan de badar.', '{泳|およ}ぐ{前|まえ}には{全員|ぜんいん}がシャワーを{浴|あ}びなければならないからです。'),
  ch('q3', 'usage', 'Mia simmar längder. Vad gör hon?', ['Hon simmar fram och tillbaka många gånger.', 'Hon hoppar i vattnet.', 'Hon leker med en boll.', 'Hon sitter i bastun.'],
     'Mia simmar längder i den stora bassängen.', '「simma längder」は、プールを{何度|なんど}も{往復|おうふく}して{泳|およ}ぐことです。'),
  tf('q4', 'detail', 'De små barnen leker i den stora bassängen.', False,
     'I barnbassängen leker små barn med sina föräldrar.', '{小|ちい}さい{子|こ}どもたちは{子|こ}ども{用|よう}のプールで{遊|あそ}んでいます。'),
  tf('q5', 'inference', 'Mia tycker om bastun.', True,
     '– Det här är det bästa med hela dagen, säger Mia och skrattar.', 'ミアはサウナが{一日|いちにち}でいちばんいいと{言|い}っています。')],
 )
conv = ('Ni pratar om idrottshallar och simhallar.',
 ['Vilken sport tycker du om att träna inomhus?', 'Hur ofta går du till simhallen?',
  'Simmar du längder, eller leker du hellre i vattnet?', 'Är det vanligt med bastu där du kommer ifrån?'])
vd(7, 'sport-och-simning-inomhus', 'Sport och simning inomhus', '{屋内|おくない}のスポーツと{水泳|すいえい}',
   'Lär dig berätta om en dag i idrottshallen och simhallen och vad man behöver när man simmar.',
   '{体育館|たいいくかん}と{屋内|おくない}プールでの{一日|いちにち}や、{泳|およ}ぐときに{必要|ひつよう}なものについて{話|はな}せるようになります。',
   'A2', reading, conv, tags=['samhälle', 'idrott', 'fritid'],
   factSources=[('I svenska simhallar ska man duscha och tvätta sig utan badkläder innan man badar.', 'Simhallarnas ordningsregler; Folkhälsomyndighetens vägledning om bassängbad', 'årligen')])
