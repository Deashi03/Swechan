import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v4 import *
fix('s.stenmurkla.1', explanation={
    'sv': 'Stenmurkla är en svamp som växer på våren. Hatten är brun och skrynklig och liknar en hjärna. Den innehåller ett gift som kan skada levern och andra delar av kroppen. Förr åt många människor stenmurkla efter att ha kokat den flera gånger, men i dag säger Livsmedelsverket att man inte ska äta den.',
    'ja': '「stenmurkla（シャグマアミガサタケ）」は{春|はる}に{生|は}えるきのこです。{傘|かさ}は{茶色|ちゃいろ}でしわが{多|おお}く、{脳|のう}に{似|に}ています。{肝臓|かんぞう}や{体|からだ}のほかの{部分|ぶぶん}を{傷|いた}める{毒|どく}を{含|ふく}んでいます。{昔|むかし}は{何度|なんど}もゆでてから{食|た}べる{人|ひと}が{多|おお}かったのですが、{今|いま}はスウェーデンの{食品庁|しょくひんちょう}（Livsmedelsverket）が{食|た}べないように{勧|すす}めています。'})
fix('s.fördröjd.1', examples=[
    {'sv': 'Vissa giftiga svampar ger fördröjda symtom.', 'ja': '{一部|いちぶ}の{毒|どく}きのこは、{遅|おく}れて{症状|しょうじょう}が{出|で}ます。'},
    {'sv': 'Tåget till Göteborg är fördröjt på grund av ett fel på spåret.', 'ja': 'イェーテボリ{行|ゆ}きの{電車|でんしゃ}は、{線路|せんろ}の{故障|こしょう}のため{遅|おく}れています。'}])
reading = ('Svampkurs i skogen', [
 'En lördag i september går Kenji på en svampkurs. Ledaren heter Karin och har plockat svamp i fyrtio år. Gruppen samlas vid en parkering utanför stan.',
 '– Först ska vi lära oss känna igen giftsvamparna, säger Karin. Hon visar en röd flugsvamp med vita prickar. – Den är lätt att se. Men lömsk flugsvamp är farligare. Den är ljust grön och växer i lövskog i södra Sverige.',
 'Längre in i barrskogen hittar Kenji några bruna svampar. Han tror att det är trattkantareller. – Titta noga, säger Karin. Det här är toppig giftspindling. Här finns en stor förväxlingsrisk. Hon berättar att symtomen ofta är fördröjda. Man kan må bra i flera dagar, och sedan bli mycket sjuk.',
 'Karin berättar också om stenmurklan, som växer på våren. – Förr åt många den, men i dag ska man inte äta den alls. Om man tror att någon har fått en svampförgiftning ska man genast ringa 1177 eller, om det är allvarligt, 112.',
 'På vägen tillbaka går de förbi en trädgård. Där växer buxbom, klippt som bollar, och en buske med vita snöbär. – De här är också giftiga, säger Karin. Ät bara det som du är helt säker på.'],
 [ch('q1', 'detail', 'Hur ser lömsk flugsvamp ut?', ['Den är ljust grön.', 'Den är röd med vita prickar.', 'Den är brun med en topp.', 'Den liknar en hjärna.'],
     'Den är ljust grön och växer i lövskog i södra Sverige.', 'タマゴテングタケは{緑|みどり}がかった{色|いろ}で、スウェーデン{南部|なんぶ}の{広葉樹|こうようじゅ}の{森|もり}に{生|は}えます。'),
  ch('q2', 'usage', 'Vad menar Karin med att det finns en stor förväxlingsrisk?', ['Man kan lätt tro att det är en annan svamp.', 'Svampen är mycket stor.', 'Svampen växer bara på våren.', 'Man får inte plocka svampen.'],
     'Här finns en stor förväxlingsrisk.', 'ミキイロウスタケと{似|に}ているので、{取|と}り{違|ちが}えやすいという{意味|いみ}です。'),
  tf('q3', 'inference', 'Om man mår bra dagen efter att man ätit toppig giftspindling, är man säker.', False,
     'Man kan må bra i flera dagar, och sedan bli mycket sjuk.', '{症状|しょうじょう}は{遅|おく}れて{出|で}るので、{数日|すうじつ}{元気|げんき}でも{安心|あんしん}できません。'),
  tf('q4', 'detail', 'Stenmurklan växer på hösten.', False,
     'Karin berättar också om stenmurklan, som växer på våren.', 'シャグマアミガサタケは{春|はる}に{生|は}えます。'),
  ch('q5', 'inference', 'Vad vill Karin att Kenji ska komma ihåg?', ['Att bara äta det man är helt säker på', 'Att alla buskar är giftiga', 'Att röda svampar är bäst', 'Att man ska plocka mycket svamp'],
     '– De här är också giftiga, säger Karin. Ät bara det som du är helt säker på.', '{完全|かんぜん}に{確|たし}かなものだけを{食|た}べるように、と{言|い}っています。')])
conv = ('Ni pratar om att plocka svamp och bär och om vad som är giftigt.',
 ['Har du plockat svamp någon gång? Var?', 'Hur kan man lära sig skilja på giftiga och goda svampar?',
  'Vilka svampar äter man i Japan?', 'Vad gör du om ett barn har ätit något giftigt?'])
v4(33, 'giftiga-svampar-och-buskar', 'Giftiga svampar och buskar', '{毒|どく}きのこと{毒|どく}のある{低木|ていぼく}',
   'Lär dig prata om svampar och växter som är giftiga, varna andra och förstå vad man ska göra vid en förgiftning.',
   '{毒|どく}のあるきのこや{植物|しょくぶつ}について{話|はな}し、ほかの{人|ひと}に{注意|ちゅうい}をうながし、{中毒|ちゅうどく}のときにどうすればいいかがわかるようになります。',
   'B2', reading, conv, tags=['vardag', 'fritid', 'natur'])
