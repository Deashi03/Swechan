import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fo import *
fix('s.lossa.2', defSv='Ta ut varorna ur en bil, ett tåg eller ett fartyg.', defJa='{車|くるま}、{列車|れっしゃ}、{船|ふね}から{荷物|にもつ}を{降|お}ろす。',
    examples=[{'sv': 'De lossar fartyget i hamnen.', 'ja': '{彼|かれ}らは{港|みなと}で{船|ふね}の{荷|に}を{降|お}ろします。'}])
fix('s.sexkantig.1', explanation={
    'sv': 'Något som är sexkantigt har sex sidor och sex hörn, som en snöflinga. På samma sätt säger man fyrkantig om något med fyra hörn. En mutter är också ofta sexkantig.',
    'ja': '「sexkantig」なものには、{雪|ゆき}の{結晶|けっしょう}のように、{六|むっ}つの{辺|へん}と{六|むっ}つの{角|かど}があります。{同|おな}じように、{角|かど}が{四|よっ}つのものは「fyrkantig」と{言|い}います。ナットもたいてい{六角形|ろっかくけい}です。'})
fix('s.fäste.3', defSv='En stark plats som soldater eller en grupp försvarar.', defJa='{兵士|へいし}やグループが{守|まも}る{強|つよ}い{場所|ばしょ}。',
    examples=[{'sv': 'Platsen på berget var ett viktigt fäste under medeltiden.', 'ja': '{山|やま}の{上|うえ}のその{場所|ばしょ}は、{中世|ちゅうせい}に{重要|じゅうよう}な{要塞|ようさい}でした。'}])

reading = ('Att sätta ihop delar med skruv, bult och nit', [
 'När man vill sätta ihop två delar så att de går att ta isär igen, använder man ofta skruvar eller bultar. En skruv skruvar man direkt in i trä eller i en plugg i väggen. En bult är grövre. Man sätter den genom ett hål i båda delarna och låser den på andra sidan med en mutter.',
 'Både skruvar, bultar och muttrar har gängor, alltså ett spår som går runt och runt. Gängorna på bulten måste passa gängorna inne i muttern. Om man drar åt för hårt kan gängorna gå sönder, och då sitter delarna inte fast längre.',
 'Under muttern lägger man ofta en bricka, en platt ring av metall. Brickan sprider trycket, så att muttern inte trycker sig in i materialet. Den gör också att muttern inte lossnar lika lätt när delen skakar. En skruv som har blivit lös måste man dra åt igen, annars kan delen falla av.',
 'Huvudet på en bult eller en mutter är oftast sexkantigt. Då kan man ta tag i det med en nyckel från flera håll. Många skruvar på cyklar och möbler har i stället ett sexkantigt hål i huvudet. Till dem behöver man en insexnyckel, ett litet böjt verktyg av metall. När man ska lossa en skruv vrider man åt vänster, och när man drar åt vrider man åt höger.',
 'Ett fäste är en del som håller fast något på en vägg eller en annan sak, till exempel en tv. Fästet sitter oftast med skruvar. Ibland vill man inte att delarna ska gå att ta isär. Då kan man använda nitar. En nit sätts genom ett hål och trycks ihop i båda ändar, så att den inte kan tas bort utan att man förstör den. Nitar finns till exempel på jeans och i gamla broar.'],
 [ch('q1', 'detail', 'Vad gör man med en bult på andra sidan av delarna?', ['Låser den med en mutter', 'Skruvar in den i trä', 'Sätter en nit i den', 'Trycker ihop den'],
     'Man sätter den genom ett hål i båda delarna och låser den på andra sidan med en mutter.', 'ボルトは{両方|りょうほう}の{部品|ぶひん}の{穴|あな}に{通|とお}し、{反対側|はんたいがわ}でナットで{締|し}めます。'),
  tf('q2', 'detail', 'En bricka gör att muttern lossnar lättare.', False,
     'Den gör också att muttern inte lossnar lika lätt när delen skakar.', 'ワッシャーがあると、{部品|ぶひん}が{揺|ゆ}れてもナットがゆるみにくくなります。'),
  ch('q3', 'usage', 'Vilket ord passar? ”Muttern sitter för hårt. Du måste ___ den innan du tar av hjulet.”', ['lossa', 'dra åt', 'lägga', 'tvätta'],
     'När man ska lossa en skruv vrider man åt vänster, och när man drar åt vrider man åt höger.', '{外|はず}せるようにゆるめることを「lossa」と{言|い}います。'),
  tf('q4', 'inference', 'Om man vill kunna ta isär delarna senare är nitar ett dåligt val.', True,
     'En nit sätts genom ett hål och trycks ihop i båda ändar, så att den inte kan tas bort utan att man förstör den.', 'リベットは{壊|こわ}さないと{外|はず}せないので、あとで{分解|ぶんかい}したいときには{向|む}きません。'),
  ch('q5', 'detail', 'Varför är huvudet på en bult ofta sexkantigt?', ['Så att man kan ta tag i det med en nyckel från flera håll', 'Så att bulten blir lättare', 'Så att den inte kan lossna', 'Så att gängorna passar'],
     'Då kan man ta tag i det med en nyckel från flera håll.', '{六角形|ろっかくけい}だと、いろいろな{方向|ほうこう}からレンチでつかめます。')])
conv = ('Ni pratar om att sätta ihop möbler och laga saker hemma.',
 ['Har du byggt en möbel själv? Vilka verktyg använde du?', 'Vad gör du om en skruv inte går att lossa?',
  'Finns det något hemma hos dig som sitter löst just nu?', 'Har du sett nitar någon annanstans än på jeans?'])
fo(44, 'skruvar-bultar-och-muttrar', 'Skruvar, bultar och muttrar', 'ねじ、ボルト、ナット',
   'Lär dig förklara hur man sätter ihop och tar isär delar med skruvar, bultar och muttrar, och vilket verktyg och vilken del som behövs när.',
   'ねじ、ボルト、ナットで{部品|ぶひん}を{組|く}み{立|た}てたり{分解|ぶんかい}したりする{方法|ほうほう}と、いつどの{道具|どうぐ}や{部品|ぶひん}が{必要|ひつよう}かを{説明|せつめい}できるようになります。',
   'B1', reading, conv, tags=['teknik', 'verktyg', 'montering'])
