import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v2 import *

fix('s.kösystem.1', examples=[{'sv': 'Banken har ett kösystem med nummerlappar.', 'ja': '{銀行|ぎんこう}には{番号|ばんごう}{札|ふだ}の{順番|じゅんばん}{待|ま}ちシステムがあります。'}])

reading = ('En present till Elsa', [
 'Ida ska köpa en present till sin kompis Elsa, som fyller trettio på lördag. Hon åker till det stora köpcentrumet utanför stan. Det är första gången hon är där.',
 'Köpcentrumet är stort, och hon vet inte var bokhandeln ligger. Hon går till informationsdisken. – Hur hittar man till bokhandeln? frågar hon. – Gå upp en trappa och sedan till vänster, svarar kvinnan där.',
 'I bokhandeln hittar Ida en fin kokbok. Hon köper också ett gratulationskort. Kassören slår in boken i rött papper och sätter på en stor rosett. – Vill du ha en byteslapp? frågar han. – Ja tack, om Elsa redan har boken.',
 'Sedan går Ida till kundservice, för hon vill lämna tillbaka en jacka som hon köpte förra veckan. Där finns ett kösystem. Hon tar en nummerlapp med nummer 58.',
 'På skärmen står det att väntetiden är ungefär tio minuter. Ida sätter sig och skriver i kortet medan hon väntar. Efter en stund hör hon att en man ropar upp nummer 58, och hon går fram till disken.',
 'På vägen ut tänker hon att det var lätt att hitta hit. Nästa gång vet hon var allt ligger.',
 ], [
  ch('q1', 'detail', 'Varför går Ida till informationsdisken?', ['Hon vet inte var bokhandeln ligger.', 'Hon vill köpa en bok där.', 'Hon har tappat bort något.', 'Hon vill lämna tillbaka en jacka.'],
     'Köpcentrumet är stort, och hon vet inte var bokhandeln ligger.', 'ショッピングセンターが{広|ひろ}くて、{本屋|ほんや}がどこにあるか{分|わ}からないからです。'),
  ch('q2', 'usage', 'Vad kan Elsa göra med byteslappen?', ['Byta boken om hon redan har den', 'Se vad boken kostade', 'Få en rosett till', 'Köpa ett kort'],
     'Ja tack, om Elsa redan har boken.', 'エルサがもう{同|おな}じ{本|ほん}を{持|も}っていたら、{交換|こうかん}{券|けん}で{取|と}り{替|か}えられます。'),
  tf('q3', 'detail', 'Ida tar en nummerlapp i bokhandeln.', False,
     'Där finns ett kösystem.', '{番号|ばんごう}{札|ふだ}を{取|と}るのは{本屋|ほんや}ではなく、サービスカウンターです。'),
  ch('q4', 'detail', 'Vad gör Ida medan hon väntar?', ['Hon skriver i kortet.', 'Hon dricker kaffe.', 'Hon ringer Elsa.', 'Hon läser boken.'],
     'Ida sätter sig och skriver i kortet medan hon väntar.', '{待|ま}っている{間|あいだ}に、イーダはカードを{書|か}きます。'),
  tf('q5', 'inference', 'Ida tycker att köpcentrumet var svårt att hitta till.', False,
     'På vägen ut tänker hon att det var lätt att hitta hit.', 'イーダはここに{来|く}るのは{簡単|かんたん}だったと{思|おも}っています。'),
 ])
conv = ('Du ska köpa en present och har ett ärende i ett köpcentrum.',
 ['Vad brukar du köpa i present till en vän?', 'Ber du om en byteslapp när du köper en present?', 'Var i Sverige har du sett kösystem med nummerlappar?', 'Hur slår man in presenter i Japan?'])
v2(176, 'koa-och-handla-presenter', 'Köa och handla presenter', '{並|なら}んでプレゼントを{買|か}う',
   'Lär dig hitta rätt i ett köpcentrum, köpa en present som går att byta och vänta på din tur med nummerlapp.',
   'ショッピングセンターで{目的|もくてき}の{場所|ばしょ}を{見|み}つけ、{交換|こうかん}できるプレゼントを{買|か}い、{番号|ばんごう}{札|ふだ}で{順番|じゅんばん}を{待|ま}てるようになります。',
   'B1', reading, conv, tags=['handla', 'köpcentrum', 'present'])
