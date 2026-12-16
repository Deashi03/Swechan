import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
reading = ('Innan man bygger', [
 'Ett företag vill bygga en vindkraftpark med tjugo vindkraftverk i en skog. Innan det får tillstånd måste det göras en miljökonsekvensbedömning. Det är en utredning av hur projektet kan påverka natur, djur och människor. Den görs innan man bestämmer sig, inte efteråt, så att man kan ändra planerna i tid.',
 'Resultatet skrivs ner i en miljökonsekvensbeskrivning. Där står till exempel hur mycket vindkraftverken kommer att höras, hur de ser ut i landskapet och vilka fåglar som kan skadas. Dokumentet ska också beskriva ett nollalternativ, alltså vad som händer om parken inte blir av. Utan ett nollalternativ går det inte att jämföra.',
 'Ofta föreslår man en skyddsåtgärd för att minska skadan. Vindkraftverken kan till exempel stängas av vissa nätter när fladdermössen är ute och jagar. Om en del natur ändå förstörs, kan man göra en kompensationsåtgärd: man skapar ny natur av samma sort på en annan plats, till exempel en ny våtmark.',
 'Den som bor nära eller äger marken bredvid är sakägare. Sakägarna har rätt att läsa utredningen, säga vad de tycker och överklaga beslutet. Det kan göra att det tar lång tid innan man kan börja bygga, men det ger också bättre beslut.',
 'Samma tänkande används för trafik. När en kommun planerar en ny väg, undersöker man först invånarnas resvanor: hur ofta de reser, vart och med vilket färdmedel. Kanske visar det sig att fler skulle ta bussen om den gick oftare. Då kan en ny busslinje med elbussar vara bättre för miljön än en bredare väg.'],
 [ch('q1', 'detail', 'När görs en miljökonsekvensbedömning?', ['Innan man bestämmer sig om projektet', 'Efter att parken är byggd', 'När vindkraftverken är gamla', 'Först när någon har överklagat'],
     'Den görs innan man bestämmer sig, inte efteråt, så att man kan ändra planerna i tid.', '{決定|けってい}の{後|あと}ではなく{前|まえ}に{行|おこな}われるので、{計画|けいかく}を{間|ま}に{合|あ}ううちに{変|か}えられます。'),
  ch('q2', 'usage', 'Vad beskriver nollalternativet?', ['Vad som händer om projektet inte blir av', 'Hur mycket projektet kostar', 'Hur många fåglar som dör', 'Var den nya våtmarken ska ligga'],
     'Dokumentet ska också beskriva ett nollalternativ, alltså vad som händer om parken inte blir av.', 'ゼロ{案|あん}とは、{計画|けいかく}が{実現|じつげん}しなかった{場合|ばあい}にどうなるかを{示|しめ}すものです。'),
  tf('q3', 'detail', 'En kompensationsåtgärd betyder att man skapar ny natur på en annan plats.', True,
     'Om en del natur ändå förstörs, kan man göra en kompensationsåtgärd: man skapar ny natur av samma sort på en annan plats, till exempel en ny våtmark.', '{代償措置|だいしょうそち}では、{別|べつ}の{場所|ばしょ}に{同|おな}じ{種類|しゅるい}の{新|あたら}しい{自然|しぜん}をつくります。'),
  tf('q4', 'detail', 'Sakägare får inte överklaga beslutet.', False,
     'Sakägarna har rätt att läsa utredningen, säga vad de tycker och överklaga beslutet.', '{利害関係者|りがいかんけいしゃ}は{調査|ちょうさ}を{読|よ}み、{意見|いけん}を{言|い}い、{決定|けってい}に{不服|ふふく}を{申|もう}し{立|た}てる{権利|けんり}があります。'),
  ch('q5', 'inference', 'Varför undersöker kommunen invånarnas resvanor?', ['För att se vilket färdmedel som passar bäst', 'För att sälja fler bilar', 'För att stänga busslinjer', 'För att bygga en vindkraftpark'],
     'När en kommun planerar en ny väg, undersöker man först invånarnas resvanor: hur ofta de reser, vart och med vilket färdmedel.', '{住民|じゅうみん}がどのくらい、どこへ、どんな{交通手段|こうつうしゅだん}で{移動|いどう}するかを{調|しら}べれば、どの{方法|ほうほう}がよいかがわかります。')])
conv = ('Ni pratar om hur man fattar beslut om stora byggprojekt.',
 ['Skulle du vilja bo nära en vindkraftpark? Varför eller varför inte?', 'Är det bra att grannar kan överklaga, även om det tar lång tid?',
  'Vilket färdmedel använder du mest i vardagen?', 'Vad skulle få dig att ändra dina resvanor?'])
fd(526, 'miljokonsekvensbedomning', 'Miljökonsekvensbedömning', '{環境影響評価|かんきょうえいきょうひょうか}',
   'Lär dig förklara hur man utreder ett projekts påverkan på miljön innan man bygger, vem som får säga sitt, och hur kunskap om resvanor används när man planerar trafik.',
   '{建設|けんせつ}の{前|まえ}に{計画|けいかく}が{環境|かんきょう}に{与|あた}える{影響|えいきょう}をどう{調|しら}べるか、だれが{意見|いけん}を{言|い}えるか、そして{交通|こうつう}の{計画|けいかく}に{移動|いどう}の{習慣|しゅうかん}の{知識|ちしき}がどう{使|つか}われるかを{説明|せつめい}できるようになります。',
   'C1', reading, conv, tags=['miljö', 'planering'])
