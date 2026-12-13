import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from gk import *
fix('s.rättelse.1', explanation={
 'sv': 'En rättelse görs när något är fel, till exempel en siffra som inte stämmer eller ett namn som är felstavat. En myndighet får rätta ett beslut som har ett tydligt fel, till exempel ett skrivfel eller ett fel i en summa. Tidningar skriver en rättelse när de har skrivit något som inte stämmer.',
 'ja': '「rättelse（{訂正|ていせい}）」は、{数字|すうじ}の{誤|あやま}りや{名前|なまえ}のつづりの{間違|まちが}いなどを{直|なお}すことです。{役所|やくしょ}は、{書|か}き{間違|まちが}いや{計算|けいさん}の{誤|あやま}りなど、{明|あき}らかな{誤|あやま}りのある{決定|けってい}を{訂正|ていせい}できます。{新聞|しんぶん}も、{事実|じじつ}と{違|ちが}うことを{書|か}いたときに{訂正|ていせい}を{載|の}せます。'})
fix('s.lokal.2', explanation={
 'sv': 'Lokal betyder att något hör till en viss plats, till exempel en stad, en by eller en kommun. Man talar om lokala nyheter, lokala politiker och lokala beslut. Om något gäller ett större område, till exempel en region eller hela landet, är det inte lokalt.',
 'ja': '「lokal」は、{市|し}や{村|むら}、{自治体|じちたい}など、ある{場所|ばしょ}に{属|ぞく}することを{表|あらわ}します。「{地元|じもと}のニュース」「{地元|じもと}の{政治家|せいじか}」「{地域|ちいき}の{決定|けってい}」のように{使|つか}います。レギオンや{国|くに}{全体|ぜんたい}のような、もっと{広|ひろ}い{地域|ちいき}に{関|かか}わることは「lokal」ではありません。'},
 usageNote={'sv': 'Lokal gäller en ort eller en kommun, inte ett större område som en region eller hela landet.',
            'ja': '「lokal」は{町|まち}や{市町村|しちょうそん}に{関|かか}わることで、レギオンや{国|くに}{全体|ぜんたい}のような{広|ひろ}い{地域|ちいき}には{使|つか}いません。'})
fix('s.lokal.1', examples=[
 {'sv': 'En kräm ger en lokal behandling.', 'ja': 'クリームは{局所|きょくしょ}の{治療|ちりょう}になります。'},
 {'sv': 'Medicinen verkar lokalt i ögat.', 'ja': 'その{薬|くすり}は{目|め}だけに{局所的|きょくしょてき}に{効|き}きます。'}])
fix('s.rikstäckande.1', explanation={
 'sv': 'Rikstäckande betyder att något täcker hela riket, alltså hela landet. En rikstäckande tidning eller radio kan läsas eller höras överallt i Sverige. Motsatsen är lokal, som bara gäller en del av landet.',
 'ja': '「rikstäckande」は、{国|くに}{全体|ぜんたい}をカバーしているという{意味|いみ}です。{全国|ぜんこく}{向|む}けの{新聞|しんぶん}やラジオは、スウェーデンのどこでも{読|よ}んだり{聞|き}いたりできます。{反対|はんたい}は「lokal（{地元|じもと}の）」で、{国|くに}の{一部|いちぶ}だけに{関係|かんけい}するものです。'})
reading = ('När lokaltidningen gör fel', [
 'Lokaltidningen i en liten stad skriver mest lokalnyheter: om skolor, vägar, butiker och föreningar. Inrikesnyheter och nyheter från andra länder läser folk oftare i de rikstäckande tidningarna eller ser på tv. Men den lokala tidningen vet mest om det som händer nära läsarna.',
 'En dag skriver tidningen om en ny simhall. På grund av ett tryckfel står det att en biljett kostar 800 kronor i stället för 80. Många läsare ringer och undrar. Dagen efter skriver tidningen en rättelse.',
 'På nätet är det lättare. Där kan redaktionen korrigera felet direkt. Men tidningen skriver ändå i slutet av texten vad som var fel och när det ändrades. Läsarna ska kunna se att texten har ändrats.',
 'Ibland är texten inte fel, men den kan förstås på två sätt. I en artikel stod det att ”skolan stänger”. Många trodde att skolan skulle stänga för alltid, men den skulle bara vara stängd under sommaren. Då skrev tidningen ett förtydligande.',
 'Det händer också, men mycket sällan, att en tidning avpublicerar en text från nätet. Det gör man bara om texten var helt fel eller skadade någon. Oftast är det bättre att rätta texten och låta den stå kvar.'],
 [ch('q1', 'detail', 'Vad skriver lokaltidningen mest om?', ['Lokalnyheter', 'Inrikesnyheter', 'Nyheter från andra länder', 'Sport i hela landet'],
     'Lokaltidningen i en liten stad skriver mest lokalnyheter: om skolor, vägar, butiker och föreningar.', '{地元紙|じもとし}は、{学校|がっこう}や{道路|どうろ}、{店|みせ}、{団体|だんたい}など、{地元|じもと}のニュースを{主|おも}に{書|か}きます。'),
  ch('q2', 'usage', 'Vad gör tidningen dagen efter tryckfelet?', ['Den skriver en rättelse', 'Den avpublicerar hela tidningen', 'Den skriver ett förtydligande', 'Den ringer till alla läsare'],
     'Dagen efter skriver tidningen en rättelse.', '{翌日|よくじつ}、{新聞|しんぶん}は{訂正|ていせい}を{載|の}せます。'),
  tf('q3', 'inference', 'Tidningen ändrar texter på nätet utan att säga det till läsarna.', False,
     'Läsarna ska kunna se att texten har ändrats.', '{読者|どくしゃ}が、{記事|きじ}が{直|なお}されたことをわかるようにしています。'),
  tf('q4', 'usage', 'Tidningen skrev ett förtydligande, eftersom texten kunde förstås på två sätt.', True,
     'Ibland är texten inte fel, men den kan förstås på två sätt.', '{記事|きじ}は{間違|まちが}っていませんでしたが、{二通|ふたとお}りに{理解|りかい}できたので、{補足説明|ほそくせつめい}を{書|か}きました。'),
  ch('q5', 'detail', 'När avpublicerar en tidning en text?', ['När den var helt fel eller skadade någon', 'När den har ett tryckfel', 'När den är gammal', 'När läsarna inte tycker om den'],
     'Det gör man bara om texten var helt fel eller skadade någon.', '{記事|きじ}がまったく{間違|まちが}っていたか、{誰|だれ}かを{傷|きず}つけた{場合|ばあい}だけです。')])
conv = ('Ni pratar om lokala och rikstäckande nyheter och om fel i tidningar.',
 ['Läser du en lokaltidning eller lokalnyheter på nätet? Varför eller varför inte?', 'Vilka rikstäckande tidningar eller nyhetsprogram finns i Japan?',
  'Har du sett en rättelse i en tidning? Vad handlade den om?', 'Tycker du att en tidning ska få avpublicera en text? När?'])
gk(188, 'lokala-nyheter-och-rattelser', 'Lokala nyheter och rättelser', '{地元|じもと}のニュースと{訂正|ていせい}',
   'Lär dig skilja mellan lokala och rikstäckande nyheter, och förklara vad en tidning gör när den har skrivit något fel eller otydligt.',
   '{地元|じもと}のニュースと{全国|ぜんこく}のニュースを{区別|くべつ}し、{新聞|しんぶん}が{間違|まちが}ったことやわかりにくいことを{書|か}いたときにどうするのかを{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['medier', 'nyheter', 'journalistik'])
