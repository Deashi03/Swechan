import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
fix('s.offerplats.1', explanation={'sv': 'Samerna hade förr offerplatser ute i naturen, ofta vid en sten eller ett berg med en ovanlig form. En sådan sten har ett eget namn på samernas språk. Där lämnade man till exempel horn eller fisk, för att få tur med jakten och fisket. Många offerplatser är i dag skyddade enligt lag.',
    'ja': 'サーミ{人|じん}は{昔|むかし}、{自然|しぜん}の{中|なか}、たとえば{珍|めずら}しい{形|かたち}の{石|いし}や{山|やま}のそばに{祭祀場|さいしじょう}を{持|も}っていました。そのような{石|いし}はサーミ{語|ご}で「sieidi（シエイディ）」と{呼|よ}ばれます。{狩|か}りや{漁|りょう}がうまくいくように、{角|つの}や{魚|さかな}などを{供|そな}えました。{今|いま}では、{多|おお}くの{祭祀場|さいしじょう}が{法律|ほうりつ}で{保護|ほご}されています。'})
reading = ('Där människor mötte gudarna', [
 'Innan Norden blev kristet trodde människorna på många gudar, till exempel Oden och Tor. Den fornnordiska religionen hade inga kyrkor och ingen helig bok. I stället fanns det platser där man samlades för att dyrka gudarna och hålla fester. Arkeologer kallar dem kultplatser.',
 'Många kultplatser låg ute i naturen. Det kunde vara en lund med gamla ekar, en sjö eller en källa. I en offerkälla lämnade människor gåvor för att få hälsa eller tur. Seden levde kvar länge efter att folk hade blivit kristna, och ännu på 1800-talet kastade folk mynt i källorna. Samerna i norr hade sina egna offerplatser, ofta vid en sten eller ett berg med en ovanlig form.',
 'Det fanns också särskilda byggnader. Nära Lund i Skåne har arkeologer hittat ett kulthus av trä som användes i flera hundra år. Det var litet men mycket fint och stod nära en stor hall där en mäktig familj bodde. Kulthuset byggdes om flera gånger på samma plats.',
 'Hur kan man veta när en plats användes? En viktig hjälp är träkol, som man kan ta reda på åldern på. Om man hittar träkol i en eldstad kan man alltså veta när någon eldade där. Stora högar med skärvsten, stenar som har gått sönder av värme, visar att man har lagat mat för många människor, kanske vid en fest.',
 'När kristendomen kom kallade de kristna den gamla religionen för hednisk. Ofta byggde man en kyrka på en gammal kultplats. På det sättet fick den nya religionen ta över de platser som människor redan tyckte var heliga.',
 ], [
  ch('q1', 'detail', 'Vad hade den fornnordiska religionen inte?', ['Kyrkor och en helig bok', 'Gudar', 'Fester', 'Heliga platser'],
     'Den fornnordiska religionen hade inga kyrkor och ingen helig bok.', '{古代|こだい}{北欧|ほくおう}の{宗教|しゅうきょう}には、{教会|きょうかい}も{聖典|せいてん}もありませんでした。'),
  tf('q2', 'detail', 'Seden att lämna gåvor i källor försvann så fort folk blev kristna.', False,
     'Seden levde kvar länge efter att folk hade blivit kristna, och ännu på 1800-talet kastade folk mynt i källorna.', 'この{習慣|しゅうかん}はキリスト{教化|きょうか}の{後|あと}も{長|なが}く{続|つづ}き、1800{年代|ねんだい}にも{泉|いずみ}に{硬貨|こうか}を{投|な}げ{入|い}れる{人|ひと}がいました。'),
  ch('q3', 'detail', 'Vad har arkeologer hittat nära Lund?', ['Ett kulthus av trä', 'En offerkälla', 'En kyrka', 'En helig bok'],
     'Nära Lund i Skåne har arkeologer hittat ett kulthus av trä som användes i flera hundra år.', 'スコーネのルンドの{近|ちか}くでは、{何百年|なんびゃくねん}も{使|つか}われた{木造|もくぞう}の{祭祀|さいし}の{建物|たてもの}が{見|み}つかっています。'),
  ch('q4', 'usage', 'Vad kan stora högar med skärvsten visa?', ['Att man har lagat mat för många människor', 'Att det fanns en kyrka där', 'Att platsen var en lund', 'Att man dyrkade stenar'],
     'Stora högar med skärvsten, stenar som har gått sönder av värme, visar att man har lagat mat för många människor, kanske vid en fest.', '{焼|や}け{石|いし}の{大|おお}きな{山|やま}は、{大勢|おおぜい}の{人|ひと}のために{料理|りょうり}をしたことを{示|しめ}しています。'),
  tf('q5', 'inference', 'De kristna byggde ibland kyrkor på platser som redan var heliga.', True,
     'Ofta byggde man en kyrka på en gammal kultplats.', '{古|ふる}い{祭祀|さいし}の{場所|ばしょ}に{教会|きょうかい}が{建|た}てられることがよくありました。'),
 ])
conv = ('Ni pratar om heliga platser förr och nu.',
 ['Finns det heliga platser i naturen i Japan, till exempel berg, stenar eller träd?', 'Har du kastat ett mynt i en fontän eller en källa? Varför gjorde du det?', 'Varför tror du att man byggde kyrkor på gamla kultplatser?', 'Vad tycker du om ordet hednisk? Är det rättvist?'])
fd(314, 'kultplatser', 'Kultplatser', '{祭祀|さいし}の{場所|ばしょ}',
   'Lär dig berätta var människor i Norden dyrkade sina gudar före kristendomen och hur arkeologer undersöker sådana platser. Du kan också förklara på svenska vad som hände med de gamla platserna när kristendomen kom.',
   'キリスト{教|きょう}{以前|いぜん}の{北欧|ほくおう}の{人々|ひとびと}がどこで{神々|かみがみ}を{崇拝|すうはい}していたか、{考古学者|こうこがくしゃ}がそのような{場所|ばしょ}をどう{調|しら}べるかを{説明|せつめい}できるようになります。また、キリスト{教|きょう}が{来|き}たとき{古|ふる}い{場所|ばしょ}がどうなったかを、スウェーデン{語|ご}で{話|はな}せるようになります。',
   'C1', reading, conv, tags=['historia', 'religion', 'arkeologi'])
