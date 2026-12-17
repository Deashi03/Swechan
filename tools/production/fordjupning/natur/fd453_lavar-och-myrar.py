import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
reading = ('Lavar som berättar och myrar som gungar', [
 'Lavar kan berätta mycket om miljön. En art som visar hur det är i naturen på en plats kallas indikatorart, och många lavar är bra indikatorarter. Skägglaven hänger som ett grågrönt skägg från grenarna i gamla skogar. Den tar allt den behöver direkt från luft och regn och tål inte smutsig luft. När man ser mycket skägglav vet man därför att luften är ren.',
 'Vägglaven gör tvärtom. Den är klart gul och trivs där det finns mycket kväve i luften, till exempel nära gårdar med djur och stora vägar. Den har blivit vanligare, medan många andra lavar har blivit ovanligare. På stenar och klippor på fjället växer kartlaven, som är gulgrön med svarta linjer och ser ut som en karta. Den växer så långsamt att en stor kartlav kan vara flera hundra år gammal.',
 'Andra lavar har varit viktiga för människor. Förr, när säden inte räckte, malde man islandslav och blandade den i mjölet. På marken i skogen står bägarlavar, som ser ut som mycket små koppar. Och för renskötseln i norra Sverige är lavarna nödvändiga, eftersom renarna lever av lav under snön på vintern.',
 'Där marken är blöt blir det myr. En myr är inte platt. Där finns höga, torrare tuvor och låga, blöta höljor mellan dem. I en hölja står vattnet högt, och om man kliver ner där kan man bli blöt upp till knäna. Vid kanten av en liten sjö kan det finnas ett gungfly, en matta av mossa och växter som ligger på vattnet. Marken gungar när man går på den, och man kan gå igenom.',
 'På hösten är myren full av bär. På mossan ligger små röda tranbär på mycket tunna strån. De är sura men goda till kött, och många plockar dem i oktober.'],
 [ch('q1', 'inference', 'Vad visar det när det finns mycket skägglav i en skog?', ['Att luften är ren', 'Att det finns mycket kväve', 'Att skogen är ung', 'Att det finns många renar'],
     'När man ser mycket skägglav vet man därför att luften är ren.', 'サルオガセがたくさんあれば、{空気|くうき}がきれいだとわかります。'),
  ch('q2', 'usage', 'Vad kallas en art som visar hur det är i naturen på en plats?', ['En indikatorart', 'En bägarlav', 'En hölja', 'Ett gungfly'],
     'En art som visar hur det är i naturen på en plats kallas indikatorart, och många lavar är bra indikatorarter.', '{自然|しぜん}の{状態|じょうたい}を{示|しめ}す{種|しゅ}は「indikatorart（{指標種|しひょうしゅ}）」です。'),
  tf('q3', 'detail', 'Vägglaven har blivit ovanligare i Sverige.', False,
     'Den har blivit vanligare, medan många andra lavar har blivit ovanligare.', 'キサントリアはスウェーデンで{増|ふ}えています。'),
  tf('q4', 'detail', 'Förr blandade man islandslav i mjölet när säden inte räckte.', True,
     'Förr, när säden inte räckte, malde man islandslav och blandade den i mjölet.', '{昔|むかし}、{穀物|こくもつ}が{足|た}りないときは、エイランタイをひいて{粉|こな}に{混|ま}ぜました。'),
  ch('q5', 'inference', 'Varför kan ett gungfly vara farligt?', ['Man kan gå igenom mattan ner i vattnet', 'Där växer giftiga bär', 'Där finns mycket kväve', 'Marken är för hård'],
     'Marken gungar när man går på den, och man kan gå igenom.', 'じゅうたんの{下|した}には{水|みず}があり、{踏|ふ}み{抜|ぬ}くことがあるからです。')])
conv = ('Ni pratar om lavar, myrar och bär.',
 ['Har du gått på en myr? Hur kändes det?', 'Har du plockat bär i Sverige eller i Japan? Vilka?',
  'Varför tror du att lavar är så känsliga för smutsig luft?', 'Vad vet du om samernas renskötsel?'])
fd(453, 'lavar-och-myrar', 'Lavar och myrar', '{地衣類|ちいるい}と{湿原|しつげん}',
   'Lär dig förklara vad lavar kan berätta om miljön och beskriva hur en myr ser ut och vad som växer där.',
   '{地衣類|ちいるい}が{環境|かんきょう}について{何|なに}を{教|おし}えてくれるかを{説明|せつめい}し、{湿原|しつげん}の{様子|ようす}とそこに{生|は}えるものを{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['biologi', 'växter'])
