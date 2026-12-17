import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v4 import *
fix('s.mask.3', explanation={'sv': 'På teatern betyder mask hela förändringen av ansiktet och håret: färg i ansiktet, rynkor, ärr, peruk och lösskägg. Masken kan också betyda rummet där skådespelarna får färg i ansiktet: Hon sitter i masken. Färgen är bara en del; masken är resultatet. Den vanliga betydelsen av mask är något man har för ansiktet, som en nō-mask.',
    'ja': '{劇場|げきじょう}での mask は、{顔|かお}に{塗|ぬ}る{色|いろ}、しわ、{傷跡|きずあと}、かつら、つけひげなど、{顔|かお}と{髪|かみ}の{変化|へんか}{全体|ぜんたい}を{指|さ}します。メイクをする{部屋|へや}のことも mask と{言|い}います：「Hon sitter i masken（{彼女|かのじょ}はメイク{室|しつ}にいる）」。{色|いろ}はその{一部|いちぶ}にすぎず、mask はその{仕上|しあ}がりです。mask のふつうの{意味|いみ}は、{能面|のうめん}のように{顔|かお}につけるお{面|めん}です。'})
fix('s.maskör.1', defSv='En person som målar skådespelarnas ansikten och gör peruker, lösskägg och masker på en teater.',
    explanation={'sv': 'En maskör kan mer än att måla ett vanligt ansikte: hen kan göra ett ungt ansikte gammalt, måla sår och blåmärken och tillverka peruker. Kvinnor kallas ibland maskörska. Masken är resultatet; maskören är personen som gör den.',
    'ja': 'maskör はふつうの{化粧|けしょう}{以上|いじょう}のことができます。{若|わか}い{顔|かお}を{年寄|としよ}りにしたり、{傷|きず}やあざを{描|か}いたり、かつらを{作|つく}ったりします。{女性|じょせい}は maskörska と{呼|よ}ばれることもあります。mask は{仕上|しあ}がり、maskör はそれを{作|つく}る{人|ひと}です。'})

reading = ('En timme i masken', [
 'Sara repeterar en pjäs som utspelar sig i Stockholm på 1880-talet. Kostymerna ska vara tidstrogna, så kostymören Elsa har läst många böcker om kläder från den tiden. Först gjorde hon en kostymskiss för varje roll.',
 'I dag ska Sara prova sin kostym. Elsa har sytt en lång grön klänning med en korsett under. – Andas in! säger Elsa och drar åt korsetten. Sara skrattar. – Hur kunde kvinnor andas förr?',
 'Sedan går Sara till maskören. Hennes roll är en kvinna på sjuttio år, så masken tar nästan en timme. Maskören använder mycket smink för att göra rynkor och sätter på henne en grå peruk.',
 'Hennes kollega Lars ska spela en gammal kapten. Han får ett stort vitt lösskägg. Hans rolltolkning är ny: kaptenen är inte arg och hård, utan ensam och lite rolig. När han tittar i spegeln har han förvandlats helt. – Jag känner inte igen mig själv! säger han.',
 'Före föreställningen sitter alla i sina loger och väntar. Yuki får titta in i Saras loge. Det luktar smink och hårspray. – Det är som att klä ut sig, säger Yuki. – Ja, säger Sara, men på riktigt.',
 ],
 [
  ch('q1', 'detail', 'Vad gjorde Elsa först?', ['En kostymskiss för varje roll', 'En korsett till Sara', 'En grå peruk', 'Ett lösskägg till Lars'],
     'Först gjorde hon en kostymskiss för varje roll.', 'まず、{役|やく}ごとに{衣装|いしょう}のデザイン{画|が}を{描|か}きました。', correct=1),
  ch('q2', 'detail', 'Varför tar masken nästan en timme?', ['Sara spelar en kvinna på sjuttio år', 'Peruken är trasig', 'Maskören är ny på teatern', 'Sara kommer för sent'],
     'Hennes roll är en kvinna på sjuttio år, så masken tar nästan en timme.', '70{歳|さい}の{女性|じょせい}を{演|えん}じるからです。', correct=0),
  ch('q3', 'usage', 'Vad betyder det att Lars har förvandlats helt?', ['Han ser ut som en helt annan person', 'Han har bytt roll', 'Han har glömt sina repliker', 'Han har gått hem'],
     'När han tittar i spegeln har han förvandlats helt.', 'まったく{別|べつ}の{人|ひと}のように{見|み}えます。', correct=3),
  tf('q4', 'detail', 'Saras klänning är röd och kort.', False,
     'Elsa har sytt en lång grön klänning med en korsett under.', 'ドレスは{長|なが}くて{緑色|みどりいろ}です。'),
  tf('q5', 'inference', 'Det är svårt att andas i en korsett.', True,
     '– Hur kunde kvinnor andas förr?', 'コルセットをつけると{息|いき}がしにくいのです。'),
 ])
conv = ('Ni pratar om kostymer, smink och om att förvandlas till någon annan.',
 ['Har du klätt ut dig någon gång? Till vad?', 'Vilken kostym skulle du helst vilja bära på scen?', 'Tycker du att kostymer och mask är viktiga för en föreställning?', 'Vad vet du om kostymer och smink i kabuki?'])
v4(168, 'kostym-och-mask', 'Kostym och mask', '{衣装|いしょう}とメイク',
   'Hur skådespelare får sitt utseende: hur kostymer planeras, sys och provas, vad en maskör gör med smink, peruk och lösskägg, var skådespelarna gör sig i ordning före föreställningen, och hur man beskriver att någon förvandlas till sin roll.',
   '{俳優|はいゆう}がどのように{役|やく}の{外見|がいけん}になるかを{学|まな}びます：{衣装|いしょう}の{計画|けいかく}・{縫製|ほうせい}・{試着|しちゃく}、メイクアップアーティストが{化粧|けしょう}やかつら、つけひげで{何|なに}をするか、{公演|こうえん}{前|まえ}に{俳優|はいゆう}が{支度|したく}をする{場所|ばしょ}、そして{役|やく}に{変身|へんしん}することの{表|あらわ}し{方|かた}です。',
   'B1', reading, conv, tags=['teater', 'kultur', 'kläder'])
