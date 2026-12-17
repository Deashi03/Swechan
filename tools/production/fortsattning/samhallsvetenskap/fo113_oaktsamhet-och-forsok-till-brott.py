import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fo import *
fix('s.vållande.1', examples=[
    {'sv': 'Föraren dömdes för vållande till annans död.', 'ja': '{運転手|うんてんしゅ}は{過失致死罪|かしつちしざい}で{有罪|ゆうざい}になりました。'},
    {'sv': 'Efter olyckan dömdes hon för vållande till kroppsskada.', 'ja': '{事故|じこ}のあと、{彼女|かのじょ}は{過失傷害|かしつしょうがい}で{有罪|ゆうざい}になりました。'}])
reading = ('Utan att vilja och innan det är klart', [
 'De flesta brott kräver uppsåt. Men vissa gärningar är brott även när de görs av oaktsamhet. Den som är oaktsam vill inte att något dåligt ska hända, men borde ha förstått risken. Om oaktsamheten är mycket stor talar lagen om grov oaktsamhet.',
 'Ett vanligt exempel kommer från trafiken. En förare som kör vårdslöst, till exempel för fort förbi en skola, vill inte skada någon. Om ett barn ändå skadas kan föraren dömas för vållande till kroppsskada. Om ingen har gjort något fel och ingen kunde förutse det som hände, är det i stället en olyckshändelse. Då har inget brott begåtts.',
 'Ett brott kan också vara straffbart innan det är klart. Lagen skiljer mellan flera steg. Det första är förberedelse, till exempel när någon köper verktyg för att bryta upp en dörr. Om flera personer tillsammans bestämmer sig för att begå brottet kallas det stämpling.',
 'Nästa steg är försök. Då har någon börjat begå brottet, men det blev inte klart, kanske för att polisen kom i tid. Brottet är fullbordat först när allt som lagen kräver har hänt.',
 'Förberedelse och stämpling är bara straffbara för vissa allvarliga brott. Försök är straffbart för fler brott, men straffet blir ofta lägre än för ett fullbordat brott.'],
 [ch('q1', 'detail', 'Vad gäller för den som är oaktsam?', ['Hon borde ha förstått risken', 'Hon ville att något skulle hända', 'Hon har alltid begått ett brott', 'Hon kunde inte förutse något'],
     'Den som är oaktsam vill inte att något dåligt ska hända, men borde ha förstått risken.', '{過失|かしつ}のある{人|ひと}は、{悪|わる}いことを{望|のぞ}んではいませんが、{危険|きけん}に{気|き}づくべきでした。'),
  tf('q2', 'detail', 'Vid en olyckshändelse har någon begått ett brott.', False,
     'Då har inget brott begåtts.', '{不慮|ふりょ}の{事故|じこ}では、{誰|だれ}も{犯罪|はんざい}を{犯|おか}していません。'),
  ch('q3', 'usage', 'Vad kallas det när flera personer tillsammans bestämmer sig för att begå ett brott?', ['Stämpling', 'Försök', 'Vållande', 'Förberedelse'],
     'Om flera personer tillsammans bestämmer sig för att begå brottet kallas det stämpling.', '{何人|なんにん}かで{犯罪|はんざい}をすると{決|き}めることを「stämpling（{共謀|きょうぼう}）」と{言|い}います。'),
  tf('q4', 'inference', 'Den som började bryta upp en dörr men stoppades av polisen har gjort ett försök.', True,
     'Då har någon börjat begå brottet, men det blev inte klart, kanske för att polisen kom i tid.', '{犯罪|はんざい}を{始|はじ}めたが{完成|かんせい}しなかったので、{未遂|みすい}です。'),
  ch('q5', 'inference', 'Vilket steg kommer först?', ['Förberedelse', 'Försök', 'Fullbordat brott', 'Straff'],
     'Det första är förberedelse, till exempel när någon köper verktyg för att bryta upp en dörr.', '{最初|さいしょ}の{段階|だんかい}は{予備|よび}で、たとえば{道具|どうぐ}を{買|か}うことです。')])
conv = ('Ni diskuterar en trafikolycka och om föraren borde få straff.',
 ['Var går gränsen mellan en olyckshändelse och oaktsamhet?', 'Ska ett försök ge lika högt straff som ett fullbordat brott? Varför?',
  'Ska det vara straffbart att bara planera ett brott?', 'Hur kan man minska vårdslös körning i trafiken?'])
fo(113, 'oaktsamhet-och-forsok-till-brott', 'Oaktsamhet och försök till brott', '{過失|かしつ}と{犯罪|はんざい}の{未遂|みすい}',
   'Lär dig förklara när man kan få straff utan att ha velat något och vilka steg ett brott har innan det är klart.',
   '{望|のぞ}んでいなくても{罰|ばつ}を{受|う}ける{場合|ばあい}と、{犯罪|はんざい}が{完成|かんせい}するまでの{段階|だんかい}を{説明|せつめい}できるようになります。',
   'C1', reading, conv, tags=['juridik', 'brott'])
