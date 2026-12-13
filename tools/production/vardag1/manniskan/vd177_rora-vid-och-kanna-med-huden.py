import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from vd import *
fix('s.beröring.1', explanation={
    'sv': 'Beröring betyder att någon eller något rör vid en, till exempel en hand på armen eller att någon kramar en. Huden kan känna även en mycket lätt beröring. Man vet att människor, särskilt små barn, mår bättre av vänlig beröring. Man använder ordet också i vården, till exempel att en sjuk person är känslig för beröring.',
    'ja': '「beröring」は、{腕|うで}に{手|て}を{置|お}く、ハグするなど、{誰|だれ}かや{何|なに}かが{自分|じぶん}に{触|ふ}れることです。{皮膚|ひふ}はとても{軽|かる}く{触|ふ}れられただけでも{感|かん}じることができます。{人|ひと}、{特|とく}に{小|ちい}さな{子|こ}どもは、やさしく{触|ふ}れられると{気持|きも}ちが{安定|あんてい}します。{医療|いりょう}でも、「{病人|びょうにん}が{触|ふ}れられることに{敏感|びんかん}だ」のように{使|つか}います。'})
fix('s.hörselgång.1', defSv='Den smala gången från örat in i huvudet.',
    defJa='{耳|みみ}の{穴|あな}から{頭|あたま}の{中|なか}へ{続|つづ}く{細|ほそ}い{通|とお}り{道|みち}。',
    explanation={
    'sv': 'Hörselgången är det lilla röret som går från örat in i huvudet, fram till ett tunt skinn längst in. Den är ungefär två och en halv centimeter lång. Där bildas något gult och mjukt som skyddar örat. Läkare säger att man inte ska rengöra hörselgången med bomullspinnar, eftersom man kan trycka in det längre och skada örat.',
    'ja': '「hörselgång」は、{耳|みみ}から{頭|あたま}の{中|なか}へ、{奥|おく}の{薄|うす}い{膜|まく}まで{続|つづ}く{小|ちい}さな{管|くだ}です。{長|なが}さは{約|やく}2.5センチです。そこでは{耳|みみ}を{守|まも}る、{黄色|きいろ}くてやわらかいもの（{耳垢|みみあか}）がつくられます。{綿棒|めんぼう}でそれを{奥|おく}へ{押|お}し{込|こ}んで{耳|みみ}を{傷|きず}つけることがあるので、{外耳道|がいじどう}を{綿棒|めんぼう}で{掃除|そうじ}しないようにと{医者|いしゃ}は{言|い}います。'})
reading = ('En dag med Albin', [
 'Karin har en son, Albin, som är fyra år. Varje morgon kramar hon honom när han vaknar. Albin är väldigt kittlig under fötterna, så ibland kittlar hon honom lite, och då skrattar han högt.',
 'Det är vinter, och efter frukost går de till parken. Albin leker i snön utan vantar. Efter en stund kommer han till Karin. – Mamma, jag känner inte mina fingrar! – Du har ingen känsel i dem för att de är så kalla, säger Karin och håller hans händer i sina.',
 'På vägen hem möter de en stor, snäll hund. – Får jag klappa den? frågar Albin. – Ja, men du ska inte röra vid öronen, säger ägaren. Det tycker han inte om.',
 'På kvällen har Albin ont i örat och kan inte sova. Karin sitter hos honom och smeker hans hår. Hon vet att han blir lugn av hennes beröring.',
 'Nästa dag går de till vårdcentralen. Läkaren tittar in i hörselgången med en liten lampa. När hon försiktigt berör örat säger Albin att det gör ont. – Det är lite rött där inne, men det går snart över, säger läkaren.'],
 [ch('q1', 'detail', 'Var är Albin kittlig?', ['Under fötterna', 'På magen', 'På ryggen', 'Under armarna'],
     'Albin är väldigt kittlig under fötterna, så ibland kittlar hon honom lite, och då skrattar han högt.', 'アルビンは{足|あし}の{裏|うら}がとてもくすぐったがりです。'),
  tf('q2', 'inference', 'Albin känner inte sina fingrar för att han har leksaker i händerna.', False,
     '– Du har ingen känsel i dem för att de är så kalla, säger Karin och håller hans händer i sina.', '{手袋|てぶくろ}なしで{雪|ゆき}で{遊|あそ}んで{指|ゆび}が{冷|つめ}たくなったので、{感覚|かんかく}がないのです。'),
  ch('q3', 'usage', 'Vad säger ägaren om hunden?', ['Att Albin inte ska röra vid öronen', 'Att Albin inte får klappa den', 'Att hunden är farlig', 'Att hunden är kittlig'],
     '– Ja, men du ska inte röra vid öronen, säger ägaren.', '{飼|か}い{主|ぬし}は、{耳|みみ}には{触|さわ}らないでと{言|い}います。'),
  tf('q4', 'detail', 'Karin smeker Albins hår när han inte kan sova.', True,
     'Karin sitter hos honom och smeker hans hår.', 'カリンはアルビンのそばに{座|すわ}って、{髪|かみ}をなでます。'),
  ch('q5', 'detail', 'Hur tittar läkaren in i örat?', ['Med en liten lampa', 'Med en spegel', 'Med en telefon', 'Med två fingrar'],
     'Läkaren tittar in i hörselgången med en liten lampa.', '{医師|いし}は{小|ちい}さなライトで{外耳道|がいじどう}の{中|なか}を{見|み}ます。')])
conv = ('Ni pratar om beröring i vardagen.',
 ['Kramar man varandra när man ses i Japan? Och i Sverige?', 'Är du kittlig? Var?',
  'Vad gör du för att trösta ett barn som inte kan sova?', 'Tycker du om att klappa djur? Vilka?'])
vd(177, 'rora-vid-och-kanna-med-huden', 'Röra vid och känna med huden', '{肌|はだ}で{触|ふ}れて{感|かん}じる',
   'Lär dig berätta hur man rör vid någon på olika sätt, och prata om hur det känns i huden.',
   'いろいろな{触|ふ}れ{方|かた}を{言|い}い{表|あらわ}し、{肌|はだ}でどう{感|かん}じるかについて{話|はな}せるようになります。',
   'B1', reading, conv, tags=['kropp', 'känsel', 'familj'])
