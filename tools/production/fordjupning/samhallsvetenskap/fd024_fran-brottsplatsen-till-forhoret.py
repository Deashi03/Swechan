import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
fix('s.kriminaltekniker.1', defSv='En person hos polisen som letar efter spår, till exempel på en brottsplats, och tar reda på vad de visar.',
    defJa='{犯行現場|はんこうげんば}などで{痕跡|こんせき}を{探|さが}し、それが{何|なに}を{示|しめ}すかを{調|しら}べる、{警察|けいさつ}の{専門家|せんもんか}。')
reading = ('Brottsplatsen och förhören', [
 'När polisen kommer till en brottsplats är det första steget ofta att spärra av platsen. Polisen sätter upp en avspärrning, ofta ett blått och vitt band, så att ingen som inte arbetar där kan gå in. Annars kan viktiga spår förstöras av människor som går omkring.',
 'Innanför avspärrningen arbetar kriminaltekniker. Deras uppgift är att säkra spår, till exempel fingeravtryck, blod eller hår. De tar bilder, lägger spåren i påsar och skriver var och när de hittades. För att inte lämna egna spår har de vita kläder, handskar och skydd på skorna.',
 'Samtidigt börjar polisen förhöra människor som kan veta något. Ett förhör leds av en förhörsledare, som ställer frågor och ser till att allt spelas in eller skrivs ner. En bra förhörsledare börjar med en öppen fråga, som ”Berätta vad du såg”.',
 'Förhörsledaren ska undvika ledande frågor. En fråga som ”Mannen hade väl en kniv?” visar vilket svar polisen vill ha, och vittnet kan då säga det som polisen vill höra, även om det inte stämmer. En bättre fråga är ”Vad hade mannen i handen?”.',
 'Även den som är misstänkt för brottet förhörs. Hen kan erkänna eller neka. Om hen nekar måste polisen jämföra det hen säger med spåren och med det som vittnena har berättat. Om fallet går till domstol kan vittnena senare behöva vittna där. Den som vittnar i domstol måste först lova att säga sanningen.'],
 [ch('q1', 'inference', 'Varför spärrar polisen av en brottsplats?', ['Så att spåren inte förstörs', 'Så att vittnena kan vittna där', 'Så att förhöret kan börja', 'Så att fler människor kan se'],
     'Annars kan viktiga spår förstöras av människor som går omkring.', '{封鎖|ふうさ}しないと、{歩|ある}き{回|まわ}る{人|ひと}によって{大切|たいせつ}な{痕跡|こんせき}が{壊|こわ}されるおそれがあるからです。'),
  tf('q2', 'detail', 'Kriminaltekniker har vita kläder för att inte lämna egna spår.', True,
     'För att inte lämna egna spår har de vita kläder, handskar och skydd på skorna.', '{自分|じぶん}の{痕跡|こんせき}を{残|のこ}さないように、{白|しろ}い{服|ふく}、{手袋|てぶくろ}、{靴|くつ}のカバーを{着|つ}けます。'),
  ch('q3', 'usage', 'Vilken fråga är en ledande fråga?', ['”Mannen hade väl en kniv?”', '”Vad hade mannen i handen?”', '”Berätta vad du såg.”', '”Var stod du?”'],
     'En fråga som ”Mannen hade väl en kniv?” visar vilket svar polisen vill ha, och vittnet kan då säga det som polisen vill höra, även om det inte stämmer.', '「{男|おとこ}はナイフを{持|も}っていましたよね？」は、{警察|けいさつ}が{望|のぞ}む{答|こた}えがわかるので{誘導尋問|ゆうどうじんもん}です。'),
  ch('q4', 'detail', 'Vem leder ett förhör?', ['En förhörsledare', 'En kriminaltekniker', 'Ett vittne', 'Domstolen'],
     'Ett förhör leds av en förhörsledare, som ställer frågor och ser till att allt spelas in eller skrivs ner.', '{取|と}り{調|しら}べを{進|すす}めるのは{取調官|とりしらべかん}です。'),
  tf('q5', 'inference', 'Om den misstänkta personen nekar slutar polisen att arbeta med fallet.', False,
     'Om hen nekar måste polisen jämföra det hen säger med spåren och med det som vittnena har berättat.', '{否認|ひにん}した{場合|ばあい}、{警察|けいさつ}はその{話|はなし}を{痕跡|こんせき}や{目撃者|もくげきしゃ}の{話|はなし}と{比|くら}べなければなりません。')])
conv = ('Ni pratar om hur polisen arbetar på en brottsplats och i ett förhör.',
 ['Har du någon gång sett en avspärrning? Vad hade hänt?', 'Varför kan två vittnen minnas samma händelse på olika sätt?',
  'Varför är ledande frågor ett problem, också utanför polisen?', 'Skulle du vilja vittna i domstol? Varför eller varför inte?'])
fd(24, 'fran-brottsplatsen-till-forhoret', 'Från brottsplatsen till förhöret', '{犯行現場|はんこうげんば}から{取|と}り{調|しら}べまで',
   'Lär dig förklara hur polisen tar hand om en brottsplats och säkrar spår, hur ett bra förhör går till och varför ledande frågor ska undvikas.',
   '{警察|けいさつ}が{犯行現場|はんこうげんば}をどう{扱|あつか}い、{痕跡|こんせき}をどう{採取|さいしゅ}するか、よい{取|と}り{調|しら}べはどのように{進|すす}むか、そしてなぜ{誘導尋問|ゆうどうじんもん}を{避|さ}けるべきかを{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['juridik', 'polis'])
