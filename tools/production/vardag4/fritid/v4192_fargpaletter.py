import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v4 import *

reading = ('Rätt färger till kaféet', [
 'Yuki ska öppna ett litet kafé i Malmö och vill ha en egen färgpalett. Hon tänker på japansk keramik: mörkt blått, varmt brunt och en neutral vit.',
 'Hon frågar sin kusin Maja, som är grafisk formgivare. Maja börjar med bakgrundsfärgen. – En ljus bakgrund ger god kontrast mot mörk text, säger hon.',
 'Sedan väljer de en accentfärg: en klar orange. Den används bara på små detaljer, som prislapparna. Färgerna matchar varandra och känns harmoniska. Yuki vill inte ha några gälla färger.',
 'När de färgsätter skylten pratar de om rött. – Rött är en signalfärg. Det passar bättre på en varningsskylt än på ett lugnt kafé, säger Maja. Hon skriver ner färgkoderna för skärmen och tryckfärgerna för menyn.',
 'Dagens kakor vill Yuki skriva för hand på en svart tavla vid kassan. Hon har en fin skrivstil, men Maja skakar på huvudet. – Läsbarheten är viktigare än en vacker skrivstil. Skriv med tryckbokstäver, så kan alla läsa, säger hon.',
 'I färgaffären håller Yuki ett färgprov mot väggen. Till sist tittar Maja på allt i gråskala, så att även gäster som är färgblinda kan läsa menyn.',
 ],
 [
  ch('q1', 'detail', 'Vad tänker Yuki på när hon väljer färger?', ['Japansk keramik', 'Svenska skogar', 'Havet i Malmö', 'Ett annat kafé'],
     'Hon tänker på japansk keramik: mörkt blått, varmt brunt och en neutral vit.', '{日本|にほん}の{焼|や}き{物|もの}を{思|おも}い{浮|う}かべています。'),
  ch('q2', 'detail', 'Var används accentfärgen?', ['På små detaljer, som prislapparna', 'På alla väggar', 'På skylten', 'I bakgrunden'],
     'Den används bara på små detaljer, som prislapparna.', '{差|さ}し{色|いろ}は、{値札|ねふだ}のような{小|ちい}さな{部分|ぶぶん}にだけ{使|つか}います。'),
  ch('q3', 'usage', 'Varför väljer de inte rött till skylten?', ['Rött är en signalfärg som passar bättre på varningsskyltar', 'Rött är för dyrt att trycka', 'Yuki tycker inte om rött', 'Rött syns inte på långt håll'],
     'Rött är en signalfärg. Det passar bättre på en varningsskylt än på ett lugnt kafé', '{赤|あか}は{警告色|けいこくしょく}で、{落|お}ち{着|つ}いたカフェより{警告|けいこく}の{標識|ひょうしき}に{合|あ}うからです。'),
  ch('q4', 'inference', 'Varför vill Maja att Yuki skriver med tryckbokstäver på tavlan?', ['Gästerna kan läsa dem lättare', 'Det går fortare än skrivstil', 'Tavlan är för liten', 'Yuki kan inte skriva skrivstil'],
     '– Läsbarheten är viktigare än en vacker skrivstil.', 'マヤは、{筆記体|ひっきたい}がきれいかどうかより、{読|よ}みやすさのほうが{大切|たいせつ}だと{考|かんが}えています。ブロック{体|たい}ならだれでも{読|よ}めます。'),
  tf('q5', 'inference', 'Maja tänker på gäster som ser färger på ett annat sätt.', True,
     'så att även gäster som är färgblinda kan läsa menyn.', '{色覚|しきかく}{異常|いじょう}のある{客|きゃく}もメニューを{読|よ}めるように{確|たし}かめています。'),
 ])
conv = ('Ni pratar om färger hemma, på jobbet och i staden.',
 ['Vilka färger har du hemma, och varför valde du dem?', 'Tycker du om neutrala färger eller starka färger?', 'Var ser du signalfärger i din vardag?', 'Har du någon gång valt färg efter ett färgprov som såg annorlunda ut på väggen?'])
fs = [{'text': 'De flesta trycksaker trycks med fyra tryckfärger: cyan, magenta, gul och svart (CMYK); skärmar visar färger med rött, grönt och blått ljus (RGB).', 'source': 'Nationalencyklopedin, uppslagsorden fyrfärgstryck och RGB', 'checked': '2026-11-27', 'recheck': 'aldrig'}]
v4(192, 'fargpaletter', 'Färger och bokstäver', '{色|いろ}と{文字|もじ}',
   'Du lär dig att välja och beskriva färger för en design, hur en färgpalett byggs upp och när färger känns harmoniska, och att tala om hur en text blir lätt att läsa.',
   'デザインの{色|いろ}を{選|えら}んで{説明|せつめい}し、カラーパレットの{組|く}み{立|た}て{方|かた}や、{色|いろ}が{調和|ちょうわ}して{見|み}えるのはどんなときかを{学|まな}びます。また、{文章|ぶんしょう}を{読|よ}みやすくする{方法|ほうほう}についても{話|はな}せるようになります。',
   'B1', reading, conv, tags=['design', 'konst', 'kultur'], factSources=fs)
