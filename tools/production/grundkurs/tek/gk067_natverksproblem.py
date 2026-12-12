import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from gk import *
fix('s.glesbygd.1', explanation={
    'sv': 'Glesbygd betyder att det bor få människor på en stor yta. Stora delar av norra Sverige är glesbygd. För kommuner i glesbygden kan det vara dyrt att ge hjälp och vård till alla, eftersom avstånden är långa och invånarna är få.',
    'ja': '「glesbygd」は、{広|ひろ}い{面積|めんせき}に{少|すく}ない{人|ひと}しか{住|す}んでいないことを{表|あらわ}します。スウェーデン{北部|ほくぶ}の{大部分|だいぶぶん}は{過疎|かそ}{地域|ちいき}です。{距離|きょり}が{長|なが}く{住民|じゅうみん}が{少|すく}ないので、{過疎|かそ}{地域|ちいき}の{自治体|じちたい}にとって、すべての{人|ひと}に{支援|しえん}や{医療|いりょう}を{届|とど}けるのはお{金|かね}がかかることがあります。'})
fix('s.instabil.3', explanation={
    'sv': 'Om videosamtalet bryts tre gånger på en timme men fungerar däremellan, är uppkopplingen instabil. Det kan bero på dålig täckning, en trasig kabel, en gammal router eller ett fel hos internetleverantören. Seg betyder att det går långsamt hela tiden; instabil betyder att det går upp och ner.',
    'ja': 'ビデオ{通話|つうわ}が{一時間|いちじかん}に{三回|さんかい}{切|き}れて、その{間|あいだ}はつながっているなら、{接続|せつぞく}が{不安定|ふあんてい}です。{電波|でんぱ}が{悪|わる}い、ケーブルが{壊|こわ}れている、ルーターが{古|ふる}い、プロバイダー{側|がわ}に{問題|もんだい}がある、などが{原因|げんいん}です。「seg」はずっと{遅|おそ}いことで、「instabil」は{良|よ}くなったり{悪|わる}くなったりすることです。'})
fix('s.stänga-av.3', defSv='Under en tid förbjuda någon att vara med i en skola, ett arbete eller en idrott.')
fix('s.strömavbrott.1', defSv='När elen plötsligt slutar fungera, så att lampor och maskiner inte går.',
    examples=[{'sv': 'Efter stormen blev det strömavbrott i hela byn.', 'ja': '{嵐|あらし}のあと、{村|むら}{全体|ぜんたい}が{停電|ていでん}しました。'}])

reading = ('När internet inte fungerar', [
 'Alla som använder internet råkar ibland ut för problem. Datorn kan tappa uppkopplingen mitt i ett möte, eller så blir uppkopplingen instabil. Det betyder att internet slutar fungera en stund, kommer tillbaka och sedan försvinner igen.',
 'Ofta beror problemet på platsen. I en källare eller en tunnel har mobilen ofta dålig täckning, eftersom radiovågorna har svårt att gå genom jord och berg. I glesbygd, där det bor få människor, kan det vara långt till närmaste mobilmast.',
 'Om internet hemma inte fungerar kan man börja med att titta på routern. Små lampor visar hur den mår. På många routrar betyder en lampa som lyser grönt att allt fungerar, medan rött betyder att något är fel. Kontrollera också att kablarna sitter fast.',
 'Nästa steg är ofta att starta om routern. Stäng av den, vänta en halv minut och sätt på den igen. Det låter enkelt, men det löser många problem.',
 'Om inget hjälper kan man ringa internetleverantörens kundtjänst. De kan se om det är ett större fel i området, till exempel efter ett strömavbrott. Ibland måste företaget skicka någon som lagar felet på plats.'],
 [ch('q1', 'detail', 'Vad betyder det att uppkopplingen är instabil?', ['Internet försvinner och kommer tillbaka', 'Internet är långsamt hela tiden', 'Internet fungerar aldrig', 'Internet är mycket snabbt'],
     'Det betyder att internet slutar fungera en stund, kommer tillbaka och sedan försvinner igen.', '{不安定|ふあんてい}とは、ネットがしばらく{切|き}れて、また{戻|もど}り、そしてまた{切|き}れることです。'),
  tf('q2', 'detail', 'I en källare har mobilen ofta dålig täckning.', True,
     'I en källare eller en tunnel har mobilen ofta dålig täckning, eftersom radiovågorna har svårt att gå genom jord och berg.', '{電波|でんぱ}は{土|つち}や{岩|いわ}を{通|とお}りにくいので、{地下室|ちかしつ}ではたいてい{電波|でんぱ}が{悪|わる}いです。'),
  ch('q3', 'usage', 'Vilket ord passar? ”… routern: stäng av den och sätt på den igen.”', ['Starta om', 'Lys', 'Tappa', 'Ring'],
     'Stäng av den, vänta en halv minut och sätt på den igen.', '「starta om（{再起動|さいきどう}する）」は、{電源|でんげん}を{切|き}ってまた{入|い}れることです。'),
  tf('q4', 'inference', 'En röd lampa på routern visar ofta att allt fungerar.', False,
     'På många routrar betyder en lampa som lyser grönt att allt fungerar, medan rött betyder att något är fel.', '{多|おお}くのルーターでは、{緑|みどり}はすべて{正常|せいじょう}、{赤|あか}は{何|なに}かの{問題|もんだい}を{意味|いみ}します。'),
  ch('q5', 'inference', 'Varför kan det vara bra att ringa kundtjänst?', ['De kan se om det är ett fel i området', 'De kan flytta en mobilmast direkt', 'De kan göra källaren större', 'De kan stänga av strömmen i hela landet'],
     'De kan se om det är ett större fel i området, till exempel efter ett strömavbrott.', 'カスタマーサービスは、{停電|ていでん}のあとなど、{地域|ちいき}{全体|ぜんたい}に{問題|もんだい}があるかどうかを{確|たし}かめられます。')])
conv = ('Ni pratar om problem med internet och mobil och vad ni gör för att lösa dem.',
 ['Vad gör du först när internet slutar fungera?', 'Har du varit med om ett strömavbrott? Vad hände?',
  'Hur är det att ringa en kundtjänst på svenska? Vad är svårt?', 'Skulle du vilja bo i glesbygd? Vad skulle vara bra och dåligt?'])
gk(67, 'natverksproblem', 'Nätverksproblem', 'ネットワークのトラブル',
   'Lär dig beskriva vanliga problem med internet och mobil, förklara varför de uppstår och berätta vad man kan göra steg för steg för att lösa dem.',
   'インターネットや{携帯|けいたい}によくあるトラブルを{説明|せつめい}し、その{原因|げんいん}と、{解決|かいけつ}のために{順番|じゅんばん}に{何|なに}をすればよいかを{話|はな}せるようになります。',
   'B1', reading, conv, tags=['internet', 'nätverk', 'vardag'])
