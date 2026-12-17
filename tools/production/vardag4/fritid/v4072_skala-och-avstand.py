import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v4 import *
fix('s.höjdkurva.1', explanation={
    'sv': 'Höjdkurvor är tunna linjer, ofta bruna, som visar hur marken går upp och ner. Varje linje förbinder platser som ligger på samma höjd över havet. En kulle ser ut som ringar inuti varandra. Där höjdkurvorna ligger tätt är det brant, och där de ligger långt från varandra är marken flack.',
    'ja': '{等高線|とうこうせん}は、{土地|とち}の{起伏|きふく}を{示|しめ}す{細|ほそ}い{線|せん}で、たいてい{茶色|ちゃいろ}です。それぞれの{線|せん}は{海抜|かいばつ}が{同|おな}じ{場所|ばしょ}を{結|むす}んでいます。{丘|おか}は{輪|わ}が{何重|なんじゅう}にも{重|かさ}なったように{見|み}えます。{線|せん}の{間隔|かんかく}が{狭|せま}いところは{急|きゅう}な{斜面|しゃめん}、{離|はな}れているところは{平|たい}らな{土地|とち}です。'})
reading = ('Upp på berget', [
 'Yuki och hennes kompis Emma bor i en stuga i Jämtland och ska vandra upp på ett berg. Först tittar de på en översiktskarta över hela området. Där ser berget ut att ligga nära, men det är svårt att se stigarna.',
 'Därför tar Emma fram en mer detaljerad karta med skalan 1:50 000. – En centimeter på kartan är en halv kilometer i verkligheten, säger hon. Yuki lägger ett snöre längs stigen och jämför det med skalstocken. Sträckan är ungefär sju kilometer.',
 '– Men titta på höjdkurvorna, säger Emma. Nära toppen ligger de mycket tätt, så där är det brant. Höjdskillnaden från stugan till toppen är nästan 400 meter. Det kommer att ta tid.',
 'Innan de går tittar Emma på vindflöjeln på taket. Den rör sig nästan inte, så det blåser bara lite. En stare sitter på den och sjunger.',
 'På kvällen vill Yuki ringa sin mamma i Tokyo, men hon kommer ihåg tidsskillnaden. På sommaren ligger Japan sju timmar före Sverige, så där är det redan mitt i natten. I stället ringer hon sin bror på Hawaii. – Mellan Japan och Hawaii går datumgränsen, säger hon till Emma. När det är måndag morgon i Tokyo är det fortfarande söndag på Hawaii.'],
 [ch('q1', 'detail', 'Varför tar Emma fram en annan karta?', ['Det är svårt att se stigarna på översiktskartan', 'Översiktskartan är för gammal', 'Berget finns inte på översiktskartan', 'Yuki vill ha en karta på japanska'],
     'Där ser berget ut att ligga nära, men det är svårt att se stigarna.', '{広域図|こういきず}では{山道|やまみち}が{見|み}えにくいからです。'),
  ch('q2', 'usage', 'Hur ser Emma att det är brant nära toppen?', ['Höjdkurvorna ligger tätt där', 'Skalstocken är kort där', 'Stigen är röd där', 'Vindflöjeln visar det'],
     'Nära toppen ligger de mycket tätt, så där är det brant.', '{頂上|ちょうじょう}の{近|ちか}くでは{等高線|とうこうせん}の{間隔|かんかく}がとても{狭|せま}いので、{急|きゅう}な{斜面|しゃめん}だとわかります。'),
  ch('q3', 'detail', 'Vad sitter på vindflöjeln?', ['En stare', 'En kråka', 'En katt', 'En flagga'],
     'En stare sitter på den och sjunger.', '{風見|かざみ}の{上|うえ}にはホシムクドリがとまって{鳴|な}いています。'),
  tf('q4', 'inference', 'Yuki väntar med att ringa sin mamma, eftersom det är natt i Tokyo.', True,
     'På sommaren ligger Japan sju timmar före Sverige, så där är det redan mitt i natten.', '{夏|なつ}は{日本|にほん}がスウェーデンより7{時間|じかん}{進|すす}んでいるので、{東京|とうきょう}はもう{真夜中|まよなか}です。だからお{母|かあ}さんには{電話|でんわ}しません。'),
  tf('q5', 'detail', 'Höjdskillnaden från stugan till toppen är ungefär 100 meter.', False,
     'Höjdskillnaden från stugan till toppen är nästan 400 meter.', '{小屋|こや}から{頂上|ちょうじょう}までの{高低差|こうていさ}は400メートル{近|ちか}くあります。')])
conv = ('Ni pratar om kartor, avstånd och tid på olika platser i världen.',
 ['Hur läser du helst kartor: i mobilen eller på papper?', 'Vilket är det högsta berg du har gått upp på?',
  'Hur gör du när du ska ringa någon i ett land med stor tidsskillnad?', 'Har du rest över datumgränsen? Hur kändes det?'])
v4(72, 'skala-och-avstand', 'Kartor, höjder och tidsskillnad', '{地図|ちず}、{高|たか}さ、{時差|じさ}',
   'Lär dig läsa skala och höjdkurvor på en karta för att planera en vandring, och förklara tidsskillnaden mellan Sverige och andra länder.',
   '{地図|ちず}の{縮尺|しゅくしゃく}や{等高線|とうこうせん}を{読|よ}んでハイキングの{計画|けいかく}を{立|た}て、スウェーデンとほかの{国|くに}との{時差|じさ}を{説明|せつめい}できるようになります。',
   'B1', reading, conv, tags=['natur', 'geografi', 'kartor'],
   factSources=[('Skalan 1:50 000 betyder att 1 centimeter på kartan motsvarar 500 meter i verkligheten.', 'Lantmäteriet, ”Kartans skala”', 'aldrig'),
                ('Japan ligger 8 timmar före Sverige på vintern och 7 timmar före under svensk sommartid; datumgränsen går i Stilla havet mellan Japan och Hawaii.', 'timeanddate.com; Nationalencyklopedin, ”datumgräns”', 'årligen')])
