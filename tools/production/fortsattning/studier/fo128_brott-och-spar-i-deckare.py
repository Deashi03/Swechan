import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fo import *
fix('s.nervkittlande.1', explanation={
    'sv': 'Nervkittlande betyder att något är så spännande att man känner det i hela kroppen. Ordet är positivt och vanligt i recensioner av deckare och thrillrar. Det kan också användas om en match eller ett val där man inte vet vem som vinner.',
    'ja': '「nervkittlande」は、{体|からだ}{中|じゅう}で{感|かん}じるほどはらはらするという{意味|いみ}です。よい{意味|いみ}で{使|つか}い、{推理小説|すいりしょうせつ}やスリラーの{書評|しょひょう}によく{出|で}てきます。どちらが{勝|か}つかわからない{試合|しあい}や{選挙|せんきょ}についても{使|つか}えます。'})
fix('s.detektiv.1', defSv='En person som tar reda på vem som har begått ett brott och letar efter ledtrådar, ofta som privat yrke.',
    explanation={'sv': 'I många klassiska deckare är det en detektiv som tar reda på vem som är skyldig, till exempel Sherlock Holmes. I svenska deckare är det oftare en polis som gör det. Ordet privatdetektiv betyder en detektiv som man betalar själv.',
                 'ja': '{古典的|こてんてき}な{推理小説|すいりしょうせつ}では、シャーロック・ホームズのような{探偵|たんてい}が{犯人|はんにん}を{突|つ}き{止|と}めます。スウェーデンの{推理小説|すいりしょうせつ}では、{警察官|けいさつかん}がそれをすることのほうが{多|おお}いです。「privatdetektiv」は、{自分|じぶん}でお{金|かね}を{払|はら}って{頼|たの}む{私立探偵|しりつたんてい}のことです。'})
fix('s.mordvapen.1', explanation={
    'sv': 'I deckare letar polisen ofta länge efter mordvapnet, eftersom det kan finnas spår av mördaren på det. Det kan vara en kniv eller en vanlig sak som en ljusstake.',
    'ja': '{推理小説|すいりしょうせつ}では、{犯人|はんにん}の{痕跡|こんせき}が{残|のこ}っているかもしれないので、{警察|けいさつ}が{長|なが}い{間|あいだ}{凶器|きょうき}を{探|さが}すことがよくあります。ナイフのこともあれば、{燭台|しょくだい}のような{身近|みぢか}な{物|もの}のこともあります。'})
fix('s.motiv.1', explanation={
    'sv': 'Ett motiv är det som får en människa att handla, till exempel pengar, kärlek, rädsla eller avund. Polisen frågar ofta vilket motiv någon hade för ett brott. Ordet motiv kan också betyda det som en bild eller ett foto visar.',
    'ja': '「motiv」は、{人|ひと}を{行動|こうどう}させるもの、たとえばお{金|かね}、{愛|あい}、{恐|おそ}れ、ねたみなどです。{警察|けいさつ}は、{犯罪|はんざい}にどんな{動機|どうき}があったかをよく{調|しら}べます。「motiv」には、{絵|え}や{写真|しゃしん}に{写|うつ}っているもの（{題材|だいざい}）という{意味|いみ}もあります。'})
fix('s.misstänkt.1', usageNote={
    'sv': 'Ordet används också som substantiv: en misstänkt, de misstänkta.',
    'ja': '{名詞|めいし}としても{使|つか}います：en misstänkt（{容疑者|ようぎしゃ}）、de misstänkta（{容疑者|ようぎしゃ}たち）。'})
fix('s.alibi.1', explanation={
    'sv': 'Den som har alibi kan inte ha gjort det, eftersom hen var någon annanstans. Ett alibi kan vara en person som såg en, ett kvitto eller en bild från en övervakningskamera. Polisen kontrollerar alltid om ett alibi stämmer.',
    'ja': 'アリバイがある{人|ひと}は、{別|べつ}の{場所|ばしょ}にいたので、それをしたはずがありません。アリバイになるのは、その{人|ひと}を{見|み}た{人|ひと}、レシート、{監視|かんし}カメラの{映像|えいぞう}などです。{警察|けいさつ}はアリバイが{本当|ほんとう}かどうかをいつも{確|たし}かめます。'})
reading = ('Hur en deckare fungerar', [
 'En deckare börjar nästan alltid med ett brott, oftast ett mord. Någon hittar en död människa, och läsaren vill genast veta vem mördaren är. Resten av boken handlar om hur polisen eller någon annan tar reda på det.',
 'I många äldre deckare är det en detektiv som tar reda på vem som är skyldig, till exempel Sherlock Holmes. I svenska deckare är huvudpersonen oftare en kommissarie, en polis med hög tjänst som leder arbetet med svåra brott.',
 'Polisen i boken arbetar ungefär som i verkligheten. Först letar man efter mordvapnet och andra spår. Sedan pratar man med varje vittne som kan ha sett något. Snart finns det några personer som är misstänkta.',
 'För varje misstänkt person frågar sig polisen två saker. Har hen ett motiv, alltså ett skäl att begå brottet? Och har hen ett alibi, ett bevis för att hen var på en annan plats när brottet hände? Den som har ett säkert alibi kan inte vara mördaren.',
 'En bra deckare är nervkittlande ända till slutet. Författaren lägger ut falska spår, så att läsaren tror på fel person. Först i sista kapitlet får man veta sanningen.'],
 [ch('q1', 'detail', 'Vem är oftare huvudperson i svenska deckare?', ['En kommissarie', 'En detektiv', 'Ett vittne', 'Mördaren'],
     'I svenska deckare är huvudpersonen oftare en kommissarie, en polis med hög tjänst som leder arbetet med svåra brott.', 'スウェーデンの{推理小説|すいりしょうせつ}では、{主人公|しゅじんこう}は{警部|けいぶ}であることが{多|おお}いです。'),
  tf('q2', 'detail', 'Den som har ett säkert alibi kan inte vara mördaren.', True,
     'Den som har ett säkert alibi kan inte vara mördaren.', '{確|たし}かなアリバイがある{人|ひと}は、{犯人|はんにん}ではありえません。'),
  ch('q3', 'usage', 'Vilket ord passar? Skälet till att någon begår ett brott kallas …', ['motiv', 'alibi', 'mordvapen', 'vittne'],
     'Har hen ett motiv, alltså ett skäl att begå brottet?', '{犯罪|はんざい}をする{理由|りゆう}は「motiv（{動機|どうき}）」です。'),
  tf('q4', 'inference', 'I en bra deckare vet läsaren vem mördaren är redan i början.', False,
     'Först i sista kapitlet får man veta sanningen.', '{本当|ほんとう}のことがわかるのは、{最後|さいご}の{章|しょう}になってからです。'),
  ch('q5', 'inference', 'Varför lägger författaren ut falska spår?', ['För att läsaren ska tro på fel person', 'För att polisen ska hitta mordvapnet', 'För att boken ska bli kortare', 'För att vittnet ska ljuga'],
     'Författaren lägger ut falska spår, så att läsaren tror på fel person.', '{作者|さくしゃ}は、{読者|どくしゃ}が{違|ちが}う{人|ひと}を{疑|うたが}うように、{偽|にせ}の{手|て}がかりを{置|お}きます。')])
conv = ('Ni pratar om deckare och om hur man löser ett brott i en bok.',
 ['Vilken detektiv eller kommissarie från en bok eller film tycker du om?', 'Brukar du gissa vem mördaren är innan boken slutar?',
  'Varför tror du att deckare är så populära i Sverige?', 'Finns det kända deckare i Japan? Berätta om en.'])
fo(128, 'brott-och-spar-i-deckare', 'Brott och spår i deckare', '{推理小説|すいりしょうせつ}の{犯罪|はんざい}と{手|て}がかり',
   'Lär dig tala om hur en deckare är byggd och vilka personer och begrepp som brukar finnas i den.',
   '{推理小説|すいりしょうせつ}がどのように{組|く}み{立|た}てられているか、そしてよく{出|で}てくる{人物|じんぶつ}や{言葉|ことば}について{話|はな}せるようになります。',
   'B1', reading, conv, tags=['litteratur', 'böcker', 'brott'])
