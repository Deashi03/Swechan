import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from vd import *
fix('s.anmärkning.1', examples=[
    {'sv': 'Chefen hade bara en liten anmärkning på rapporten.', 'ja': '{上司|じょうし}は{報告書|ほうこくしょ}について{小|ちい}さな{指摘|してき}を{一|ひと}つしただけでした。'},
    {'sv': 'Hon fick en anmärkning för att hon kom för sent.', 'ja': '{彼女|かのじょ}は{遅刻|ちこく}したので{注意|ちゅうい}を{受|う}けました。'}])
fix('s.konstruktiv.1', synonyms=[{'senseId': 's.förbättringsförslag.1', 'relation': 'related'}], explanation={
    'sv': 'Konstruktiv beskriver något som bygger upp i stället för att bryta ner. Konstruktiv kritik säger både vad som inte fungerar och hur det kan bli bättre, ofta med en idé om vad man kan göra i stället. Den ges på ett vänligt sätt, så att den andra vill lyssna. På svenska arbetsplatser talar man ofta om att ge och ta emot konstruktiv kritik.',
    'ja': 'konstruktiv は、{壊|こわ}すのではなく{築|きず}き{上|あ}げるものを{表|あらわ}します。{建設的|けんせつてき}な{批判|ひはん}は、うまくいっていないことと、それをどうよくできるかの{両方|りょうほう}を、よく「{代|か}わりにこうしたらどうか」という{案|あん}と{一緒|いっしょ}に{伝|つた}えます。{相手|あいて}が{聞|き}きたくなるように、{感|かん}じよく{伝|つた}えます。スウェーデンの{職場|しょくば}では、{建設的|けんせつてき}な{批判|ひはん}をすることと{受|う}け{止|と}めることがよく{話題|わだい}になります。'})
fix('s.rakt-på-sak.1', explanation={
    'sv': 'Att säga något rakt på sak betyder att man går direkt till det viktiga, utan att börja med annat. När man ringer 112 är det bra att vara rakt på sak, eftersom det är bråttom. I vanliga samtal kan det ibland låta lite hårt, men många svenskar tycker om när man är rak.',
    'ja': '「rakt på sak」は、ほかの{話|はなし}から{始|はじ}めずに、すぐに{大事|だいじ}なことを{言|い}うことです。112{番|ばん}（スウェーデンの{緊急通報|きんきゅうつうほう}{番号|ばんごう}）に{電話|でんわ}するときは{急|いそ}いでいるので、{要点|ようてん}だけを{言|い}うのがよいです。ふつうの{会話|かいわ}では{少|すこ}しきつく{聞|き}こえることもありますが、はっきり{言|い}う{人|ひと}を{好|この}むスウェーデン{人|じん}も{多|おお}いです。'})
reading = ('Kenjis nya webbplats', [
 'Kenji har gjort ett förslag till företagets nya webbplats. På fredagens möte ska kollegorna säga vad de tycker. Karin leder mötet. – Vi pratar om webbplatsen, inte om Kenji, säger hon. Och kritiken ska vara konstruktiv.',
 'Johan börjar. – Jag tycker om färgerna, säger han. Men texten är svår att läsa på mobilen. Mitt förbättringsförslag är att göra texten större. Kenji skriver ner det. Han är bra på att ta kritik och blir inte sur.',
 'Sedan tar Anders ordet. – Webbplatsen ser ut som Kenjis kläder, lite tråkig, säger han och skrattar. Ingen annan skrattar. – Det där är osakligt, säger Karin. Alla måste hålla sig till saken. Har du någon anmärkning på webbplatsen?',
 'Anders tänker efter. – Ja, sidan med priser är svår att hitta, säger han. Ida nickar. – Apropå priser, säger hon, vet ni att kaffet i fikarummet har blivit dyrare? Alla börjar prata om kaffe tills Karin säger: – Nu är vi på ett sidospår igen.',
 'Till sist frågar Karin rakt på sak: – Är vi överens om att Kenji gör texten större och flyttar sidan med priser? Alla säger ja. Det är skönt när alla är överens, tänker Karin. Efter mötet tackar Kenji för de bra idéerna, och Anders säger förlåt för sitt skämt.'],
 [ch('q1', 'detail', 'Vad tycker Johan om webbplatsen?', ['Texten är svår att läsa på mobilen', 'Färgerna är fula', 'Den ser tråkig ut', 'Den är för stor'],
     'Men texten är svår att läsa på mobilen.', 'ヨハンは、スマホでは{文字|もじ}が{読|よ}みにくいと{思|おも}っています。'),
  tf('q2', 'usage', 'Kenji blir arg när Johan ger kritik på webbplatsen.', False,
     'Han är bra på att ta kritik och blir inte sur.', 'ケンジは{批判|ひはん}を{受|う}け{止|と}めるのが{上手|じょうず}で、{不機嫌|ふきげん}になりません。'),
  ch('q3', 'inference', 'Varför säger Karin att Anders är osaklig?', ['Han pratar om Kenjis kläder och inte om webbplatsen', 'Han säger att priserna är svåra att hitta', 'Han vill ha större text', 'Han kommer för sent till mötet'],
     '– Webbplatsen ser ut som Kenjis kläder, lite tråkig, säger han och skrattar.', 'アンデシュはウェブサイトではなく、ケンジの{服|ふく}について{話|はな}しているからです。'),
  ch('q4', 'usage', 'Hur byter Ida ämne?', ['Hon säger ”apropå priser”', 'Hon säger ”rakt på sak”', 'Hon frågar om alla är överens', 'Hon ger ett förbättringsförslag'],
     '– Apropå priser, säger hon, vet ni att kaffet i fikarummet har blivit dyrare?', '「{値段|ねだん}といえば」と{言|い}って、{関係|かんけい}のあるほかの{話|はなし}を{始|はじ}めます。'),
  tf('q5', 'detail', 'I slutet tycker alla samma sak om vad Kenji ska göra.', True,
     'Det är skönt när alla är överens, tänker Karin.', 'みんな「はい」と{答|こた}えているので、{意見|いけん}が{一致|いっち}しています。')])
conv = ('Du ska ge en kollega eller en vän kritik på något hen har gjort.',
 ['Hur börjar du när du ska ge kritik?', 'Hur ger du konstruktiv kritik? Ge ett exempel.',
  'Är du bra på att ta kritik? Vad är svårt?', 'Är det vanligt att säga saker rakt på sak i Japan? När?'])
vd(174, 'ge-och-ta-kritik', 'Ge och ta kritik', '{批判|ひはん}をする・{受|う}け{止|と}める',
   'Lär dig ge kritik på ett sakligt och vänligt sätt, ta emot kritik och föra tillbaka ett samtal till ämnet.',
   '{客観的|きゃっかんてき}で{感|かん}じのよい{批判|ひはん}をし、{批判|ひはん}を{受|う}け{止|と}め、{話|はなし}を{本題|ほんだい}に{戻|もど}せるようになります。',
   'B2', reading, conv, tags=['samtal', 'arbete', 'kritik'])
