import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
reading = ('Ett fartygs delar', [
 'Ett fartyg är ett stort skepp som går på havet eller på stora sjöar. Fartyg finns i många sorter, från färjor till isbrytare, men de är byggda på ungefär samma sätt. För att kunna tala om dem behöver man några särskilda ord.',
 'Själva kroppen på fartyget kallas skrovet. Det är det skal som håller fartyget flytande. Längst ner i skrovet går kölen, en lång och stark del från fören till aktern. Kölen fungerar som fartygets ryggrad, och resten av skrovet byggs upp från den. Fören är den del som är längst fram.',
 'Den linje på skrovet där vattenytan når upp kallas vattenlinjen. Den visar hur djupt fartyget ligger. När fartyget har mycket last sjunker det djupare, och vattenlinjen hamnar högre upp på skrovet. Ett hål under vattenlinjen är farligt, eftersom vatten då strömmar in.',
 'Till sjöss säger man inte vänster och höger. Babord är vänster sida och styrbord höger sida, när man tittar framåt mot fören. Orden gäller alltid på samma sätt, oavsett åt vilket håll man själv står. Därför blir det inga missförstånd när någon ropar att det finns en båt om styrbord.',
 'Fartyget styrs från bryggan, en plats högt upp där man ser ut över havet åt alla håll. Där finns ratten, radarn och skärmarna med sjökort. Runt kanten på däcket går relingen, ett räcke som skyddar mot att man faller i vattnet.',
 'Fartyg är också viktiga när något går fel i luften. Om ett flygplan måste nödlanda på havet, kan det närmaste fartyget få i uppdrag att snabbt åka dit och hjälpa till.'],
 [ch('q1', 'detail', 'Vad kallas den del av fartyget som går från fören till aktern längst ner?', ['Kölen', 'Relingen', 'Bryggan', 'Vattenlinjen'],
     'Längst ner i skrovet går kölen, en lång och stark del från fören till aktern.', '{船体|せんたい}のいちばん{下|した}を、{船首|せんしゅ}から{船尾|せんび}まで{竜骨|りゅうこつ}が{通|とお}っています。'),
  tf('q2', 'inference', 'När ett fartyg lastas mer, hamnar vattenlinjen högre upp på skrovet.', True,
     'När fartyget har mycket last sjunker det djupare, och vattenlinjen hamnar högre upp på skrovet.', '{荷物|にもつ}が{多|おお}いと{船|ふね}は{深|ふか}く{沈|しず}み、{喫水線|きっすいせん}は{船体|せんたい}の{上|うえ}のほうになります。'),
  ch('q3', 'usage', 'En båt syns på höger sida när du tittar mot fören. Var syns den?', ['Om styrbord', 'Om babord', 'I fören', 'På bryggan'],
     'Babord är vänster sida och styrbord höger sida, när man tittar framåt mot fören.', '{船首|せんしゅ}に{向|む}かって{右側|みぎがわ}は「styrbord（{右舷|うげん}）」です。'),
  ch('q4', 'detail', 'Var styr man fartyget från?', ['Från bryggan', 'Från kölen', 'Från relingen', 'Från skrovet'],
     'Fartyget styrs från bryggan, en plats högt upp där man ser ut över havet åt alla håll.', '{船|ふね}は、{高|たか}いところにあるブリッジから{操縦|そうじゅう}されます。'),
  tf('q5', 'inference', 'Ett hål ovanför vattenlinjen är lika farligt som ett hål under den.', False,
     'Ett hål under vattenlinjen är farligt, eftersom vatten då strömmar in.', '{危険|きけん}なのは{喫水線|きっすいせん}より{下|した}の{穴|あな}です。そこから{水|みず}が{入|はい}ってくるからです。')])
conv = ('Ni pratar om fartyg och om att resa på havet.',
 ['Har du rest med en stor färja eller ett annat fartyg? Hur var det?', 'Varför tror du att man säger babord och styrbord i stället för vänster och höger?',
  'Skulle du vilja arbeta på ett fartyg? Vilket jobb i så fall?', 'Vilka ord för båtar och havet finns på japanska som är svåra att översätta?'])
fd(336, 'skrov-och-dack', 'Skrov och däck', '{船体|せんたい}と{甲板|かんぱん}',
   'Lär dig beskriva hur ett fartyg är byggt och säga var saker finns på fartyget med sjöfartens egna ord.',
   '{船|ふね}がどのように{造|つく}られているかを{説明|せつめい}し、{航海|こうかい}で{使|つか}う{言葉|ことば}で、{船|ふね}のどこに{何|なに}があるかを{言|い}えるようになります。',
   'B1', reading, conv, tags=['sjöfart', 'teknik'])
