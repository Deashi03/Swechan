import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
reading = ('När något går fel i luften', [
 'Flygolyckor är i dag mycket ovanliga. En viktig orsak är att man lär sig av varje olycka. När något allvarligt har hänt utreder en haverikommission vad som gick fel. I Sverige heter den Statens haverikommission. Den letar inte efter någon att straffa. Målet är att förstå vad som hände, så att samma sak inte händer igen.',
 'En viktig källa för utredningen är den svarta lådan. Den sparar allt som piloterna säger och allt som planets mätare visar under resan. Lådan är byggd för att klara eld och vatten. Trots namnet är den oftast orange, så att den är lätt att hitta.',
 'Många risker finns vid start och landning. Då flyger planet lågt, och där flyger också fåglarna. En fågelkollision kan skada nosen, vingarna eller motorn. Ibland leder den till ett motorhaveri, alltså att en motor stannar. Det betyder inte att planet faller. Ett passagerarplan med två motorer kan flyga vidare och landa med bara en.',
 'På vintern är isbildning en stor risk. Is på vingarna ändrar deras form och gör planet tyngre, så att vingarna ger mindre lyftkraft. Därför måste man avisa planen strax före starten. En bil med en lång arm sprutar varm vätska över vingarna, och vätskan smälter isen och skyddar mot ny is en kort stund.',
 'Säkerheten handlar också om arbetet på marken. Planen har en kort inspektion varje dag och stora inspektioner med några års mellanrum. Även passagerarna kan bidra. Före starten visar kabinpersonalen en säkerhetsgenomgång, där man får veta hur man använder bältet och flytvästen och var nödutgångarna finns. Den är värd att lyssna på, även om man har flugit många gånger.'],
 [ch('q1', 'detail', 'Vad är målet för en haverikommission?', ['Att förstå vad som hände', 'Att straffa piloten', 'Att stänga flygplatsen', 'Att köpa nya plan'],
     'Målet är att förstå vad som hände, så att samma sak inte händer igen.', '{目的|もくてき}は、{同|おな}じことが{二度|にど}と{起|お}こらないように、{何|なに}が{起|お}きたのかを{理解|りかい}することです。'),
  tf('q2', 'detail', 'Den svarta lådan är oftast svart.', False,
     'Trots namnet är den oftast orange, så att den är lätt att hitta.', '{名前|なまえ}とは{違|ちが}って、ブラックボックスはたいていオレンジ{色|いろ}です。'),
  ch('q3', 'inference', 'Varför händer fågelkollisioner oftast vid start och landning?', ['Planet och fåglarna flyger lågt', 'Det är mörkt då', 'Motorerna är avstängda', 'Det är vinter då'],
     'Då flyger planet lågt, och där flyger också fåglarna.', '{離着陸|りちゃくりく}のときは{飛行機|ひこうき}が{低|ひく}く{飛|と}び、そこには{鳥|とり}も{飛|と}んでいるからです。'),
  ch('q4', 'usage', 'Vad gör man när man avisar ett plan?', ['Tar bort is från det', 'Fyller på bränsle', 'Byter en motor', 'Visar var nödutgångarna finns'],
     'Därför måste man avisa planen strax före starten.', '「avisa」とは、{飛行機|ひこうき}から{氷|こおり}を{取|と}り{除|のぞ}くことです。'),
  tf('q5', 'inference', 'Ett plan med två motorer kan landa även om den ena motorn stannar.', True,
     'Ett passagerarplan med två motorer kan flyga vidare och landa med bara en.', 'エンジンが{二|ふた}つある{旅客機|りょかくき}は、{一|ひと}つだけでも{飛|と}び{続|つづ}けて{着陸|ちゃくりく}できます。')])
conv = ('Ni pratar om säkerheten när man flyger.',
 ['Brukar du lyssna på säkerhetsgenomgången? Varför eller varför inte?', 'Har du suttit i ett plan som avisades? Hur lång tid tog det?',
  'Varför tror du att haverikommissionen inte letar efter någon att straffa?', 'Är du rädd för att flyga? Vad gör dig lugn?'])
fd(333, 'olyckor-och-risker-i-luften', 'Olyckor och risker i luften', '{空|そら}の{事故|じこ}と{危険|きけん}',
   'Lär dig förklara vilka risker som finns när man flyger, hur man skyddar planen mot dem och hur man lär sig av olyckor.',
   '{飛行機|ひこうき}で{飛|と}ぶときにどんな{危険|きけん}があるか、どう{飛行機|ひこうき}を{守|まも}るか、そして{事故|じこ}からどう{学|まな}ぶかを{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['flyg', 'säkerhet'])
