import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
fix('s.lantras.1', explanation={
    'sv': 'En lantras är en gammal sort av kor, får, getter, hästar eller höns som bönderna har haft i hundratals år. Djuren tål ofta det lokala klimatet bra och behöver inte så mycket foder. Många lantraser blev nästan borta när moderna sorter kom, men i dag sparar man dem för deras gener.',
    'ja': '「lantras」は、{農家|のうか}が{何百年|なんびゃくねん}も{飼|か}ってきた{牛|うし}、{羊|ひつじ}、ヤギ、{馬|うま}、ニワトリの{古|ふる}い{品種|ひんしゅ}です。その{土地|とち}の{気候|きこう}に{強|つよ}く、えさも{少|すく}なくてすむことが{多|おお}いです。{近代的|きんだいてき}な{品種|ひんしゅ}が{広|ひろ}まって{多|おお}くがほとんど{姿|すがた}を{消|け}しましたが、{今|いま}ではその{遺伝子|いでんし}のために{保存|ほぞん}されています。'})
fix('s.hotad.1', examples=[
    {'sv': 'Vargen är en hotad art i Sverige.', 'ja': 'オオカミはスウェーデンで{絶滅|ぜつめつ}のおそれがある{種|しゅ}です。'},
    {'sv': 'Fjällräven är ett av de mest hotade djuren i Sverige.', 'ja': 'ホッキョクギツネは、スウェーデンでもっとも{絶滅|ぜつめつ}のおそれが{高|たか}い{動物|どうぶつ}の{一|ひと}つです。'}])
fix('s.rödlistad.1', explanation={
    'sv': 'En art som är rödlistad finns med på den röda listan, en lista över arter som har problem och kanske kan försvinna. En rödlistad art är inte alltid skyddad enligt lag, men listan visar vilka arter som behöver extra skydd.',
    'ja': '「rödlistad」な{種|しゅ}とは、{数|かず}が{減|へ}って、いなくなるおそれのある{種|しゅ}を{集|あつ}めたリスト（レッドリスト）に{載|の}っている{種|しゅ}のことです。レッドリストに{載|の}っている{種|しゅ}がいつも{法律|ほうりつ}で{保護|ほご}されているわけではありませんが、{特別|とくべつ}な{保護|ほご}が{必要|ひつよう}な{種|しゅ}がわかります。'})
reading = ('Arter i fara', [
 'Varje art har en anpassning till den miljö där den lever. Fjällräven har tjock päls för kylan, och en del växter har långa rötter för torr mark. Men när miljön förändras snabbt, hinner arten inte följa med. Då kan den bli hotad.',
 'För att veta hur det går för olika arter gör forskarna en rödlista. Där delar man in arterna efter hur stor risken är att de försvinner. En art som har många friska djur på många platser kallas livskraftig. En art som är nära hotad klarar sig ännu, men den kan snart bli hotad om inget görs. Värst är det för de arter som är akut utrotningshotade.',
 'I Sverige är ungefär var femte art som forskarna har undersökt rödlistad. Många av dem lever i gamla skogar, i ängar och i sjöar, där människor har förändrat landskapet. En rödlistad art behöver inte vara sällsynt överallt i världen, men i Sverige kan den vara nästan borta.',
 'Inom en art är också den genetiska variationen viktig. Om det finns många olika gener i en grupp, har gruppen bättre motståndskraft mot sjukdomar och ett nytt klimat. Om alla djur är nästan likadana, kan en enda sjukdom döda många.',
 'Därför sparar man också gamla sorter. En lantras är en gammal sort av husdjur, till exempel kor eller höns, som har levt länge i ett område. I en genbank sparar man frön och celler från många olika sorter. Där finns generna kvar, även om sorterna försvinner ute på gårdarna.'],
 [ch('q1', 'detail', 'Vad kallas en art som har många friska djur på många platser?', ['Livskraftig', 'Nära hotad', 'Rödlistad', 'Utrotningshotad'],
     'En art som har många friska djur på många platser kallas livskraftig.', '{多|おお}くの{場所|ばしょ}に{健康|けんこう}な{個体|こたい}がたくさんいる{種|しゅ}は「livskraftig（{存続|そんぞく}できる）」と{呼|よ}ばれます。'),
  tf('q2', 'detail', 'En art som är nära hotad har redan försvunnit.', False,
     'En art som är nära hotad klarar sig ännu, men den kan snart bli hotad om inget görs.', '「nära hotad（{準絶滅危惧|じゅんぜつめつきぐ}）」の{種|しゅ}はまだ{大丈夫|だいじょうぶ}ですが、{何|なに}もしなければすぐに{絶滅|ぜつめつ}のおそれが{出|で}てきます。'),
  ch('q3', 'inference', 'Varför är genetisk variation viktig?', ['Den ger bättre motståndskraft mot sjukdomar', 'Den gör djuren större', 'Den gör att arten blir rödlistad', 'Den gör alla djur likadana'],
     'Om det finns många olika gener i en grupp, har gruppen bättre motståndskraft mot sjukdomar och ett nytt klimat.', 'さまざまな{遺伝子|いでんし}があると、{病気|びょうき}や{新|あたら}しい{気候|きこう}に{対|たい}する{抵抗力|ていこうりょく}が{強|つよ}くなります。'),
  ch('q4', 'usage', 'Vad sparar man i en genbank?', ['Frön och celler', 'Gamla gårdar', 'Rödlistor', 'Husdjur'],
     'I en genbank sparar man frön och celler från många olika sorter.', 'ジーンバンクには、たくさんの{品種|ひんしゅ}の{種|たね}や{細胞|さいぼう}が{保存|ほぞん}されています。'),
  tf('q5', 'detail', 'Många rödlistade arter i Sverige lever i gamla skogar.', True,
     'Många av dem lever i gamla skogar, i ängar och i sjöar, där människor har förändrat landskapet.', 'その{多|おお}くは、{人|ひと}が{景観|けいかん}を{変|か}えてしまった{古|ふる}い{森|もり}や{草地|くさち}、{湖|みずうみ}にすんでいます。')])
conv = ('Ni pratar om djur och växter som kan försvinna.',
 ['Vilka hotade arter finns det i Japan?', 'Varför tror du att det är viktigt att spara gamla lantraser?',
  'Vad kan vanliga människor göra för att hjälpa hotade arter?', 'Tycker du att alla arter är lika viktiga att skydda?'])
fd(477, 'hotade-arter', 'Hotade arter', '{絶滅|ぜつめつ}のおそれのある{種|しゅ}',
   'Lär dig förklara hur man bedömer om en art är hotad och varför den genetiska variationen är viktig för att arter ska klara sig.',
   'ある{種|しゅ}に{絶滅|ぜつめつ}のおそれがあるかどうかをどう{判断|はんだん}するか、また{種|しゅ}が{生|い}き{残|のこ}るために{遺伝的|いでんてき}な{多様性|たようせい}がなぜ{大切|たいせつ}かを{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['ekologi', 'naturvård'])
