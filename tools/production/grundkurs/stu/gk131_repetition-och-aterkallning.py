import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from gk import *
fix('s.om-och-om-igen.1', examples=[{'sv': 'Hon läser de nya orden om och om igen.', 'ja': '{彼女|かのじょ}は{新|あたら}しい{単語|たんご}を{何度|なんど}も{何度|なんど}も{読|よ}みます。'}])
fix('s.återkalla.2', explanation={
 'sv': 'Att återkalla något i minnet betyder att man själv tar fram något som man har lärt sig, utan att titta. Det är en formell betydelse som man ofta möter i texter om minnet och om hur man lär sig. Att återkalla är svårare än att bara läsa igen, men därför lär man sig mer. Ordet har också en annan betydelse: att ta tillbaka ett beslut eller ett tillstånd.',
 'ja': '「återkalla」のこの{意味|いみ}は、{見|み}ないで、{学|まな}んだことを{自分|じぶん}で{記憶|きおく}から{取|と}り{出|だ}すことです。{記憶|きおく}や{学|まな}び{方|かた}についての{文章|ぶんしょう}でよく{見|み}る、かたい{言|い}い{方|かた}です。もう{一度|いちど}{読|よ}むより{難|むずか}しいですが、だからこそよく{身|み}につきます。この{言葉|ことば}には、{決定|けってい}や{許可|きょか}を{取|と}り{消|け}すという{別|べつ}の{意味|いみ}もあります。'})
fix('s.återkalla.3', examples=[
 {'sv': 'Företaget återkallar en leksak som kan vara farlig för barn.', 'ja': 'その{会社|かいしゃ}は、{子|こ}どもにとって{危険|きけん}かもしれないおもちゃを{回収|かいしゅう}しています。'},
 {'sv': 'Bilarna återkallades på grund av ett fel.', 'ja': 'その{車|くるま}は{欠陥|けっかん}のためにリコールされました。'}])
fix('s.sitta-i-ryggmärgen.1', examples=[
 {'sv': 'Rörelserna sitter i ryggmärgen efter tio år av övning.', 'ja': '10{年|ねん}も{練習|れんしゅう}すれば、{動|うご}きが{体|からだ}にしみつきます。'},
 {'sv': 'Hur man cyklar sitter i ryggmärgen.', 'ja': '{自転車|じてんしゃ}の{乗|の}り{方|かた}は{体|からだ}が{覚|おぼ}えています。'}],
 explanation={
 'sv': 'När något sitter i ryggmärgen kan man det så bra att kroppen gör det av sig själv, utan att man behöver tänka. Man säger det om sådant som man har övat mycket, till exempel att cykla, köra bil eller spela piano. Uttrycket är vardagligt.',
 'ja': '「sitta i ryggmärgen（{脊髄|せきずい}に{入|はい}っている）」は、{考|かんが}えなくても{体|からだ}が{自然|しぜん}に{動|うご}くほど、よくできるということです。{自転車|じてんしゃ}・{車|くるま}の{運転|うんてん}・ピアノなど、たくさん{練習|れんしゅう}したことについて{使|つか}います。くだけた{言|い}い{方|かた}です。'})
reading = ('Oskar slutar glömma', [
 'Oskar pluggade mycket kvällen före varje prov, men efter några veckor hade han glömt bort nästan allt. – Det är glömskekurvan, säger hans vän Ida. Om man inte repeterar glömmer man det mesta redan de första dagarna.',
 'Ida visar hur hon gör. Hon går igenom sina anteckningar samma dag, igen efter en vecka och igen efter en månad. – Repetition med jämna mellanrum är bättre än att läsa allt om och om igen kvällen före provet, säger hon.',
 'Men det viktigaste är att testa sig själv. Ida stänger boken och försöker återkalla det som hon har läst. Hon svarar på instuderingsfrågorna och tittar i facit först efteråt. Varje gång hon tar fram något ur minnet blir kunskapen starkare.',
 'Ida har ett knep till. När hon läser en text om historia gör hon en inre bild av det som händer. Hon ser personerna och platserna framför sig, nästan som i en film. Bilden gör det lättare att hitta fakta igen på provet.',
 'Oskar övar nu de svåraste orden lite varje dag, tills de sitter i ryggmärgen. Före sommaren vill han repetera allt en sista gång. Nu kommer han ihåg mycket mer än förut.'],
 [ch('q1', 'detail', 'Varför glömde Oskar bort nästan allt?', ['Han pluggade bara kvällen före provet', 'Han pluggade varje dag', 'Han hade ingen bok', 'Han var sjuk'],
     'Oskar pluggade mycket kvällen före varje prov, men efter några veckor hade han glömt bort nästan allt.', '{試験|しけん}の{前|まえ}の{晩|ばん}だけたくさん{勉強|べんきょう}していたからです。'),
  ch('q2', 'detail', 'När går Ida igenom sina anteckningar?', ['Samma dag, efter en vecka och efter en månad', 'Bara kvällen före provet', 'En gång om året', 'Varje timme'],
     'Hon går igenom sina anteckningar samma dag, igen efter en vecka och igen efter en månad.', 'その{日|ひ}、{一週間後|いっしゅうかんご}、{一|いっ}か{月後|げつご}に{見直|みなお}します。'),
  ch('q3', 'usage', 'Vad betyder det att återkalla något, som Ida gör?', ['Att ta fram det ur minnet utan att titta', 'Att läsa det igen i boken', 'Att skriva av det', 'Att fråga en lärare'],
     'Ida stänger boken och försöker återkalla det som hon har läst.', 'イダは{本|ほん}を{閉|と}じて、{読|よ}んだことを{記憶|きおく}から{思|おも}い{出|だ}そうとします。'),
  tf('q4', 'usage', 'När Ida gör en inre bild ser hon det som händer framför sig.', True,
     'Hon ser personerna och platserna framför sig, nästan som i en film.', '{登場人物|とうじょうじんぶつ}や{場所|ばしょ}を、{映画|えいが}のように{頭|あたま}の{中|なか}に{思|おも}い{浮|う}かべます。'),
  tf('q5', 'inference', 'Idas sätt att plugga hjälpte inte Oskar.', False,
     'Nu kommer han ihåg mycket mer än förut.', 'オスカルは{今|いま}、{前|まえ}よりずっとよく{覚|おぼ}えています。')])
conv = ('Ni pratar om hur man repeterar för att komma ihåg.',
 ['Hur ofta repeterar du det som du har lärt dig?', 'Brukar du testa dig själv? Hur?',
  'Vad kan du så bra att det sitter i ryggmärgen?', 'Gör du inre bilder när du läser? Ge ett exempel.'])
gk(131, 'repetition-och-aterkallning', 'Repetition och återkallning', '{復習|ふくしゅう}と{想起|そうき}',
   'Lär dig ord för hur man repeterar och tränar minnet, så att du kan berätta varför det hjälper att repetera ofta och att testa dig själv.',
   'どのように{復習|ふくしゅう}し{記憶|きおく}を{鍛|きた}えるかを{表|あらわ}す{言葉|ことば}を{学|まな}び、なぜ{何度|なんど}も{復習|ふくしゅう}したり{自分|じぶん}でテストしたりすると{役立|やくだ}つのかを{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['utbildning', 'studieteknik', 'minne'])
