import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fo import *
fix('s.förvandlas.1', examples=[
 {'sv': 'I sagan förvandlas flickan till en fågel.', 'ja': 'その{昔話|むかしばなし}では、{少女|しょうじょ}が{鳥|とり}に{変身|へんしん}します。'},
 {'sv': 'Den blyga flickan har förvandlats till en säker ung kvinna.', 'ja': '{内気|うちき}だった{少女|しょうじょ}は、{自信|じしん}のある{若|わか}い{女性|じょせい}に{変|か}わりました。'}],
 explanation={'sv': 'Förvandlas betyder en stor förändring, ofta så stor att man knappt känner igen det som var förut. I sagor händer det med magi, men i romaner kan en person förvandlas av en kris eller en kärlek. Växa sker långsamt, medan förvandlas låter mer plötsligt och totalt.',
  'ja': '「förvandlas」は、{前|まえ}の{姿|すがた}がほとんどわからなくなるほど{大|おお}きな{変化|へんか}を{表|あらわ}します。{昔話|むかしばなし}では{魔法|まほう}で{変身|へんしん}しますが、{小説|しょうせつ}では{危機|きき}や{恋|こい}によって{人|ひと}が{変|か}わることがあります。「växa（{成長|せいちょう}する）」はゆっくり{起|お}こりますが、「förvandlas」はもっと{突然|とつぜん}で{完全|かんぜん}な{感|かん}じがします。'})
fix('s.yttre-konflikt.1', explanation={'sv': 'En yttre konflikt syns utifrån: två personer bråkar, en familj har en strid med en myndighet eller en grupp försöker överleva en vinter. Den inre konflikten finns i stället inuti en person. Ofta gör den yttre konflikten att den inre blir tydlig.',
 'ja': '「yttre konflikt」は{外|そと}から{見|み}えます。{二人|ふたり}がけんかをしたり、{家族|かぞく}が{役所|やくしょ}と{争|あらそ}ったり、{集団|しゅうだん}が{冬|ふゆ}を{生|い}き{延|の}びようとしたりします。「inre konflikt（{内面|ないめん}の{葛藤|かっとう}）」は{人|ひと}の{内側|うちがわ}にあります。{外的|がいてき}な{対立|たいりつ}によって{内面|ないめん}の{葛藤|かっとう}がはっきりすることがよくあります。'})
fix('s.ställas-på-sin-spets.1', usageNote={'sv': 'Uttrycket är formellt. Man kan också säga att någon ställer något på sin spets, alltså gör det skarpare och vill att något ska avgöras.',
 'ja': 'かたい{表現|ひょうげん}です。「{誰|だれ}かが{何|なに}かを ställa på sin spets」とも{言|い}えます。わざと{問題|もんだい}を{鋭|するど}くして、{決着|けっちゃく}をつけようとするという{意味|いみ}です。'})
reading = ('Konflikten driver berättelsen', [
 'Nästan varje berättelse bygger på en konflikt. Utan en konflikt händer ingenting, och läsaren tappar intresset. Man brukar skilja mellan två sorter. En yttre konflikt är en strid mellan huvudpersonen och något utanför henne: en annan människa, naturen eller samhället. En inre konflikt pågår i stället i personens eget huvud, när hon vill två saker som inte går ihop.',
 'Tänk dig en roman om två systrar, Anna och Sara, som får en gård efter sin mamma. Anna vill sälja, men Sara vill bo kvar. Det är den yttre konflikten. Men Sara älskar också sin syster och vill inte förlora henne. Det är hennes inre konflikt.',
 'Under berättelsen fortsätter Anna och Sara att trappa upp konflikten, steg för steg. Läsaren förstår vad som står på spel: gården, pengarna och kärleken mellan dem. Till slut kommer en konfrontation, där de möts öga mot öga och säger allt. Konflikten ställs på sin spets, och något måste avgöras.',
 'Efter vändpunkten brukar huvudpersonen komma till insikt om något viktigt. Kanske förstår Anna och Sara att de betyder mer för varandra än gården. I en bra roman mognar personerna av det som har hänt. Ibland förvandlas en person helt, men oftast sker förändringen långsamt.',
 'När man läser många böcker av samma författare ser man att vissa konflikter kommer tillbaka. Därför talar man om ett helt författarskap: alla verk tillsammans, med teman som går igen.'],
 [ch('q1', 'usage', 'Vad är en inre konflikt?', ['När en person vill två saker som inte går ihop', 'En strid mellan två länder', 'Ett bråk mellan grannar', 'En kamp mot naturen'],
     'En inre konflikt pågår i stället i personens eget huvud, när hon vill två saker som inte går ihop.', '{内面|ないめん}の{葛藤|かっとう}は、{両立|りょうりつ}しない{二|ふた}つのことを{望|のぞ}むときに、その{人|ひと}の{心|こころ}の{中|なか}で{起|お}こります。'),
  ch('q2', 'detail', 'Vad står på spel för Anna och Sara?', ['Gården, pengarna och kärleken mellan dem', 'Bara deras jobb', 'Deras hälsa', 'Ett hus i staden'],
     'Läsaren förstår vad som står på spel: gården, pengarna och kärleken mellan dem.', '{農場|のうじょう}、お{金|かね}、そして{二人|ふたり}の{間|あいだ}の{愛情|あいじょう}がかかっています。'),
  tf('q3', 'detail', 'Vid konfrontationen undviker Anna och Sara att prata med varandra.', False,
     'Till slut kommer en konfrontation, där de möts öga mot öga och säger allt.', '{対決|たいけつ}では、{二人|ふたり}は{向|む}かい{合|あ}って、すべてを{言|い}います。'),
  tf('q4', 'inference', 'Det är vanligare att en person i en roman ändras långsamt än att hon förvandlas helt.', True,
     'Ibland förvandlas en person helt, men oftast sker förändringen långsamt.', '{人物|じんぶつ}が{完全|かんぜん}に{変|か}わることもありますが、たいていの{変化|へんか}はゆっくり{起|お}こります。'),
  ch('q5', 'detail', 'Vad menar man med ett författarskap?', ['Alla verk som en författare har skrivit', 'En enda bok', 'En författares barndom', 'Ett kapitel i en roman'],
     'Därför talar man om ett helt författarskap: alla verk tillsammans, med teman som går igen.', '「författarskap」は、ある{作家|さっか}のすべての{作品|さくひん}をまとめて{言|い}う{言葉|ことば}です。')])
conv = ('Ni pratar om konflikter i böcker och filmer som ni har sett.',
 ['Vilken bok eller film har en spännande yttre konflikt?', 'Kan du ge ett exempel på en inre konflikt från en berättelse eller från livet?',
  'När i en berättelse tycker du att det är mest spännande?', 'Finns det en författare vars författarskap du känner väl?'])
fo(273, 'konflikt-och-vandpunkt', 'Konflikt och vändpunkt', '{対立|たいりつ}と{転換点|てんかんてん}',
   'Lär dig beskriva vilka konflikter som driver en berättelse framåt och hur personerna förändras efter vändpunkten.',
   '{物語|ものがたり}を{前|まえ}に{進|すす}める{対立|たいりつ}について{説明|せつめい}し、{転換点|てんかんてん}のあとに{登場人物|とうじょうじんぶつ}がどう{変|か}わるかを{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['studier', 'litteratur', 'konflikt'])
