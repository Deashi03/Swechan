import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from gk import *
fix('s.synonym.1', examples=[
 {'sv': '”Enkel” och ”lätt” är synonymer när de betyder att något inte är svårt.', 'ja': '「enkel」と「lätt」は、{難|むずか}しくないという{意味|いみ}では{類義語|るいぎご}です。'}])
fix('s.motsatsord.1',
 defSv='Ett ord som betyder motsatsen till ett annat ord, till exempel varm och kall.',
 defJa='ほかの{言葉|ことば}と{反対|はんたい}の{意味|いみ}を{持|も}つ{言葉|ことば}。たとえば varm（{暖|あたた}かい）と kall（{冷|つめ}たい）。')
fix('s.homonym.1', examples=[
 {'sv': '”Får” är en homonym: det kan vara ett djur eller en form av verbet få.', 'ja': '「får」は{同音異義語|どうおんいぎご}です。{動物|どうぶつ}（{羊|ひつじ}）のこともあれば、{動詞|どうし} få（もらう）の{形|かたち}のこともあります。'},
 {'sv': 'Japanskan har många homonymer, till exempel flera ord som uttalas ”kami”.', 'ja': '{日本語|にほんご}には、「かみ」と{発音|はつおん}する{複数|ふくすう}の{言葉|ことば}のように、{同音異義語|どうおんいぎご}がたくさんあります。'}])
fix('s.handling.1', examples=[
 {'sv': 'Att hjälpa en gammal man över gatan är en snäll handling.', 'ja': 'お{年寄|としよ}りの{男性|だんせい}が{道|みち}を{渡|わた}るのを{手伝|てつだ}うのは、{親切|しんせつ}な{行為|こうい}です。'}])
fix('s.handling.2',
 defSv='Ett papper med text som en myndighet, ett företag eller en person har fått eller skrivit.',
 defJa='{役所|やくしょ}や{会社|かいしゃ}、{人|ひと}が{受|う}け{取|と}ったり{書|か}いたりした、{文字|もじ}の{書|か}かれた{紙|かみ}。',
 examples=[{'sv': 'Alla handlingar om huset finns hos kommunen.', 'ja': '{家|いえ}に{関|かん}する{書類|しょるい}はすべて{市役所|しやくしょ}にあります。'}])
reading = ('Vad betyder ordet?', [
 'Ett ord kan ha flera former. Den form som står i ordboken kallas grundform, till exempel bil, springa och stor. När ordet böjs ändras ofta den sista delen, ändelsen: bil blir bilen och bilar. Ändelsen gör inte ett nytt ord, utan visar en ny form av samma ord.',
 'Ett nytt ord kan däremot byggas med ett suffix. Av verbet tvätta blir adjektivet tvättbar, som betyder att man kan tvätta något. En tvättbar jacka kan man alltså tvätta utan att den går sönder.',
 'Många ord har mer än en betydelse. Sammanhanget visar vilken betydelse som gäller. Ordet handling kan till exempel betyda något som en människa gör, men när man talar om en bok är handlingen det som händer i boken.',
 'En definition säger exakt vad ett ord betyder. I en ordbok finns en definition för varje betydelse. Ofta står där också en synonym, ett ord som betyder nästan samma sak, eller ett motsatsord, som varm och kall.',
 'Ibland ser två ord likadana ut men har helt olika betydelse. De kallas homonymer. Får kan till exempel vara ett djur, men också en form av verbet få.'],
 [ch('q1', 'detail', 'Vad visar sammanhanget?', ['Vilken betydelse som gäller', 'Vilken ändelse ordet har', 'Hur ordet låter', 'Var ordet står i ordboken'],
     'Sammanhanget visar vilken betydelse som gäller.', 'どの{意味|いみ}かは{文脈|ぶんみゃく}でわかります。'),
  ch('q2', 'usage', 'Vilket ord är ett motsatsord till ”varm”?', ['kall', 'het', 'tvättbar', 'stor'],
     'Ofta står där också en synonym, ett ord som betyder nästan samma sak, eller ett motsatsord, som varm och kall.', '「varm（{暖|あたた}かい）」の{反対語|はんたいご}は「kall（{冷|つめ}たい）」です。'),
  tf('q3', 'detail', 'En ändelse gör ett nytt ord.', False,
     'Ändelsen gör inte ett nytt ord, utan visar en ny form av samma ord.', '{語尾|ごび}は{新|あたら}しい{言葉|ことば}を{作|つく}らず、{同|おな}じ{言葉|ことば}の{別|べつ}の{形|かたち}を{示|しめ}します。'),
  tf('q4', 'inference', 'Ordet ”får” är en homonym.', True,
     'Får kan till exempel vara ett djur, men också en form av verbet få.', '「får」は{羊|ひつじ}という{意味|いみ}と、få の{形|かたち}という{意味|いみ}があり、{形|かたち}が{同|おな}じでも{意味|いみ}がまったく{違|ちが}います。'),
  ch('q5', 'usage', 'Vad är grundformen av ”bilarna”?', ['bil', 'bilen', 'bilar', 'bilarna'],
     'Den form som står i ordboken kallas grundform, till exempel bil, springa och stor.', '{辞書|じしょ}に{載|の}っている{形|かたち}「bil」が{原形|げんけい}です。')])
conv = ('Ni pratar om ord med flera betydelser och om hur man förstår nya ord.',
 ['Vilket svenskt ord med flera betydelser har varit svårt för dig?', 'Vilka homonymer finns det på japanska?',
  'Brukar du gissa ett ords betydelse av sammanhanget eller slå upp det direkt?', 'Berätta kort om handlingen i en bok eller film som du tycker om.'])
gk(75, 'ords-former-och-betydelser', 'Ords former och betydelser', '{言葉|ことば}の{形|かたち}と{意味|いみ}',
   'Lär dig skilja mellan ett ords olika former och olika betydelser, och hur sammanhanget, ordboken och ord med lika eller motsatt betydelse hjälper dig att förstå.',
   '{言葉|ことば}の{形|かたち}の{違|ちが}いと{意味|いみ}の{違|ちが}いを{区別|くべつ}し、{文脈|ぶんみゃく}や{辞書|じしょ}、{似|に}た{意味|いみ}や{反対|はんたい}の{意味|いみ}の{言葉|ことば}がどのように{理解|りかい}を{助|たす}けるかを{学|まな}びます。',
   'B1', reading, conv, tags=['språk', 'ordförråd'])
