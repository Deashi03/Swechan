import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
fix('s.provtagning.1', defSv='När man tar prover, till exempel blod, för att undersöka dem.',
    defJa='{血液|けつえき}などの{検体|けんたい}を{採|と}って{調|しら}べること。',
    explanation={'sv': 'Provtagning betyder att man tar små mängder blod eller något annat från kroppen, så att det kan undersökas på ett laboratorium. På många vårdcentraler finns en egen provtagning, och på morgonen kan man ofta komma dit utan tid. Ibland ska man inte äta innan, och då står det i kallelsen.',
                 'ja': '「provtagning」は、{血液|けつえき}などを{体|からだ}から{少|すこ}し{採|と}り、{検査室|けんさしつ}で{調|しら}べられるようにすることです。{多|おお}くの{診療所|しんりょうじょ}には{採血|さいけつ}・{検体|けんたい}{受付|うけつけ}があり、{朝|あさ}は{予約|よやく}なしで{行|い}けることがよくあります。{事前|じぜん}に{食事|しょくじ}をしてはいけない{場合|ばあい}もあり、そのときは{呼|よ}び{出|だ}し{状|じょう}に{書|か}いてあります。'})
reading = ('Vad berättar en grav?', [
 'Under tusentals år har människor i Sverige begravt sina döda på olika sätt. På bronsåldern byggde man ofta ett stort röse av stenar över graven, gärna högt uppe på ett berg nära havet. Senare var det vanligt att bränna den döda och lägga benen och askan i en urna av lera. Under järnåldern fick många byar ett gravfält, en plats med många gravar nära varandra.',
 'För arkeologer är gravar viktiga materiella spår. En grav med många och dyra föremål visar att den döda troligen hade hög status. Ett svärd, ett smycke av guld eller en häst i graven säger något om vem personen var, eller åtminstone om hur familjen ville att andra skulle se på henne eller honom.',
 'Föremålen kan också visa handelskontakter. Om man hittar glas från Rom eller mynt från Arabien i en grav i Sverige, vet man att varor kom långt ifrån. Med provtagning av ben och tänder kan forskare dessutom ta reda på vad människan åt och var hon växte upp.',
 'Men det är svårt att veta vad människorna tänkte. Varför lade man en kam eller en kruka med mat i graven? Trodde man att den döda skulle behöva dem efter döden? Här använder arkeologer ibland etnografiska studier, alltså kunskap om hur folk i andra delar av världen har levt och begravt sina döda.',
 'Till sist gör man ofta en rekonstruktion: en bild eller en modell av hur graven och begravningen kan ha sett ut. En god rekonstruktion bygger på fynden, men en del av den blir alltid spekulativ. Därför ska man alltid fråga sig vad som är fakta och vad som är en gissning.',
 ], [
  ch('q1', 'detail', 'Vad byggde man ofta över gravar på bronsåldern?', ['Ett röse av stenar', 'Ett hus av trä', 'En kyrka', 'En mur av lera'],
     'På bronsåldern byggde man ofta ett stort röse av stenar över graven, gärna högt uppe på ett berg nära havet.', '{青銅器時代|せいどうきじだい}には、{墓|はか}の{上|うえ}に{石|いし}を{積|つ}んだ{大|おお}きな{積石塚|つみいしづか}をよくつくりました。', correct=0),
  ch('q2', 'usage', 'Vad kan en grav med många dyra föremål visa?', ['Att personen hade hög status', 'Att personen var fattig', 'Att personen bodde i Rom', 'Att graven är ny'],
     'En grav med många och dyra föremål visar att den döda troligen hade hög status.', '{高価|こうか}な{副葬品|ふくそうひん}が{多|おお}い{墓|はか}は、{死者|ししゃ}の{地位|ちい}が{高|たか}かったことを{示|しめ}します。', correct=3),
  tf('q3', 'detail', 'Mynt från Arabien i en svensk grav kan visa handelskontakter.', True,
     'Om man hittar glas från Rom eller mynt från Arabien i en grav i Sverige, vet man att varor kom långt ifrån.', '{遠|とお}くの{国|くに}の{物|もの}は、{交易|こうえき}のつながりを{示|しめ}しています。'),
  ch('q4', 'usage', 'Varför använder arkeologer etnografiska studier?', ['För att förstå vad människor kan ha tänkt', 'För att datera mynt', 'För att bygga rösen', 'För att hitta guld'],
     'Här använder arkeologer ibland etnografiska studier, alltså kunskap om hur folk i andra delar av världen har levt och begravt sina döda.', '{他|ほか}の{地域|ちいき}の{人々|ひとびと}の{暮|く}らしや{葬|ほうむ}り{方|かた}の{知識|ちしき}から、{昔|むかし}の{人|ひと}の{考|かんが}えを{推測|すいそく}するためです。', correct=1),
  tf('q5', 'inference', 'En rekonstruktion visar alltid exakt hur det var.', False,
     'En god rekonstruktion bygger på fynden, men en del av den blir alltid spekulativ.', '{復元|ふくげん}には、いつも{推測|すいそく}の{部分|ぶぶん}があります。'),
 ])
conv = ('Ni pratar om vad gravar kan berätta om människor som levde för länge sedan.',
 ['Hur begraver man de döda i ditt land i dag?', 'Vad skulle en arkeolog kunna förstå om vår tid av våra gravar?', 'Är det rätt att gräva ut gamla gravar? Varför eller varför inte?', 'Hur kan man skilja mellan fakta och gissningar i en rekonstruktion?'])
fd(208, 'gravar-och-tolkningar', 'Gravar och tolkningar', '{墓|はか}と{解釈|かいしゃく}',
   'Lär dig hur människor i Sverige har begravt sina döda genom tiderna och hur arkeologer tolkar gravarna. Du kan förklara vad föremål i en grav kan visa och skilja mellan det man vet och det man gissar.',
   'スウェーデンの{人々|ひとびと}が{時代|じだい}ごとにどのように{死者|ししゃ}を{葬|ほうむ}ってきたか、そして{考古学者|こうこがくしゃ}が{墓|はか}をどう{解釈|かいしゃく}するかを{学|まな}びます。{墓|はか}の{中|なか}の{品|しな}から{何|なに}がわかるかを{説明|せつめい}し、わかっていることと{推測|すいそく}を{区別|くべつ}できるようになります。',
   'C1', reading, conv, tags=['arkeologi', 'gravar', 'metod'])
