import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v3 import *
fix('s.samordnare.1', examples=[
    {'sv': 'Samordnaren skickar ett schema till alla som hjälper till.', 'ja': 'コーディネーターは、{手伝|てつだ}う{人|ひと}{全員|ぜんいん}にスケジュールを{送|おく}ります。'},
    {'sv': 'Hon arbetar som samordnare för alla frivilliga i staden.', 'ja': '{彼女|かのじょ}は、{町|まち}のすべてのボランティアのコーディネーターとして{働|はたら}いています。'}],
    explanation={
    'sv': 'En samordnare planerar och fördelar arbetet. I en ideell organisation kan samordnaren ta emot nya frivilliga, ge dem uppgifter, göra scheman och hålla kontakt med alla. Samordnaren är ofta anställd, medan de frivilliga arbetar utan lön.',
    'ja': '「samordnare」は{仕事|しごと}を{計画|けいかく}して{割|わ}り{振|ふ}る{人|ひと}です。ボランティア{団体|だんたい}では、{新|あたら}しいボランティアを{受|う}け{入|い}れ、{役割|やくわり}を{決|き}め、スケジュールを{作|つく}り、{全員|ぜんいん}と{連絡|れんらく}を{取|と}ります。ボランティアは{無給|むきゅう}ですが、コーディネーターは{雇|やと}われていることが{多|おお}いです。'})
fix('s.bemanna.1', examples=[
    {'sv': 'Vi behöver två personer som kan bemanna entrén.', 'ja': '{受付|うけつけ}に{入|はい}ってくれる{人|ひと}が{二人|ふたり}{必要|ひつよう}です。'},
    {'sv': 'Kaféet är bemannat av frivilliga hela helgen.', 'ja': 'カフェは{週末|しゅうまつ}の{間|あいだ}ずっと、ボランティアが{担当|たんとう}しています。'}],
    explanation={
    'sv': 'Bemanna betyder att man ser till att någon finns på plats och arbetar, till exempel i en butik, en monter eller i entrén. Ordet är lite formellt och vanligt när man planerar: Vem kan bemanna montern på söndag? Subjektet är ofta den som ordnar, men också de som arbetar: de frivilliga bemannar kaféet.',
    'ja': '「bemanna」は、{店|みせ}やブース、{受付|うけつけ}などに{誰|だれ}かがいて{働|はたら}いているようにすることです。{少|すこ}しかたい{言葉|ことば}で、{計画|けいかく}を{立|た}てるときによく{使|つか}います：「Vem kan bemanna montern på söndag?（{日曜日|にちようび}に{誰|だれ}がブースに{入|はい}れる？）」。{主語|しゅご}は{準備|じゅんび}する{人|ひと}のことも、{働|はたら}く{人|ひと}のこともあります：「de frivilliga bemannar kaféet（ボランティアがカフェを{担当|たんとう}する）」。'},
    frame={'subject': 'De frivilliga', 'complement': 'kaféet'})
reading = ('Frivillig på spelmässan', [
 'Spelmässan i oktober arrangeras av en intresseförening för brädspel och datorspel. Föreningen har ingen anställd personal, så allt arbete är ideellt. Erik är med i föreningens hobbyklubb för gamla datorspel. På en klubbkväll i augusti frågar Lena om han kan ställa upp under mässan. Erik svarar ja.',
 'Lena är en riktig eldsjäl. Hon har varit arrangör i tio år. Hon delar upp arbetet i arbetsgrupper: entrén, kaféet, tävlingen och lokalen. Varje grupp har sitt ansvarsområde och en egen samordnare.',
 'Erik hamnar i gruppen för lokalen. På fredagskvällen kommer de för att ställa i ordning hallen: de bär bord, sätter upp skyltar och visar företagen och föreningarna var montrarna ska stå. På lördagen har Erik ett arbetspass i entrén mellan tio och två.',
 'Vid lunch blir en av de frivilliga i kaféet sjuk. Det finns ingen som kan bemanna kassan, men Erik rycker in. – Jag har aldrig gjort det här förut, säger han. – Ingen fara, säger Jonas, som är barista till vardags. Jag visar dig hur maskinen fungerar.',
 'På söndagen klockan fem är mässan slut. Alla hjälps åt att packa ihop, och efter två timmar är hallen tom. Lena tackar alla för deras insats. – Utan er skulle det inte bli någon mässa, säger hon. Erik är trött men glad. Han har redan skrivit upp sig för nästa år.'],
 [ch('q1', 'detail', 'Vem gör allt arbete på spelmässan?', ['Medlemmar som arbetar ideellt', 'Anställda från ett företag', 'Personal från kommunen', 'Elever från en skola'],
     'Föreningen har ingen anställd personal, så allt arbete är ideellt.', '{会|かい}には{雇|やと}われた{職員|しょくいん}がいないので、{仕事|しごと}はすべてボランティアです。'),
  ch('q2', 'detail', 'Hur delar Lena upp arbetet?', ['I arbetsgrupper med egna ansvarsområden', 'Efter hur gamla medlemmarna är', 'Så att alla gör allt', 'Efter vem som kommer först'],
     'Varje grupp har sitt ansvarsområde och en egen samordnare.', '{担当分野|たんとうぶんや}とコーディネーターを{持|も}つ{作業|さぎょう}グループに{分|わ}けます。'),
  ch('q3', 'usage', 'Vad betyder det att ingen kan bemanna kassan?', ['Det finns ingen som kan arbeta i kassan', 'Kassan är trasig', 'Det finns inga pengar i kassan', 'Kassan är stängd för alltid'],
     'Det finns ingen som kan bemanna kassan, men Erik rycker in.', '「bemanna」は、そこで{働|はたら}く{人|ひと}がいるようにすることです。レジに{入|はい}れる{人|ひと}がいないので、エリックが{代|か}わりに{入|はい}ります。'),
  tf('q4', 'detail', 'Erik har arbetat i en kassa många gånger förut.', False,
     '– Jag har aldrig gjort det här förut, säger han.', 'エリックにとっては{初|はじ}めての{経験|けいけん}です。'),
  tf('q5', 'inference', 'Erik vill hjälpa till på mässan igen.', True,
     'Han har redan skrivit upp sig för nästa år.', 'エリックはもう{来年|らいねん}の{分|ぶん}に{名前|なまえ}を{書|か}きました。')])
conv = ('Ni pratar om att arbeta ideellt när en förening ordnar något.',
 ['Har du hjälpt till ideellt någon gång? Vad gjorde du?', 'Vilken arbetsgrupp skulle du helst vara med i på en mässa?',
  'Känner du någon eldsjäl? Vad gör hen?', 'Är det vanligt att arbeta ideellt i föreningar i Japan?'])
v3(236, 'frivilliga-arrangorer', 'Frivilliga arrangörer', 'ボランティアの{主催者|しゅさいしゃ}',
   'Lär dig prata om att hjälpa till ideellt när en förening ordnar något: att ställa upp, att dela upp arbetet i grupper och arbetspass och att tacka för en insats.',
   '{団体|だんたい}が{催|もよお}しを{開|ひら}くときにボランティアとして{手伝|てつだ}うことについて、{手伝|てつだ}いを{引|ひ}き{受|う}けること、{仕事|しごと}をグループやシフトに{分|わ}けること、{働|はたら}きに{感謝|かんしゃ}することを{話|はな}せるようになります。',
   'B1', reading, conv, tags=['hobby', 'fritid', 'förening'])
