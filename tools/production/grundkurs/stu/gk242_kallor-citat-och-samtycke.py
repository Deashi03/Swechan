import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from gk import *
fix('s.trovärdig.1', usageNote={
 'sv': 'Trovärdig handlar om att man kan tro på det som sägs. En överdriven recension, eller en som ett företag har betalat för, är ofta mindre trovärdig. En recension från någon som verkligen har köpt varan är ofta mer trovärdig.',
 'ja': '「trovärdig」は、{言|い}われていることを{信|しん}じられるかどうかです。{大|おお}げさなレビューや、{会社|かいしゃ}がお{金|かね}を{払|はら}って{書|か}かせたレビューは、あまり{信用|しんよう}できないことが{多|おお}いです。{実際|じっさい}に{商品|しょうひん}を{買|か}った{人|ひと}のレビューは{信用|しんよう}しやすいことが{多|おお}いです。'})
# sponsrad och verifierad är okända på vägen: länkas i stället för att nämnas (K5)
fix('s.trovärdig.1', synonyms=[{'senseId': 's.seriös.1', 'relation': 'near'}, {'senseId': 's.sponsrad.1', 'relation': 'related'}, {'senseId': 's.verifierad.1', 'relation': 'related'}])
fix('s.fotnot.1', explanation={
 'sv': 'En fotnot används för att visa källor eller för extra förklaringar som inte passar i texten. I texten står en liten siffra högt upp, och samma siffra finns längst ner på sidan. Fotnoter är vanliga i historia och i texter om lagar.',
 'ja': '{脚注|きゃくちゅう}は、{出典|しゅってん}の{表示|ひょうじ}や、{本文|ほんぶん}に{入|い}れにくい{補足|ほそく}の{説明|せつめい}に{使|つか}います。{本文|ほんぶん}に{小|ちい}さな{数字|すうじ}を{上|うえ}のほうに{書|か}き、{同|おな}じ{数字|すうじ}をページのいちばん{下|した}に{書|か}きます。{歴史|れきし}や{法律|ほうりつ}についての{文章|ぶんしょう}でよく{使|つか}われます。'})
fix('s.avidentifiera.1', explanation={
 'sv': 'När man avidentifierar uppgifter tar man bort namn, personnummer, adresser och annat som kan visa vem någon är. Ofta får personerna nya namn eller nummer i stället. På så sätt kan forskarna använda uppgifterna utan att någon får veta vilka deltagarna är.',
 'ja': '「avidentifiera」するときは、{名前|なまえ}、{個人番号|こじんばんごう}、{住所|じゅうしょ}など、{誰|だれ}なのかがわかる{情報|じょうほう}を{消|け}します。かわりに{新|あたら}しい{名前|なまえ}や{番号|ばんごう}をつけることがよくあります。こうすれば、{参加者|さんかしゃ}が{誰|だれ}なのかを{誰|だれ}にも{知|し}られずに、{研究者|けんきゅうしゃ}が{情報|じょうほう}を{使|つか}えます。'})
fix('s.avidentifiera.1', examples=[
 {'sv': 'Alla svar avidentifieras innan de publiceras.', 'ja': 'すべての{回答|かいとう}は、{発表|はっぴょう}される{前|まえ}に{匿名化|とくめいか}されます。'},
 {'sv': 'Uppgifterna avidentifierades innan forskarna fick läsa dem.', 'ja': '{研究者|けんきゅうしゃ}が{読|よ}む{前|まえ}に、{情報|じょうほう}は{匿名化|とくめいか}されました。'}])
fix('s.konfidentiell.1', examples=[
 {'sv': 'Samtalet är konfidentiellt.', 'ja': 'この{話|はなし}は{内密|ないみつ}です。'},
 {'sv': 'Allt du berättar för läkaren behandlas konfidentiellt.', 'ja': '{医者|いしゃ}に{話|はな}すことはすべて{内密|ないみつ}に{扱|あつか}われます。'}],
 explanation={
 'sv': 'Konfidentiell betyder att något ska stanna mellan dem som är med. Ordet används både i arbetslivet och i privatlivet, till exempel om ett möte, ett samtal eller ett dokument. Det är inte ett ord från lagen, utan säger mer hur man ska behandla informationen.',
 'ja': '「konfidentiell」は、{関係者|かんけいしゃ}の{間|あいだ}だけにとどめておくべきだという{意味|いみ}です。{会議|かいぎ}、{話|はな}し{合|あ}い、{書類|しょるい}などについて、{仕事|しごと}でも{私生活|しせいかつ}でも{使|つか}います。{法律用語|ほうりつようご}ではなく、{情報|じょうほう}をどう{扱|あつか}うべきかを{表|あらわ}す{言葉|ことば}です。'})
reading = ('Lisas uppsats', [
 'Lisa skriver en uppsats om hur studenter använder mobilen när de pluggar. Hon har läst mycket, men allt som hon har läst är inte lika trovärdigt. En tidningsartikel om en studie är en andrahandskälla. Det kan ha blivit fel när journalisten skrev om studien. Därför letar Lisa upp själva studien och läser den.',
 'När Lisa använder en annan forskares idé måste hon referera till källan. Om hon tar med exakt samma ord som forskaren, sätter hon dem inom citattecken. Hennes universitet vill att man skriver källorna i fotnoter längst ner på sidan. Sist i uppsatsen kommer en källförteckning med alla böcker och artiklar.',
 'Lisa vill också intervjua tio studenter. Innan intervjuerna börjar berättar hon vad studien handlar om och att de kan sluta när de vill. Alla ger ett informerat samtycke.',
 'Under intervjuerna får Lisa veta många personuppgifter, till exempel namn och ålder. Dem måste hon vara försiktig med. Innan hon skriver om intervjuerna avidentifierar hon dem. Studenterna får nya namn, och ingen ska kunna veta vem som har sagt vad.',
 'En student berättar om något mycket personligt. – Det här är konfidentiellt, säger hon. Lisa lovar att inte skriva om det i uppsatsen.'],
 [ch('q1', 'inference', 'Varför läser Lisa själva studien och inte bara tidningsartikeln?', ['Det kan ha blivit fel i tidningsartikeln', 'Tidningsartikeln är för lång', 'Studien är lättare att läsa', 'Hennes lärare har skrivit studien'],
     'Det kan ha blivit fel när journalisten skrev om studien.', '{記者|きしゃ}が{研究|けんきゅう}について{書|か}いたときに、{間違|まちが}いが{生|う}まれたかもしれないからです。'),
  ch('q2', 'usage', 'Vad gör Lisa när hon tar med exakt samma ord som en forskare?', ['Hon sätter dem inom citattecken', 'Hon skriver dem i en fotnot', 'Hon tar bort dem', 'Hon avidentifierar dem'],
     'Om hon tar med exakt samma ord som forskaren, sätter hon dem inom citattecken.', '{研究者|けんきゅうしゃ}と{同|おな}じ{言葉|ことば}をそのまま{使|つか}うときは、{引用符|いんようふ}で{囲|かこ}みます。'),
  tf('q3', 'detail', 'Källförteckningen står först i uppsatsen.', False,
     'Sist i uppsatsen kommer en källförteckning med alla böcker och artiklar.', '{参考文献一覧|さんこうぶんけんいちらん}は{論文|ろんぶん}の{最後|さいご}にあります。'),
  ch('q4', 'usage', 'Vad gör Lisa när hon avidentifierar intervjuerna?', ['Hon ger studenterna nya namn', 'Hon skriver ner allt som de säger', 'Hon frågar om de vill vara med', 'Hon tar bort intervjuerna'],
     'Studenterna får nya namn, och ingen ska kunna veta vem som har sagt vad.', '{学生|がくせい}たちには{新|あたら}しい{名前|なまえ}がつけられ、{誰|だれ}が{何|なに}を{言|い}ったのかわからないようにします。'),
  tf('q5', 'detail', 'Lisa skriver om det som studenten berättade konfidentiellt.', False,
     'Lisa lovar att inte skriva om det i uppsatsen.', 'リサはそのことを{論文|ろんぶん}に{書|か}かないと{約束|やくそく}します。')])
conv = ('Ni pratar om hur man använder källor och tar hand om deltagare i en studie.',
 ['Hur visar man källor i uppsatser på japanska universitet?', 'Hur tar du reda på om en källa är trovärdig?',
  'Varför är informerat samtycke viktigt?', 'Vilka personuppgifter tycker du är mest känsliga?'])
gk(242, 'kallor-citat-och-samtycke', 'Källor, citat och samtycke', '{出典|しゅってん}、{引用|いんよう}、{同意|どうい}',
   'Lär dig hur man visar sina källor i en uppsats, och hur man skyddar dem som är med i en studie.',
   '{論文|ろんぶん}で{出典|しゅってん}をどのように{示|しめ}すのか、そして{研究|けんきゅう}に{参加|さんか}する{人|ひと}たちをどのように{守|まも}るのかを{学|まな}びます。',
   'B2', reading, conv, tags=['utbildning', 'forskning', 'källor'])
