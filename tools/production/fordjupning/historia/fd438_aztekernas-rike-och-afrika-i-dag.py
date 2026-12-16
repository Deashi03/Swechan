import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
reading = ('Två samhällen i förändring', [
 'Historia handlar både om länge sedan och om i går. I den här texten ser vi först på ett rike i Mexiko för femhundra år sedan och sedan på hur länderna i Afrika har förändrats efter självständigheten.',
 'På 1400-talet byggde aztekerna ett stort rike i centrala Mexiko. Deras huvudstad Tenochtitlan låg på en ö i en sjö. Eftersom det fanns för lite mark, byggde bönderna konstgjorda öar av jord och växter i det grunda vattnet. Där odlade de majs, bönor och blommor. Mitt i staden stod ett stort pyramidtempel med trappor upp till två tempel högst upp.',
 'Aztekerna hade inga mynt. I stället kunde man betala med kakaobönor, som man också gjorde en dryck av. De hade dessutom ett bollspel där spelarna inte fick använda händerna, utan måste slå bollen med höfterna. Spelet hade också en religiös betydelse. År 1521 erövrade soldater från Spanien och andra folk som hjälpte dem Tenochtitlan, och aztekernas rike tog slut.',
 'Låt oss nu gå till Afrika i vår egen tid. Efter självständigheten på 1960-talet blev många länder enpartistater, där bara ett parti fick styra. Ledarna menade att det skulle hålla ihop landet. Men andra sa att det gav makten till en liten grupp. Omkring 1990 gick många länder över till flerpartisystem, med flera partier och fria val.',
 'Några länder har också fått arbeta med svåra minnen. I Sydafrika fanns efter apartheid en sanningskommission, där både offren och de som hade begått brotten berättade om vad som hade hänt. Samtidigt växer städerna, och en ny medelklass med utbildning och fasta jobb blir större. Länderna har också kommit överens om ett stort frihandelsområde, så att de lättare ska kunna handla med varandra.'],
 [ch('q1', 'detail', 'Varför byggde aztekerna konstgjorda öar?', ['Det fanns för lite mark', 'De ville skydda sig mot fiender', 'De tyckte om att bo på vatten', 'Kungen bodde där'],
     'Eftersom det fanns för lite mark, byggde bönderna konstgjorda öar av jord och växter i det grunda vattnet.', '{土地|とち}が{足|た}りなかったので、{農民|のうみん}は{浅|あさ}い{水|みず}の{中|なか}に{土|つち}と{植物|しょくぶつ}で{人工島|じんこうとう}を{作|つく}りました。'),
  ch('q2', 'usage', 'Vad kunde aztekerna använda kakaobönor till?', ['Att betala med', 'Att bygga tempel med', 'Att spela boll med', 'Att göra öar av'],
     'I stället kunde man betala med kakaobönor, som man också gjorde en dryck av.', 'アステカの{人々|ひとびと}は、お{金|かね}の{代|か}わりにカカオ{豆|まめ}で{支払|しはら}うことができ、{飲|の}み{物|もの}も{作|つく}りました。'),
  tf('q3', 'detail', 'I aztekernas bollspel slog man bollen med händerna.', False,
     'De hade dessutom ett bollspel där spelarna inte fick använda händerna, utan måste slå bollen med höfterna.', 'その{球技|きゅうぎ}では{手|て}を{使|つか}ってはならず、{腰|こし}でボールを{打|う}たなければなりませんでした。'),
  ch('q4', 'inference', 'Vad sa de som var emot enpartistaterna?', ['Att makten hamnade hos en liten grupp', 'Att det fanns för många partier', 'Att valen var för vanliga', 'Att länderna inte blev självständiga'],
     'Men andra sa att det gav makten till en liten grupp.', '{反対|はんたい}する{人|ひと}たちは、それでは{権力|けんりょく}が{一部|いちぶ}の{人|ひと}たちに{集|あつ}まると{言|い}いました。'),
  tf('q5', 'inference', 'I Sydafrikas sanningskommission fick både de som hade drabbats och de som hade begått brotten tala.', True,
     'I Sydafrika fanns efter apartheid en sanningskommission, där både offren och de som hade begått brotten berättade om vad som hade hänt.', '{南|みなみ}アフリカの{真実委員会|しんじついいんかい}では、{被害者|ひがいしゃ}と{加害者|かがいしゃ}の{両方|りょうほう}が{犯罪|はんざい}について{語|かた}りました。')])
conv = ('Ni pratar om aztekernas rike och om Afrika efter självständigheten.',
 ['Vad i aztekernas stad tycker du är mest intressant? Varför?', 'Vad tror du är bäst för ett nytt land: ett parti eller flera partier?',
  'Varför kan det vara viktigt att berätta sanningen om brott efter en diktatur?', 'Finns det något i Japans historia som liknar aztekernas konstgjorda öar?'])
fd(438, 'aztekernas-rike-och-afrika-i-dag', 'Aztekernas rike och Afrika i dag', 'アステカ{王国|おうこく}と{現代|げんだい}のアフリカ',
   'Lär dig beskriva hur aztekerna levde i sin stad i en sjö och hur de betalade och spelade. Du kan också förklara hur politiken och samhället i Afrika har förändrats efter självständigheten.',
   'アステカの{人々|ひとびと}が{湖|みずうみ}の{中|なか}の{都|みやこ}でどのように{暮|く}らし、どう{支払|しはら}い、どう{遊|あそ}んだかを{説明|せつめい}できるようになります。また、{独立後|どくりつご}のアフリカで{政治|せいじ}や{社会|しゃかい}がどう{変|か}わったかも{説明|せつめい}できます。',
   'C1', reading, conv, tags=['historia', 'amerika', 'afrika'])
