import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from gk import *
fix('s.grammatik.1', explanation={
 'sv': 'Grammatik är reglerna för hur ett språk fungerar, till exempel hur man böjer ord och i vilken ordning orden står. Varje språk har sin egen grammatik: på svenska står verbet tidigt i meningen, men på japanska står det sist.',
 'ja': '{文法|ぶんぽう}とは、{言葉|ことば}の{形|かたち}の{変|か}え{方|かた}や{語順|ごじゅん}など、{言語|げんご}のしくみについての{決|き}まりです。{言語|げんご}にはそれぞれ{独自|どくじ}の{文法|ぶんぽう}があります。スウェーデン{語|ご}では{動詞|どうし}が{文|ぶん}の{早|はや}い{位置|いち}に{来|き}ますが、{日本語|にほんご}では{最後|さいご}に{来|き}ます。'})
fix('s.konjunktion.1',
 defSv='I matematik: två meningar som kopplas ihop med ”och”. Det hela är sant bara om båda delarna är sanna.',
 defJa='{数学|すうがく}で、{二|ふた}つの{文|ぶん}を「かつ」で{結|むす}んだもの。{両方|りょうほう}が{真|しん}のときだけ{全体|ぜんたい}が{真|しん}になる。')
reading = ('Ord i grupper', [
 'Ett språk består av ord, och grammatik är reglerna för hur orden används. För att tala om grammatik delar man in orden i grupper. En sådan grupp kallas en ordklass. Ord i samma ordklass fungerar på samma sätt i en mening.',
 'Ett substantiv är ett ord för en sak, en person, ett djur eller en idé, till exempel bok, lärare och glädje. Ett verb säger vad någon gör eller vad som händer: läsa, skriva, regna. Ett adjektiv beskriver hur något är, till exempel stor, ny eller svår. I meningen ”Studenten läser en svår bok” är studenten och bok substantiv, läser är ett verb och svår är ett adjektiv.',
 'Ett adverb säger hur, när eller var något händer. Många adverb slutar på -t, som snabbt och tydligt, men också ofta, i dag och hemma är adverb. Ett pronomen står i stället för ett substantiv eller ett namn. Man skriver hellre ”hon” än ”Sara” många gånger efter varandra.',
 'En preposition är ett litet ord som står före ett substantiv och visar var något är eller hur saker hänger ihop, till exempel på, i och under. Boken ligger på bordet, och väskan står under stolen. En konjunktion kopplar ihop ord eller delar av en mening. De vanligaste är och, men och eller.',
 'Japanska har också ordklasser, men de fungerar inte alltid på samma sätt. På japanska står små ord efter substantivet, medan svenskan har prepositioner före. Därför är det bra att lära sig ordklassen samtidigt som man lär sig ett nytt svenskt ord.'],
 [ch('q1', 'detail', 'Vad gör en konjunktion?', ['Den kopplar ihop ord eller delar av en mening', 'Den beskriver hur något är', 'Den står i stället för ett namn', 'Den visar var något är'],
     'En konjunktion kopplar ihop ord eller delar av en mening.', '{接続詞|せつぞくし}は、{言葉|ことば}や{文|ぶん}の{部分|ぶぶん}をつなぎます。'),
  ch('q2', 'usage', 'Vilket ord är ett adjektiv i meningen ”Studenten läser en svår bok”?', ['Svår', 'Läser', 'Studenten', 'Bok'],
     'I meningen ”Studenten läser en svår bok” är studenten och bok substantiv, läser är ett verb och svår är ett adjektiv.',
     '「svår（{難|むずか}しい）」は{本|ほん}がどんなふうかを{表|あらわ}すので、{形容詞|けいようし}です。'),
  tf('q3', 'detail', 'Alla adverb slutar på -t.', False,
     'Många adverb slutar på -t, som snabbt och tydligt, men också ofta, i dag och hemma är adverb.',
     '-t で{終|お}わる{副詞|ふくし}は{多|おお}いですが、ofta、i dag、hemma のようにそうでない{副詞|ふくし}もあります。'),
  tf('q4', 'inference', 'I meningen ”Hon läser ofta” står ”hon” i stället för ett namn.', True,
     'Ett pronomen står i stället för ett substantiv eller ett namn.',
     '「hon（{彼女|かのじょ}）」は{代名詞|だいめいし}で、{名前|なまえ}の{代|か}わりに{使|つか}われています。'),
  ch('q5', 'usage', 'Vilket ord är en preposition?', ['Under', 'Snabbt', 'Hon', 'Men'],
     'En preposition är ett litet ord som står före ett substantiv och visar var något är eller hur saker hänger ihop, till exempel på, i och under.',
     '「under（〜の{下|した}に）」は{名詞|めいし}の{前|まえ}に{置|お}いて{場所|ばしょ}を{示|しめ}すので、{前置詞|ぜんちし}です。')])
conv = ('Ni pratar om grammatik och om skillnader mellan svenska och japanska.',
 ['Vilken ordklass tycker du är svårast på svenska?', 'Vilka japanska ord motsvarar de svenska prepositionerna?',
  'Hur brukar du lära dig att böja nya verb?', 'Tycker du att grammatik är roligt eller tråkigt? Varför?'])
gk(1, 'ordklasser', 'Ordklasser', '{品詞|ひんし}',
   'Lär dig vad de vanligaste ordklasserna heter på svenska, hur man känner igen dem i en mening och hur de skiljer sig från japanskans.',
   'スウェーデン{語|ご}のおもな{品詞|ひんし}の{名前|なまえ}と、{文|ぶん}の{中|なか}での{見分|みわ}け{方|かた}、そして{日本語|にほんご}の{品詞|ひんし}との{違|ちが}いを{学|まな}びます。',
   'B1', reading, conv, tags=['språk', 'grammatik'])
