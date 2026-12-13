import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from gk import *
fix('s.arbetsfördelning.1', explanation={
    'sv': 'Arbetsfördelning betyder hur man delar upp arbetet: vem som gör vad. En bra arbetsfördelning gör att ingen får för mycket att göra och att alla vet vad de har ansvar för. Om arbetsfördelningen är oklar kan det lätt bli fel och dålig stämning i en grupp.',
    'ja': '「arbetsfördelning」は、{仕事|しごと}をどう{分|わ}けるか、つまり{誰|だれ}が{何|なに}をするかということです。よい{分担|ぶんたん}なら、{一人|ひとり}に{仕事|しごと}が{集|あつ}まりすぎず、みんなが{自分|じぶん}の{責任|せきにん}をわかっています。{分担|ぶんたん}がはっきりしないと、グループの{中|なか}で{間違|まちが}いやいらいらが{起|お}こりやすくなります。'})
fix('s.åtgärda.1', explanation={
    'sv': 'Att åtgärda betyder att man gör något för att lösa ett problem eller laga ett fel. Ordet är formellt och används ofta av företag och kommuner: ”Vi åtgärdar felet så snart som möjligt.”',
    'ja': '「åtgärda」は、{問題|もんだい}を{解決|かいけつ}したり{不具合|ふぐあい}を{直|なお}したりするために{何|なに}かをすることです。{改|あらた}まった{言葉|ことば}で、{会社|かいしゃ}や{自治体|じちたい}がよく「できるだけ{早|はや}く{対処|たいしょ}します」と{使|つか}います。'})
fix('s.dokumentera.1', explanation={
    'sv': 'Att dokumentera ett problem betyder att man skriver ner datum, tid och vad som har hänt, eller tar bilder. Det är bra att göra innan man klagar hos den som äger huset, ett företag eller en chef, eftersom man då kan visa att problemet verkligen finns. Man kan dokumentera med papper och penna eller med mobilen.',
    'ja': '{問題|もんだい}を「dokumentera」するとは、{日付|ひづけ}・{時間|じかん}・{起|お}こったことを{書|か}き{留|と}めたり、{写真|しゃしん}を{撮|と}ったりすることです。{建物|たてもの}の{持|も}ち{主|ぬし}・{会社|かいしゃ}・{上司|じょうし}に{苦情|くじょう}を{言|い}う{前|まえ}にしておくと、{問題|もんだい}が{本当|ほんとう}にあることを{示|しめ}せるので{役|やく}に{立|た}ちます。{紙|かみ}とペンでも、スマートフォンでも{記録|きろく}できます。'})
fix('s.dokumentation.1', defSv='Det man har skrivit, ritat, tagit bilder av eller spelat in för att visa hur något var eller vad som hände.')
fix('s.instruktion.2', examples=[{'sv': 'Datorn kan följa många miljoner instruktioner varje sekund.', 'ja': 'コンピューターは{一秒|いちびょう}ごとに{何百万|なんびゃくまん}もの{命令|めいれい}を{実行|じっこう}できます。'},
                                 {'sv': 'Maskinen följer en instruktion i taget.', 'ja': 'その{機械|きかい}は{命令|めいれい}を{一|ひと}つずつ{実行|じっこう}します。'}])

reading = ('Kod som andra kan förstå', [
 'Kod skrivs för datorn, men den läses också av människor. Om koden ska vara lätt att förstå behöver den vara läsbar: den har tydliga namn och en enkel ordning. En annan hjälp är kommentarer. En kommentar är en kort text i koden som förklarar vad koden gör eller varför den ser ut som den gör. Datorn bryr sig inte om kommentarerna.',
 'Ofta behövs också dokumentation. Det är texter som förklarar hur en app fungerar och hur man använder den. Dokumentationen ligger oftast utanför koden. En del är skriven för andra programmerare, en annan del för dem som använder appen. Den senare delen liknar en bruksanvisning: den ger instruktioner, steg för steg, om hur man gör.',
 'Varför ska man dokumentera sin kod? En dag kommer någon annan att ta över arbetet. Kanske byter programmeraren jobb, eller så blir gruppen större. Utan dokumentation kan det ta veckor att förstå hur allt hänger ihop.',
 'I en grupp behöver man också en tydlig arbetsfördelning. Alla ska veta vem som gör vad. Om någon hittar en bugg ska det vara klart vem som ska åtgärda den. Annars kan samma fel bli kvar länge, eftersom alla tror att någon annan tar hand om det.'],
 [ch('q1', 'detail', 'Vem är en kommentar i koden skriven för?', ['För människor som läser koden', 'För datorn', 'För webbhotellet', 'För routern'],
     'Datorn bryr sig inte om kommentarerna.', 'コンピューターはコメントを{無視|むし}します。コメントはコードを{読|よ}む{人|ひと}のためのものです。'),
  tf('q2', 'detail', 'Dokumentationen ligger oftast inne i själva koden.', False,
     'Dokumentationen ligger oftast utanför koden.', 'ドキュメントはたいていコードの{外|そと}にあります。'),
  ch('q3', 'usage', 'Vilket ord passar? ”Koden har tydliga namn och en enkel ordning. Den är …”', ['läsbar', 'oväntad', 'ogiltig', 'tom'],
     'Om koden ska vara lätt att förstå behöver den vara läsbar: den har tydliga namn och en enkel ordning.', 'わかりやすい{名前|なまえ}とシンプルな{順序|じゅんじょ}のコードは「läsbar（{読|よ}みやすい）」です。'),
  tf('q4', 'inference', 'Bra dokumentation gör det lättare för en ny person att börja arbeta med koden.', True,
     'Utan dokumentation kan det ta veckor att förstå hur allt hänger ihop.', 'ドキュメントがないと{全体|ぜんたい}を{理解|りかい}するのに{何週間|なんしゅうかん}もかかることがあるので、よいドキュメントは{新|あたら}しい{人|ひと}の{助|たす}けになります。'),
  ch('q5', 'inference', 'Vad kan hända om arbetsfördelningen i gruppen är otydlig?', ['Ett fel kan bli kvar länge', 'Koden blir mer läsbar', 'Datorn läser kommentarerna', 'Alla får mindre att göra'],
     'Annars kan samma fel bli kvar länge, eftersom alla tror att någon annan tar hand om det.', '{誰|だれ}もがほかの{人|ひと}が{対処|たいしょ}すると{思|おも}うので、{同|おな}じエラーが{長|なが}く{残|のこ}ることがあります。')])
conv = ('Ni pratar om instruktioner, bruksanvisningar och hur man lämnar över ett arbete till någon annan.',
 ['Läser du bruksanvisningen innan du börjar använda något nytt? Varför eller varför inte?', 'Har du tagit över ett arbete efter någon annan? Vad hade du behövt veta?',
  'Hur fungerar arbetsfördelningen hemma hos dig eller i en grupp som du är med i?', 'Vad gör en instruktion lätt eller svår att följa?'])
gk(110, 'kommentarer-och-dokumentation', 'Kommentarer och dokumentation', 'コメントとドキュメント',
   'Lär dig förklara hur man gör kod lätt att förstå för andra, vad dokumentation är till för och varför en tydlig arbetsfördelning hjälper en grupp.',
   'ほかの{人|ひと}にとってわかりやすいコードの{書|か}き{方|かた}、ドキュメントの{役割|やくわり}、そしてはっきりした{仕事|しごと}の{分担|ぶんたん}がグループの{助|たす}けになる{理由|りゆう}を{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['programmering', 'teknik', 'arbete'])
