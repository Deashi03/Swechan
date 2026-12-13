import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fo import *
fix('s.folkinitiativ.1', explanation={
    'sv': 'Genom ett folkinitiativ kan vanliga människor själva ta upp en fråga. Om minst tio procent av dem som får rösta på orten skriver under, måste politikerna ta ställning till om det ska bli en lokal folkomröstning. De kan bara säga nej om minst två tredjedelar av dem är emot.',
    'ja': '「folkinitiativ」によって、{一般|いっぱん}の{住民|じゅうみん}が{自|みずか}ら{問題|もんだい}を{取|と}り{上|あ}げることができます。その{地域|ちいき}で{投票|とうひょう}できる{人|ひと}の10パーセント{以上|いじょう}が{署名|しょめい}すると、{議会|ぎかい}は{住民投票|じゅうみんとうひょう}を{行|おこな}うかどうかを{決|き}めなければなりません。{実施|じっし}しないと{決|き}めるには、{議員|ぎいん}の3{分|ぶん}の2{以上|いじょう}の{反対|はんたい}が{必要|ひつよう}です。'})
reading = ('När folket får säga ja eller nej', [
 'En folkomröstning handlar inte om partier, utan om en enda fråga. Väljarna får ofta välja mellan två eller tre alternativ, till exempel ja eller nej. I Sverige har alla folkomröstningar i hela landet varit rådgivande. Det betyder att de ger politikerna ett råd, men att politikerna själva fattar det riktiga beslutet.',
 'Före en folkomröstning diskuterar förespråkare och motståndare i flera månader. Förespråkarna talar för förslaget och försöker få andra att hålla med. Motståndarna är emot och visar varför förslaget är dåligt. Ibland blir hela landet splittrat, och även vänner och familjer kan tycka helt olika.',
 'Ett känt exempel är folkomröstningen om kärnkraft år 1980. Alla tre alternativen ville att Sverige skulle avveckla kärnkraften, men i olika takt. Ett annat exempel är folkomröstningen år 1994 om medlemskap i EU. Där röstade drygt hälften ja, och Sverige gick med i EU året efter.',
 'Även om en folkomröstning bara är rådgivande är utfallet viktigt. Det visar folkviljan, alltså vad de flesta människor vill. Det är svårt för politiker att gå emot folkviljan, eftersom väljarna kan straffa dem i nästa val.',
 'Det finns också lokala folkomröstningar i kommunerna. Genom ett folkinitiativ kan människor på en ort själva ta upp en fråga. Om minst tio procent av dem som får rösta skriver under, måste politikerna bestämma om det ska bli en folkomröstning.'],
 [ch('q1', 'detail', 'Vad handlade folkomröstningen år 1994 om?', ['Medlemskap i EU', 'Kärnkraft', 'En ny skola', 'Ett nytt valsystem'],
     'Ett annat exempel är folkomröstningen år 1994 om medlemskap i EU.', '1994{年|ねん}の{国民投票|こくみんとうひょう}は、EUへの{加盟|かめい}についてでした。'),
  tf('q2', 'detail', 'Alla tre alternativen år 1980 ville att kärnkraften skulle finnas kvar.', False,
     'Alla tre alternativen ville att Sverige skulle avveckla kärnkraften, men i olika takt.', '{三|みっ}つの{選択肢|せんたくし}はどれも、{速|はや}さは{違|ちが}っても{原子力|げんしりょく}を{廃止|はいし}するというものでした。'),
  ch('q3', 'usage', 'Vilket ord passar? Hon talar ofta för kärnkraft. Hon är en känd … för kärnkraft.', ['förespråkare', 'motståndare', 'folkvilja', 'medlemskap'],
     'Förespråkarna talar för förslaget och försöker få andra att hålla med.', 'あるものに{賛成|さんせい}してそれを{推|お}す{人|ひと}は「förespråkare（{推進派|すいしんは}）」です。'),
  tf('q4', 'inference', 'Politikerna i Sverige brukar lyssna på utfallet av en folkomröstning, fast de inte måste.', True,
     'Det är svårt för politiker att gå emot folkviljan, eftersom väljarna kan straffa dem i nästa val.', '{民意|みんい}に{反|はん}すると{次|つぎ}の{選挙|せんきょ}で{負|ま}けるおそれがあるので、{政治家|せいじか}は{結果|けっか}を{無視|むし}しにくいのです。'),
  ch('q5', 'detail', 'Vad behövs för att politikerna i en kommun ska behöva ta upp ett folkinitiativ?', ['Att minst tio procent av väljarna skriver under', 'Att alla partier är för', 'Att riksdagen säger ja', 'Att hälften av väljarna skriver under'],
     'Om minst tio procent av dem som får rösta skriver under, måste politikerna bestämma om det ska bli en folkomröstning.', '{有権者|ゆうけんしゃ}の10パーセント{以上|いじょう}が{署名|しょめい}すれば、{議会|ぎかい}は{住民投票|じゅうみんとうひょう}をするかどうかを{決|き}めなければなりません。')])
conv = ('Ni diskuterar om folkomröstningar är ett bra sätt att fatta beslut.',
 ['Vilka frågor tycker du passar för en folkomröstning, och vilka passar inte?', 'Ska en folkomröstning vara rådgivande eller bindande? Varför?',
  'Har du varit med om en fråga där din familj eller dina vänner var splittrade?', 'Finns det lokala folkomröstningar i Japan? Vad handlade de om?'])
fo(51, 'for-och-emot-i-en-folkomrostning', 'För och emot i en folkomröstning', '{国民投票|こくみんとうひょう}の{賛成|さんせい}と{反対|はんたい}',
   'Lär dig förklara hur en folkomröstning går till i Sverige, vad den betyder för politikerna och hur människor kan ta upp en fråga själva.',
   'スウェーデンで{国民投票|こくみんとうひょう}がどのように{行|おこな}われ、{政治家|せいじか}にとってどんな{意味|いみ}を{持|も}つか、そして{住民|じゅうみん}が{自|みずか}ら{問題|もんだい}を{取|と}り{上|あ}げる{方法|ほうほう}を{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['samhälle', 'val', 'demokrati'])
