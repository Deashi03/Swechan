import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
fix('s.same.1', examples=[{'sv': 'Hennes pappa är same och bor i norra Sverige.', 'ja': '{彼女|かのじょ}の{父親|ちちおや}はサーミ{人|じん}で、スウェーデンの{北部|ほくぶ}に{住|す}んでいます。'}])
reading = ('Hur förklarade man världen?', [
 'Långt innan vetenskapen fanns ville människor förstå världen. Hur blev jorden till? Varför blir det åska? Vart tar de döda vägen? Nästan alla folk har därför en skapelsemyt, en berättelse om hur världen och de första människorna blev till. I den japanska skapelsemyten rör två gudar om i havet med ett spjut, och av dropparna blir Japans öar.',
 'Myterna förklarade också naturfenomen som åska, regn och regnbågar. Förr kunde ingen förklara varför det plötsligt blåste hårt eller blev översvämning. Därför tänkte man sig att gudarna styrde naturkrafterna. Gudar och hjältar i myterna hade ofta övernaturliga krafter, till exempel att kunna flyga eller se in i framtiden.',
 'Många myter berättar också om ett dödsrike, dit de döda kommer. Både i den nordiska och i den grekiska mytologin ligger dödsriket under jorden.',
 'Samerna är ett urfolk i norra Sverige, Norge, Finland och Ryssland. I den gamla samiska tron fanns en nåjd, en sorts schaman. Med hjälp av en trumma med bilder och sång kunde nåjden falla i trans och resa till andevärlden. På 1600- och 1700-talen förföljdes nåjderna av kyrkan, och många trummor togs ifrån dem.',
 'En viktig del av den samiska kulturen är jojken, en sång som ofta handlar om en människa, ett djur eller en plats. Länge fick barnen inte sjunga jojk i skolan, men i dag är jojk en levande tradition. En same i dag kan alltså både gå i kyrkan och sjunga jojk. Även på andra håll i världen lever urfolkens traditioner vidare. I västra Kanada och USA gör man till exempel fortfarande totempålar av trä, med bilder som berättar om en släkts historia.',
 ], [
  ch('q1', 'usage', 'Vad berättar en skapelsemyt om?', ['Hur världen och människorna blev till', 'Hur man bygger en kyrka', 'Hur man sjunger jojk', 'Vad som händer i framtiden'],
     'Nästan alla folk har därför en skapelsemyt, en berättelse om hur världen och de första människorna blev till.', 'ほとんどの{民族|みんぞく}には、{世界|せかい}と{最初|さいしょ}の{人間|にんげん}がどのように{生|う}まれたかを{語|かた}る{創世神話|そうせいしんわ}があります。'),
  ch('q2', 'inference', 'Varför tänkte man sig att gudarna styrde naturkrafterna?', ['Ingen kunde förklara hårda vindar och översvämningar', 'Gudarna hade berättat det', 'Det stod i en helig skrift', 'Forskarna sa det'],
     'Förr kunde ingen förklara varför det plötsligt blåste hårt eller blev översvämning.', '{昔|むかし}は、なぜ{急|きゅう}に{強|つよ}い{風|かぜ}が{吹|ふ}いたり{洪水|こうずい}になったりするのか、{誰|だれ}にも{説明|せつめい}できませんでした。'),
  tf('q3', 'detail', 'I den nordiska mytologin ligger dödsriket uppe i himlen.', False,
     'Både i den nordiska och i den grekiska mytologin ligger dödsriket under jorden.', '{北欧神話|ほくおうしんわ}でもギリシャ{神話|しんわ}でも、{冥界|めいかい}は{地下|ちか}にあります。'),
  ch('q4', 'detail', 'Vad använde nåjden för att falla i trans?', ['En trumma och sång', 'En totempåle', 'En mask av trä', 'Ett spjut'],
     'Med hjälp av en trumma med bilder och sång kunde nåjden falla i trans och resa till andevärlden.', 'ノアイディは、{絵|え}の{描|か}かれた{太鼓|たいこ}と{歌|うた}によってトランス{状態|じょうたい}に{入|はい}りました。'),
  tf('q5', 'inference', 'Jojk är en tradition som har dött ut.', False,
     'Länge fick barnen inte sjunga jojk i skolan, men i dag är jojk en levande tradition.', '{長|なが}い{間|あいだ}、{子|こ}どもは{学校|がっこう}でヨイクを{歌|うた}うことを{禁|きん}じられていましたが、{今|いま}ではヨイクは{生|い}きた{伝統|でんとう}です。'),
 ])
conv = ('Ni pratar om myter, urfolk och gamla sätt att förklara världen.',
 ['Vilken skapelsemyt känner du till bäst? Berätta den kort.', 'Vilka naturfenomen tror du var svårast att förstå förr?', 'Varför tror du att kyrkan förföljde nåjderna?', 'Finns det urfolk i Japan? Vad vet du om deras kultur?'])
fd(347, 'samisk-tro-och-myter-om-varlden', 'Samisk tro och myter om världen', 'サーミの{信仰|しんこう}と{世界|せかい}の{神話|しんわ}',
   'Lär dig hur myter förr förklarade hur världen blev till, vad som händer i naturen och vart de döda tar vägen. Du kan också berätta om den gamla samiska tron och om hur urfolkens traditioner lever vidare i dag.',
   '{神話|しんわ}が{昔|むかし}、{世界|せかい}の{始|はじ}まりや{自然|しぜん}の{出来事|できごと}、{死|し}んだ{人|ひと}の{行|い}き{先|さき}をどう{説明|せつめい}していたかを{学|まな}びます。また、サーミの{古|ふる}い{信仰|しんこう}や、{先住民族|せんじゅうみんぞく}の{伝統|でんとう}が{今|いま}どのように{受|う}け{継|つ}がれているかを{話|はな}せるようになります。',
   'B2', reading, conv, tags=['historia', 'religion', 'myter'])
