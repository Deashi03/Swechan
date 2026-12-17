import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fo import *
fix('s.mygga.2', defSv='(vardagligt) En mycket liten mikrofon som man sätter på kläderna.')
reading = ('Från mikrofon till högtalare', [
 'När någon talar på ett möte eller sjunger på en konsert, går ljudet en lång väg. Det börjar i en mikrofon, går till en förstärkare som gör det starkare och kommer ut ur högtalarna. Allt detta kallas tillsammans en ljudanläggning.',
 'Den som har som yrke att ta hand om ljudet kallas ljudtekniker. Före ett möte väljer ljudteknikern rätt mikrofon till varje person. Den som vill stå still kan tala i en mikrofon på ett mikrofonstativ. Den som vill gå runt får en mygga, en mycket liten mikrofon som sitter på kläderna, så att händerna är fria.',
 'Ett vanligt problem är rundgång. Det händer när ljudet från högtalaren kommer in i mikrofonen igen, förstärks och kommer ut ännu starkare. Man hör ett plötsligt, högt och gällt ljud. Man undviker det genom att sänka volymen eller flytta mikrofonen bort från högtalaren.',
 'Om det sprakar i en högtalare beror det ofta på en dålig sladd eller ett kontaktdon som sitter löst. Under en konsert måste ljudteknikern hela tiden läsa av mätare som visar hur starkt ljudet är. På äldre mätare visar en visare värdet, på nyare syns det på en skärm.',
 'Ljudteknik används också i vardagen. Brusreducerande hörlurar fångar upp ljudet runt omkring med små mikrofoner och skickar ut ett motsatt ljud, så att man nästan inte hör trafiken eller flygplanet.'],
 [ch('q1', 'detail', 'Vad gör en förstärkare?', ['Gör ljudet starkare', 'Tar bort ljudet runt omkring', 'Håller mikrofonen på rätt höjd', 'Visar hur starkt ljudet är'],
     'Det börjar i en mikrofon, går till en förstärkare som gör det starkare och kommer ut ur högtalarna.', 'アンプは{音|おと}を{大|おお}きくします。'),
  tf('q2', 'detail', 'En mygga är en stor mikrofon på ett mikrofonstativ.', False,
     'Den som vill gå runt får en mygga, en mycket liten mikrofon som sitter på kläderna, så att händerna är fria.', '「mygga」は{服|ふく}につけるとても{小|ちい}さなマイクです。'),
  ch('q3', 'usage', 'Vad kallas det höga, gälla ljudet när ljudet från högtalaren kommer in i mikrofonen igen?', ['Rundgång', 'Brus', 'Förstärkare', 'Visare'],
     'Det händer när ljudet från högtalaren kommer in i mikrofonen igen, förstärks och kommer ut ännu starkare.', 'スピーカーの{音|おと}がまたマイクに{入|はい}って{起|お}こる{音|おと}は「rundgång（ハウリング）」です。'),
  tf('q4', 'inference', 'Det kan hjälpa att kontrollera sladdarna om det sprakar i en högtalare.', True,
     'Om det sprakar i en högtalare beror det ofta på en dålig sladd eller ett kontaktdon som sitter löst.', 'ガリガリ{音|おと}は、コードやコネクターの{問題|もんだい}であることが{多|おお}いです。'),
  ch('q5', 'inference', 'Hur fungerar brusreducerande hörlurar, enligt texten?', ['De skickar ut ett motsatt ljud', 'De gör musiken starkare', 'De stänger av mobilen', 'De har en visare'],
     'Brusreducerande hörlurar fångar upp ljudet runt omkring med små mikrofoner och skickar ut ett motsatt ljud, så att man nästan inte hör trafiken eller flygplanet.', 'まわりの{音|おと}をマイクで{拾|ひろ}い、{反対|はんたい}の{音|おと}を{出|だ}して{消|け}します。')])
conv = ('Ni pratar om ljud på möten, konserter och i vardagen.',
 ['Har du hört rundgång på ett möte eller en konsert? Vad hände?', 'Har du talat i en mikrofon inför många människor? Hur kändes det?',
  'Använder du brusreducerande hörlurar? När?', 'Skulle du vilja arbeta som ljudtekniker? Varför eller varför inte?'])
fo(240, 'hogtalare-och-mikrofoner', 'Högtalare och mikrofoner', 'スピーカーとマイク',
   'Lär dig förklara hur ljud går från en mikrofon till en högtalare, vad som kan gå fel och hur man löser det.',
   '{音|おと}がマイクからスピーカーまでどう{伝|つた}わるか、どんな{問題|もんだい}が{起|お}こりうるか、そしてそれをどう{解決|かいけつ}するかを{説明|せつめい}できるようになります。',
   'B1', reading, conv, tags=['teknik', 'ljud'])
