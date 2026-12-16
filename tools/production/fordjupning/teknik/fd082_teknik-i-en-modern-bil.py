import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
fix('s.avgassystem.1', defSv='Alla rör och delar som leder bort gaserna från motorn och släpper ut dem bakom bilen.')
fix('s.avgasrör.1', defSv='Röret bak på bilen där gaserna från motorn kommer ut.')
reading = ('Elektronik, värme och ljus', [
 'En modern bil är full av elektronik. Överallt sitter sensorer, små saker som känner av och mäter något, till exempel temperaturen i motorn eller hur fort hjulen snurrar. Sensorerna skickar sina värden till en styrenhet, en liten dator som bestämmer vad bilen ska göra. En ny bil kan ha mer än femtio styrenheter.',
 'Mycket av elektroniken finns där för att göra resan bekväm. Med centrallåset låser man alla dörrar på en gång, ofta med en knapp på nyckeln. Fönsterhissen för rutan upp och ner när man trycker på en knapp. På vintern kan man slå på sätesvärmen, så att sätet blir varmt.',
 'I norra Sverige är vintern lång och kall. Där använder många en motorvärmare, som man kopplar till ett eluttag en stund före resan. Då är motorn varm när man startar. Det blir lättare att starta bilen, motorn tar mindre skada och utsläppen blir lägre de första minuterna.',
 'När man kör i mörker på en väg utan lampor kan man använda helljus, bilens starkaste ljus. Men när en bil kommer emot måste man blända av, så att den andra föraren inte blir bländad och inte ser något.',
 'Gaserna från motorn leds bort genom avgassystemet, en rad rör och delar under bilen. De kommer ut genom avgasröret bak på bilen. Om avgassystemet har ett hål kan farliga gaser komma in i bilen, och bilen låter mer. Därför tittar man alltid på avgassystemet när bilen kontrolleras.'],
 [ch('q1', 'detail', 'Vad gör en styrenhet?', ['Den bestämmer vad bilen ska göra', 'Den mäter temperaturen', 'Den låser dörrarna', 'Den värmer motorn'],
     'Sensorerna skickar sina värden till en styrenhet, en liten dator som bestämmer vad bilen ska göra.', 'コントロールユニットはセンサーの{値|あたい}を{受|う}け{取|と}り、{車|くるま}が{何|なに}をするかを{決|き}める{小|ちい}さなコンピューターです。'),
  tf('q2', 'detail', 'Med centrallåset låser man en dörr i taget.', False,
     'Med centrallåset låser man alla dörrar på en gång, ofta med en knapp på nyckeln.', '{集中|しゅうちゅう}ドアロックでは、すべてのドアを{一度|いちど}にロックします。'),
  ch('q3', 'usage', 'Vad måste man göra när en bil kommer emot i mörkret?', ['Blända av', 'Slå på helljus', 'Slå på sätesvärmen', 'Koppla in motorvärmaren'],
     'Men när en bil kommer emot måste man blända av, så att den andra föraren inte blir bländad och inte ser något.', '{対向車|たいこうしゃ}が{来|き}たら、{相手|あいて}のドライバーがまぶしくならないようにロービームに{切|き}り{替|か}えます。'),
  tf('q4', 'inference', 'En motorvärmare kan göra att bilen släpper ut mindre en kall morgon.', True,
     'Det blir lättare att starta bilen, motorn tar mindre skada och utsläppen blir lägre de första minuterna.', 'エンジンが{温|あたた}まっていると、{最初|さいしょ}の{数分間|すうふんかん}の{排出|はいしゅつ}が{少|すく}なくなります。'),
  ch('q5', 'inference', 'Varför är ett hål i avgassystemet farligt?', ['Farliga gaser kan komma in i bilen', 'Rutan kan gå sönder', 'Helljuset slutar fungera', 'Sätet blir kallt'],
     'Om avgassystemet har ett hål kan farliga gaser komma in i bilen, och bilen låter mer.', '{排気系|はいきけい}に{穴|あな}があると、{危険|きけん}なガスが{車内|しゃない}に{入|はい}ってくることがあります。')])
conv = ('Ni pratar om teknik och komfort i bilar.',
 ['Vilken teknik i en bil tycker du är mest användbar?', 'Har du kört bil i mörker på en väg utan lampor? Hur var det?',
  'Behöver man motorvärmare där du kommer ifrån?', 'Tror du att bilar har för mycket elektronik i dag?'])
fd(82, 'teknik-i-en-modern-bil', 'Teknik i en modern bil', '{現代|げんだい}の{車|くるま}の{技術|ぎじゅつ}',
   'Lär dig förklara hur sensorer och styrenheter styr en bil, vad elektroniken gör för föraren och hur man kör säkert i mörker och kyla.',
   'センサーとコントロールユニットがどのように{車|くるま}を{制御|せいぎょ}するか、{電子機器|でんしきき}がドライバーのために{何|なに}をするか、そして{暗|くら}さや{寒|さむ}さの{中|なか}で{安全|あんぜん}に{運転|うんてん}する{方法|ほうほう}を{説明|せつめい}できるようになります。',
   'B1', reading, conv, tags=['fordon', 'bil'])
