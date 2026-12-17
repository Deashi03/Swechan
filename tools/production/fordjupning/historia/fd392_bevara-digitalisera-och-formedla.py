import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
fix('s.ljuskänslig.2', explanation={'sv': 'Ett ljuskänsligt material tar skada av ljus. Färgen blir svagare, och tyg eller papper blir skört. Därför visar museer sådana föremål i svagt ljus.',
    'ja': '{光|ひかり}に{弱|よわ}い{素材|そざい}は、{光|ひかり}で{傷|いた}みます。{色|いろ}が{薄|うす}くなり、{布|ぬの}や{紙|かみ}はもろくなります。そのため{博物館|はくぶつかん}では、そうした{品|しな}を{暗|くら}めの{照明|しょうめい}で{展示|てんじ}します。'})
reading = ('Ett museums många uppgifter', [
 'Alla material bryts ner med tiden. Ett svärd som har legat i fuktig jord i tusen år är fullt av rost, och om man inte gör något fortsätter nedbrytningen. Ljus, värme, fukt och skadedjur gör att det går snabbare. Konservering betyder att man gör allt för att föremålet inte ska bli sämre, men att man ändrar så lite som möjligt.',
 'Olika material behöver olika skydd. Metall tål inte fukt, och tyg och papper är dessutom ljuskänsliga. Därför visar museer gamla kläder och brev i svagt ljus, och ibland bara under några månader.',
 'Många museer digitaliserar i dag sina samlingar. De skannar brev och kartor och tar högupplösta bilder av föremålen, så att man kan se varje tråd i ett tyg. Då kan vem som helst se samlingen på nätet, och originalen behöver inte tas fram lika ofta.',
 'Ett museum ska också förmedla historia till besökarna. Varje vecka kommer flera skolklasser, och då kan ett rollspel vara ett bra sätt att lära sig. Barnen får till exempel klä sig och arbeta som på 1700-talet.',
 'Till sist måste ett museum fråga sig vem som egentligen ska äga föremålen. En del togs från andra folk under kolonialtiden. Därför arbetar flera svenska museer med repatriering. De lämnar tillbaka föremål till samer och till urfolk i andra länder, som är föremålens rättmätiga ägare.',
 ], [
  ch('q1', 'detail', 'Vad gör att nedbrytningen går snabbare?', ['Ljus, värme, fukt och skadedjur', 'Kyla och mörker', 'Högupplösta bilder', 'Rollspel'],
     'Ljus, värme, fukt och skadedjur gör att det går snabbare.', '{光|ひかり}、{熱|ねつ}、{湿気|しっけ}、{害虫|がいちゅう}が{劣化|れっか}を{早|はや}めます。'),
  tf('q2', 'usage', 'Vid konservering försöker man ändra föremålet så mycket som möjligt.', False,
     'Konservering betyder att man gör allt för att föremålet inte ska bli sämre, men att man ändrar så lite som möjligt.', '{保存処理|ほぞんしょり}とは、{品|しな}がそれ{以上|いじょう}{悪|わる}くならないようにしながら、できるだけ{手|て}を{加|くわ}えないことです。'),
  ch('q3', 'inference', 'Varför visar museer gamla brev i svagt ljus?', ['Papper är ljuskänsligt', 'Breven är svåra att läsa', 'Det sparar el', 'Besökarna vill det'],
     'Metall tål inte fukt, och tyg och papper är dessutom ljuskänsliga.', '{金属|きんぞく}は{湿気|しっけ}に{弱|よわ}く、{布|ぬの}や{紙|かみ}はさらに{光|ひかり}にも{弱|よわ}いのです。'),
  ch('q4', 'detail', 'Vad är en fördel med att digitalisera samlingen?', ['Originalen behöver inte tas fram lika ofta', 'Föremålen blir nya igen', 'Museet behöver inga konservatorer', 'Föremålen blir lättare att sälja'],
     'Då kan vem som helst se samlingen på nätet, och originalen behöver inte tas fram lika ofta.', 'そうすれば{誰|だれ}でもネットでコレクションを{見|み}ることができ、{実物|じつぶつ}をそれほど{頻繁|ひんぱん}に{出|だ}す{必要|ひつよう}がなくなります。'),
  tf('q5', 'inference', 'Svenska museer behåller alltid alla föremål från andra folk.', False,
     'De lämnar tillbaka föremål till samer och till urfolk i andra länder, som är föremålens rättmätiga ägare.', 'スウェーデンの{博物館|はくぶつかん}は、{本来|ほんらい}の{持|も}ち{主|ぬし}であるサーミの{人々|ひとびと}やほかの{国|くに}の{先住民|せんじゅうみん}に{品々|しなじな}を{返|かえ}しています。'),
 ])
conv = ('Ni pratar om hur museer tar hand om och visar gamla föremål.',
 ['Vad är bäst: att se ett föremål på riktigt eller i en högupplöst bild på nätet?', 'Har du gjort ett rollspel i skolan? Lärde du dig något av det?', 'Vem tycker du är den rättmätiga ägaren till ett föremål som togs under kolonialtiden?', 'Hur tar man hand om gamla föremål i Japan, till exempel i tempel?'])
fd(392, 'bevara-digitalisera-och-formedla', 'Bevara, digitalisera och förmedla', '{保存|ほぞん}・デジタル{化|か}・{伝達|でんたつ}',
   'Lär dig vad som får gamla föremål att gå sönder och hur museer bevarar dem, visar dem på nätet och lär ut historia. Du kan också diskutera frågan om vem som ska äga föremål från andra folk.',
   '{古|ふる}い{品|しな}が{傷|いた}む{原因|げんいん}と、{博物館|はくぶつかん}がそれをどのように{保存|ほぞん}し、ネットで{公開|こうかい}し、{歴史|れきし}を{伝|つた}えているかを{学|まな}びます。また、ほかの{民族|みんぞく}から{来|き}た{品|しな}を{誰|だれ}が{持|も}つべきかという{問題|もんだい}について{話|はな}し{合|あ}えるようになります。',
   'B2', reading, conv, tags=['historia', 'museum'])
