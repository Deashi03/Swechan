import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v4 import *
fix('s.slagverkare.1', explanation={
    'sv': 'En slagverkare spelar många olika instrument: trummor, pukor, cymbaler, xylofon och triangel. I en orkester kan samma person byta instrument flera gånger under ett stycke. Den som spelar trummor i ett band spelar däremot oftast bara på ett trumset.',
    'ja': 'slagverkareは、{太鼓|たいこ}、ティンパニ、シンバル、シロフォン、トライアングルなど、いろいろな{楽器|がっき}を{演奏|えんそう}します。オーケストラでは、{一|ひと}つの{曲|きょく}の{間|あいだ}に{同|おな}じ{人|ひと}が{何度|なんど}も{楽器|がっき}を{持|も}ち{替|か}えることがあります。それに{対|たい}して、バンドでドラムを{叩|たた}く{人|ひと}は、たいていドラムセットだけを{演奏|えんそう}します。'})
reading = ('Ord som betyder något', [
 'Ali är 19 år och bor i en förort till Stockholm. Han har skrivit låttexter sedan han var tolv. Han rappar på svenska, men han blandar in slang och ord från arabiska.',
 'På en kurs i hiphop på ett studieförbund träffar han Takeshi, som har flyttat från Osaka. Takeshi gör beats på sin dator. En kväll samplar han en gammal japansk låt från 1960-talet som han hittat på en skiva. – Den låter så sorgsen, säger Ali. Jag vill skriva en text till den.',
 'Låten handlar om att vara ny i ett land och känna utanförskap. Ali leker med språket: han rimmar och gör ordlekar. – Det är min identitet, säger han. Jag är båda delarna.',
 'Kursen slutar med en konsert. Ali står med mikrofonen i handen, och en dj scratchar bakom honom. Karin, som är slagverkare i en orkester, spelar trummor. Hon har spelat allt från punk till schlager. Väggen bakom scenen är full av graffiti som deltagarna har målat.',
 'Men efteråt kommer en äldre kvinna fram. – Själv lyssnar jag mest på dansband, säger hon. Jag förstod inte alla ord, men jag förstod budskapet. Jag kom själv till Sverige för fyrtio år sedan. Ali blir glad. Det är för sådana människor han skriver.'],
 [ch('q1', 'detail', 'Vilka språk blandar Ali när han rappar?', ['Svenska och arabiska', 'Svenska och japanska', 'Bara engelska', 'Svenska och finska'],
     'Han rappar på svenska, men han blandar in slang och ord från arabiska.', 'スウェーデン{語|ご}でラップしますが、スラングやアラビア{語|ご}の{言葉|ことば}を{混|ま}ぜます。'),
  ch('q2', 'detail', 'Vad samplar Takeshi?', ['En gammal japansk låt', 'Alis röst', 'En svensk poplåt', 'Ljud från tunnelbanan'],
     'En kväll samplar han en gammal japansk låt från 1960-talet som han hittat på en skiva.', '{古|ふる}いレコードで{見|み}つけた{日本|にほん}の{古|ふる}い{曲|きょく}をサンプリングします。'),
  ch('q3', 'usage', 'Vad menar Ali med att det är hans identitet?', ['Att båda språken är en del av den han är', 'Att han vill flytta till Japan', 'Att han inte tycker om arabiska', 'Att han har ett nytt namn'],
     '– Det är min identitet, säger han. Jag är båda delarna.', '{両方|りょうほう}の{言葉|ことば}が{自分|じぶん}の{一部|いちぶ}だ、という{意味|いみ}です。'),
  tf('q4', 'detail', 'Deltagarna på kursen har målat graffiti på väggen bakom scenen.', True,
     'Väggen bakom scenen är full av graffiti som deltagarna har målat.', 'ステージの{後|うし}ろの{壁|かべ}は、{参加者|さんかしゃ}が{描|か}いたグラフィティでいっぱいです。'),
  tf('q5', 'inference', 'Den äldre kvinnan förstod inte vad låten handlade om.', False,
     '– Själv lyssnar jag mest på dansband, säger hon. Jag förstod inte alla ord, men jag förstod budskapet.', 'すべての{言葉|ことば}はわからなくても、メッセージは{伝|つた}わりました。')])
conv = ('Ni pratar om hiphop, rap och språket i låttexter.',
 ['Lyssnar du på hiphop? På vilket språk?', 'Är låttexten viktig för dig, eller lyssnar du mest på musiken?', 'Vilken slang har du lärt dig på svenska?', 'Vilken musik från ditt land skulle vara rolig att sampla?'])
v4(105, 'hip-hop-och-rap', 'Från hiphop till dansband', 'ヒップホップからダンスバンドまで',
   'Du lär dig att prata om hiphop och rap – hur en låt görs med beats och samplingar och hur rappare leker med språket – och om andra musikstilar som många lyssnar på i Sverige.',
   'ヒップホップとラップについて、ビートやサンプリングで{曲|きょく}を{作|つく}る{方法|ほうほう}やラッパーが{言葉|ことば}で{遊|あそ}ぶしかたを{話|はな}せるようになります。また、スウェーデンで{多|おお}くの{人|ひと}が{聴|き}くほかの{音楽|おんがく}のジャンルについても{学|まな}びます。',
   'B1', reading, conv, tags=['musik', 'kultur', 'hiphop'],
   factSources=[('Hiphopen uppstod i stadsdelen Bronx i New York i början av 1970-talet.', 'Nationalencyklopedin, hiphop', 'aldrig'), ('Hiphop på svenska slog igenom på 1990-talet, och många artister kom från förorter till de större städerna.', 'Nationalencyklopedin, hiphop; Svenskt visarkiv / Musikverket', 'aldrig'), ('Att måla graffiti på någon annans egendom utan tillstånd är skadegörelse enligt brottsbalken.', 'Brottsbalken 12 kap. 1 §', 'årligen')])
