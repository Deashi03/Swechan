import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
reading = ('Det som finns under åkern', [
 'De flesta människor under stenåldern, bronsåldern och järnåldern lämnade inga stora byggnader efter sig. Deras hus var byggda av trä och lera och har försvunnit för länge sedan. Ändå kan arkeologer hitta deras boplatser, eftersom människorna lämnade många små spår i marken.',
 'Ett vanligt spår är flintavslag, små vassa bitar som har fallit av när någon har gjort en yxa eller en kniv av flinta. Hittar man många flintavslag på en åker har det troligen funnits en boplats där. Andra spår är kokgropar, där man lagade mat med heta stenar. I dag syns de som mörka fläckar i marken.',
 'Husen hade väggar av tunna grenar, och på grenarna lade man lera. Om ett hus brann blev denna lerklining hård som tegel, och ibland kan man se avtryck av grenarna i bitarna. Inne i huset var det jordgolv. Där människor har gått i många år blev jorden hårdare och mörkare. En avfallshög är också en skattkista för arkeologen, eftersom ben och skal visar vad människorna åt.',
 'I Sverige är alla fornlämningar skyddade enligt lag. Runt varje fornlämning finns ett skyddsområde, så att man inte bygger eller gräver alldeles nära den. Före ett markingrepp, till exempel när man ska bygga en väg eller ett hus, måste man först ta reda på om det finns fornlämningar på platsen. Ofta får arkeologer undersöka marken innan arbetet börjar.',
 'Det är förbjudet att gräva på en fornlämning utan tillstånd. Den som gör ett olovligt ingrepp kan få böter eller fängelse. Men skyddet handlar inte bara om förbud. Man måste också vårda fornlämningarna. Om sly får växa på en gravhög syns den inte längre, och rötterna kan skada den. Därför röjer man sly på många gamla platser, ofta med hjälp av frivilliga.',
 ], [
  ch('q1', 'detail', 'Vad visar många flintavslag på en åker?', ['Att det troligen har funnits en boplats där', 'Att någon har byggt en väg där', 'Att det har brunnit där', 'Att det har varit en kyrka där'],
     'Hittar man många flintavslag på en åker har det troligen funnits en boplats där.', '{畑|はたけ}でフリントの{剥片|はくへん}がたくさん{見|み}つかれば、そこに{住居跡|じゅうきょあと}があった{可能性|かのうせい}が{高|たか}いです。'),
  ch('q2', 'usage', 'Varför kan man se avtryck av grenar i lerklining?', ['Leran blev hård som tegel när huset brann', 'Man målade grenar på leran', 'Grenarna växte in i leran', 'Leran var gjord av grenar'],
     'Om ett hus brann blev denna lerklining hård som tegel, och ibland kan man se avtryck av grenarna i bitarna.', '{家|いえ}が{火事|かじ}になると{粘土|ねんど}の{壁|かべ}はれんがのようにかたくなり、{枝|えだ}の{跡|あと}が{残|のこ}ることがあります。'),
  tf('q3', 'inference', 'En avfallshög är inte intressant för arkeologer.', False,
     'En avfallshög är också en skattkista för arkeologen, eftersom ben och skal visar vad människorna åt.', 'ごみの{山|やま}は、{人々|ひとびと}が{何|なに}を{食|た}べていたかを{教|おし}えてくれる、{考古学者|こうこがくしゃ}にとっての{宝箱|たからばこ}です。'),
  ch('q4', 'detail', 'Vad måste man göra före ett markingrepp?', ['Ta reda på om det finns fornlämningar på platsen', 'Röja sly', 'Gräva en kokgrop', 'Bygga ett skyddsområde'],
     'Före ett markingrepp, till exempel när man ska bygga en väg eller ett hus, måste man först ta reda på om det finns fornlämningar på platsen.', '{土地|とち}を{掘|ほ}る{工事|こうじ}の{前|まえ}には、まずその{場所|ばしょ}に{遺跡|いせき}があるかどうかを{調|しら}べなければなりません。'),
  tf('q5', 'detail', 'Sly kan skada en fornlämning.', True,
     'Om sly får växa på en gravhög syns den inte längre, och rötterna kan skada den.', '{墳丘|ふんきゅう}にやぶが{茂|しげ}ると{見|み}えなくなり、{根|ね}が{傷|きず}つけることもあります。'),
 ])
conv = ('Ni pratar om spår från förhistorisk tid och om hur man skyddar dem.',
 ['Har du hittat något gammalt i marken någon gång?', 'Vad vet du om skalhögar och gamla boplatser i Japan?', 'Tycker du att det är rätt att man måste undersöka marken innan man bygger? Varför?', 'Skulle du vilja hjälpa till att vårda en fornlämning som frivillig?'])
fd(329, 'spar-av-boplatser-och-hur-de-skyddas', 'Spår av boplatser och hur de skyddas', '{住居跡|じゅうきょあと}の{痕跡|こんせき}とその{保護|ほご}',
   'Lär dig berätta vilka spår förhistoriska boplatser har lämnat i marken och hur arkeologer tolkar dem. Du kan också förklara på svenska hur fornlämningar skyddas och vårdas i Sverige.',
   '{先史時代|せんしじだい}の{住居跡|じゅうきょあと}が{地面|じめん}にどんな{痕跡|こんせき}を{残|のこ}したか、{考古学者|こうこがくしゃ}がそれをどう{解釈|かいしゃく}するかを{説明|せつめい}できるようになります。また、スウェーデンで{遺跡|いせき}がどのように{保護|ほご}され、{手入|てい}れされているかを、スウェーデン{語|ご}で{話|はな}せるようになります。',
   'C1', reading, conv, tags=['historia', 'arkeologi', 'kulturarv'])
