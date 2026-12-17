import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
reading = ('Hur en förundersökning går till', [
 'När polisen får veta att ett brott kan ha skett ska de inleda en förundersökning. Det är den utredning som ska ta reda på vad som har hänt, vem som kan misstänkas och om bevisen räcker för att saken ska tas upp i domstol. Polisen ska leta efter både det som talar för och det som talar emot att en person har gjort det.',
 'Förundersökningen leds av en förundersökningsledare. I enkla fall är det en polis, men i svårare fall leder en jurist arbetet. Förundersökningsledaren fattar de viktiga besluten, till exempel om husrannsakan.',
 'Under utredningen har polisen flera sätt att samla bevis. Vid en kroppsvisitation undersöker polisen en persons kläder, fickor och väskor. En kroppsbesiktning är allvarligare, eftersom man då undersöker själva kroppen, till exempel genom ett blodprov.',
 'Polisen kan också ta i beslag saker som kan bli bevis, till exempel en dator eller en telefon. Ofta handlar det om stöldgods, alltså saker som någon har tagit från andra. Varje beslag skrivs in i ett protokoll, så att man vet var och när saken hittades.',
 'Ibland får polisen hjälp av en polishund. Hunden kan leta efter personer i skogen eller hitta saker som någon har gömt. Men alla förundersökningar leder inte till domstol. Om polisen inte hittar någon som kan misstänkas, eller om bevisen inte räcker, kan förundersökningen läggas ner.'],
 [ch('q1', 'detail', 'Vem fattar de viktiga besluten i en förundersökning?', ['Förundersökningsledaren', 'Polishunden', 'Den misstänkta personen', 'Vittnena'],
     'Förundersökningsledaren fattar de viktiga besluten, till exempel om husrannsakan.', '{重要|じゅうよう}な{決定|けってい}をするのは{捜査指揮官|そうさしきかん}です。'),
  tf('q2', 'inference', 'Polisen ska bara leta efter bevis mot den misstänkta personen.', False,
     'Polisen ska leta efter både det som talar för och det som talar emot att en person har gjort det.', '{警察|けいさつ}は、その{人|ひと}がやったことを{示|しめ}すものと、やっていないことを{示|しめ}すものの{両方|りょうほう}を{探|さが}さなければなりません。'),
  ch('q3', 'usage', 'Vilket ord passar? Polisen tar ett blodprov från en person. Det är en …', ['kroppsbesiktning', 'kroppsvisitation', 'förundersökning', 'utredning'],
     'En kroppsbesiktning är allvarligare, eftersom man då undersöker själva kroppen, till exempel genom ett blodprov.', '{血液|けつえき}を{採|と}るなど{体|からだ}そのものを{調|しら}べることを「kroppsbesiktning（{身体検査|しんたいけんさ}）」と{言|い}います。'),
  tf('q4', 'detail', 'Varje beslag skrivs in i ett protokoll.', True,
     'Varje beslag skrivs in i ett protokoll, så att man vet var och när saken hittades.', '{押収品|おうしゅうひん}はすべて{記録|きろく}に{書|か}かれ、いつどこで{見|み}つかったかがわかるようにします。'),
  ch('q5', 'inference', 'Vad kan hända om bevisen inte räcker?', ['Förundersökningen kan läggas ner', 'Saken går direkt till domstol', 'Polisen måste ta en polishund', 'Den misstänkta personen döms ändå'],
     'Om polisen inte hittar någon som kan misstänkas, eller om bevisen inte räcker, kan förundersökningen läggas ner.', '{証拠|しょうこ}が{足|た}りなければ、{予備捜査|よびそうさ}は{打|う}ち{切|き}られることがあります。')])
conv = ('Ni pratar om hur polisen arbetar för att lösa ett brott.',
 ['Vad tror du är det svåraste i en förundersökning?', 'Varför ska polisen leta efter bevis både för och emot den misstänkta personen?',
  'Vad tycker du om att polisen får ta saker i beslag?', 'Har du sett en polishund arbeta? Vad gjorde den?'])
fd(71, 'forundersokningens-gang', 'Förundersökningens gång', '{予備捜査|よびそうさ}の{流|なが}れ',
   'Lär dig förklara hur en förundersökning inleds och leds, hur polisen samlar bevis och varför en förundersökning ibland läggs ner.',
   '{予備捜査|よびそうさ}がどのように{始|はじ}まり{指揮|しき}されるか、{警察|けいさつ}がどうやって{証拠|しょうこ}を{集|あつ}めるか、そしてなぜ{捜査|そうさ}が{打|う}ち{切|き}られることがあるのかを{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['juridik', 'polis'])
