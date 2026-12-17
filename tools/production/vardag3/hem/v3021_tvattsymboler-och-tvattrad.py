import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v3 import *
fix('s.kemtvätta.1', defSv='Tvätta ett plagg utan vatten, med kemiska medel. Oftast lämnar man plagget i en butik som gör det.',
    defJa='{水|みず}を{使|つか}わずに、{薬品|やくひん}で{服|ふく}を{洗|あら}う。ふつうは、それをする{店|みせ}に{服|ふく}を{預|あず}ける。')
fix('s.torktumla.1', defSv='Torka tvätt i en maskin med varm luft.', defJa='{温風|おんぷう}の{出|で}る{機械|きかい}で{洗濯物|せんたくもの}を{乾|かわ}かす。')
fix('s.torktumling.1', defSv='När man torkar tvätt i en maskin med varm luft.', defJa='{温風|おんぷう}の{出|で}る{機械|きかい}で{洗濯物|せんたくもの}を{乾|かわ}かすこと。',
    explanation={'sv': 'Torktumling betyder att man torkar tvätten i en maskin som snurrar den med varm luft. Det går fort, men vissa plagg krymper eller blir sämre av det.',
                 'ja': '「torktumling」は、{温風|おんぷう}で{洗濯物|せんたくもの}を{回|まわ}す{機械|きかい}で{乾|かわ}かすことです。{早|はや}く{乾|かわ}きますが、{縮|ちぢ}んだり{傷|いた}んだりする{服|ふく}もあります。'})
reading = ('Vad betyder symbolerna?', [
 'Leo ska tvätta sina kläder själv för första gången. Han tittar på lappen i tröjan och ser fem små symboler. – Vad betyder de? frågar han.',
 '– Det är skötselråd, säger Erik. Baljan betyder att tröjan tål maskintvätt. Siffran i baljan är den högsta tvättemperaturen, här 40 grader.',
 '– Om det finns en hand i baljan betyder det handtvätt. Ett streck under baljan betyder fintvätt, alltså ett försiktigt program.',
 '– Och krysset? – Ett kryss över en symbol betyder att man inte får göra det. Här står det att tröjan inte tål torktumling, så du får inte torktumla den. Du ska hänga den på tork i stället.',
 'Punkterna i strykjärnet visar hur varmt man får stryka. En cirkel betyder att man kan kemtvätta plagget.',
 'Mias ylletröja ska torka liggande på en handduk, och Eriks kostym måste man kemtvätta. – Det är som ett eget språk, säger Leo.'],
 [ch('q1', 'detail', 'Vad betyder baljan?', ['Att tröjan tål maskintvätt', 'Att man ska stryka', 'Att man ska kemtvätta', 'Att man inte får tvätta'],
     'Baljan betyder att tröjan tål maskintvätt.', 'たらいのマークは、{洗濯機|せんたくき}で{洗|あら}えるという{意味|いみ}です。'),
  ch('q2', 'detail', 'Vilken är den högsta tvättemperaturen för Leos tröja?', ['40 grader', '60 grader', '30 grader', '90 grader'],
     'Siffran i baljan är den högsta tvättemperaturen, här 40 grader.', 'たらいの{中|なか}の{数字|すうじ}が{最高洗濯温度|さいこうせんたくおんど}で、ここでは40{度|ど}です。'),
  tf('q3', 'detail', 'Leo får torktumla tröjan.', False,
     'Här står det att tröjan inte tål torktumling, så du får inte torktumla den.', 'このセーターは{乾燥機|かんそうき}にかけられないので、{干|ほ}して{乾|かわ}かします。'),
  ch('q4', 'usage', 'Vilket program väljer man för en ömtålig blus?', ['Fintvätt', 'Torktumling', 'Handtvätt i varmt vatten', 'Ett varmt program på 90 grader'],
     'Ett streck under baljan betyder fintvätt, alltså ett försiktigt program.', 'デリケートな{服|ふく}には、やさしい{洗濯|せんたく}コース（fintvätt）を{選|えら}びます。'),
  tf('q5', 'inference', 'Leo tycker att symbolerna är lätta att förstå.', False,
     '– Det är som ett eget språk, säger Leo.', 'レオは、マークが{独自|どくじ}の{言葉|ことば}のようでわかりにくいと{思|おも}っています。')])
conv = ('Ni pratar om tvättsymboler och skötselråd: hur man vet hur ett plagg ska tvättas, i Sverige och i Japan.',
 ['Läser du tvättråden innan du tvättar?', 'Vilka symboler känner du igen?', 'Har du förstört ett plagg i tvätten?', 'Ser tvättsymbolerna likadana ut i Japan?'])
v3(21, 'tvattsymboler-och-tvattrad', 'Tvättsymboler och tvättråd', '{洗濯表示|せんたくひょうじ}とお{手入|てい}れ{方法|ほうほう}',
   'Lär dig läsa tvättsymbolerna på lappen i kläderna och förstå vad de säger om tvätt, torkning, strykning och kemtvätt.',
   '{服|ふく}のタグにある{洗濯表示|せんたくひょうじ}を{読|よ}んで、{洗濯|せんたく}・{乾燥|かんそう}・アイロン・ドライクリーニングについて{何|なに}を{示|しめ}しているかを{学|まな}びます。',
   'B1', reading, conv, tags=['kläder', 'hemmet'],
   factSources=[{'text': 'Tvättsymbolerna är internationella: baljan gäller tvätt och siffran i den är högsta temperatur, en hand i baljan betyder handtvätt, ett streck under baljan betyder skonsam tvätt, ett kryss betyder att något inte är tillåtet, punkterna i strykjärnet visar hur varmt man får stryka och en cirkel gäller kemtvätt.', 'source': 'Standarden SS-EN ISO 3758 (tvättsymboler, GINETEX), kontrollerad mot Elgigantens och Boschs guider till tvättsymboler', 'checked': '2026-11-28', 'recheck': 'aldrig'}])
