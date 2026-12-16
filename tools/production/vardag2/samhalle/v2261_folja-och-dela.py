import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v2 import *

fix('s.profil.4', defSv='Det som en skola, ett företag eller en person är känd för eller arbetar särskilt mycket med.')

reading = ('Nya vänner på nätet', [
 'Markus har flyttat till Umeå för att plugga. Han känner nästan ingen i staden, så han vill hitta nya vänner.',
 'Först byter han bild och skriver lite om sig själv på sin profil. Sedan börjar han följa en klubb i Umeå som spelar fotboll. Klubben följer honom tillbaka. Snart får han också en vänförfrågan från en tjej i hans klass, och han säger ja direkt.',
 'Klubben delar ofta bilder från sina träningar, och Markus delar en bild från en match. Efter en månad har han fyrtio följare. Men han vill inte att alla ska se allt. Han går in i appens inställningar och ändrar sina sekretessinställningar. Nu är hans bilder bara synliga för vänner.',
 'Alla i klassen pratar om en ny app där man lägger ut en bild varje dag vid samma tid. Markus prövar den också. – Det är nog bara en fluga, säger hans bror. Om ett år använder ingen den.',
 'Markus är ibland ensam på kvällarna. Men han tror att det är övergående. Han har redan fått några nya vänner, och på lördag ska han se en match med killarna från klubben.',
 ], [
  ch('q1', 'inference', 'Varför vill Markus hitta nya vänner?', ['Han känner nästan ingen i Umeå.', 'Han vill börja jobba på en klubb.', 'Hans familj har flyttat.', 'Han har tappat sin mobil.'],
     'Han känner nästan ingen i staden, så han vill hitta nya vänner.', 'マルクスは{町|まち}にほとんど{知|し}り{合|あ}いがいないので、{新|あたら}しい{友達|ともだち}を{作|つく}りたいのです。'),
  ch('q2', 'detail', 'Vem kan se Markus bilder efter att han har ändrat sina sekretessinställningar?', ['Bara hans vänner', 'Alla', 'Ingen', 'Bara klubben'],
     'Nu är hans bilder bara synliga för vänner.', '{今|いま}は、{写真|しゃしん}を{見|み}られるのは{友達|ともだち}だけです。'),
  ch('q3', 'usage', 'Vad menar Markus bror med att den nya appen bara är en fluga?', ['Den är populär bara en kort tid.', 'Den handlar om insekter.', 'Den är farlig.', 'Den är dyr.'],
     '– Det är nog bara en fluga, säger hans bror.', '「fluga」は、{短|みじか}い{間|あいだ}だけ{流行|はや}ってすぐ{消|き}えるもの、という{意味|いみ}です。'),
  tf('q4', 'detail', 'Markus säger nej till vänförfrågan från tjejen i klassen.', False,
     'Snart får han också en vänförfrågan från en tjej i hans klass, och han säger ja direkt.', 'クラスの{女|おんな}の{子|こ}からの{友達|ともだち}リクエストに、マルクスはすぐに「はい」と{答|こた}えます。'),
  tf('q5', 'inference', 'Markus tror att han inte kommer att vara ensam länge.', True,
     'Men han tror att det är övergående.', 'マルクスは、さびしさは{一時的|いちじてき}なものだと{思|おも}っています。'),
 ])
conv = ('Ni pratar om hur ni använder sociala medier.',
 ['Vilka konton följer du? Varför?', 'Vad gör du när du får en vänförfrågan från någon du inte känner?',
  'Har du kollat dina sekretessinställningar? Vem kan se det du lägger ut?', 'Vilken app tror du bara är en fluga?'])
v2(261, 'folja-och-dela', 'Följa och dela', 'フォローとシェア',
   'Lär dig berätta hur du använder sociala medier och bestämmer vem som får se det du lägger ut.',
   'SNSの{使|つか}い{方|かた}や、{投稿|とうこう}を{見|み}られる{人|ひと}をどう{決|き}めているかを{話|はな}せるようになります。',
   'B1', reading, conv, tags=['sociala medier', 'medier', 'internet'])
