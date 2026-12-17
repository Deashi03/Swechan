import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from gk import *
# Ordet lämmel lärs inte ut på vägen; därför beskrivs lämlarna som ”ett litet djur i fjällen som liknar en mus”.
fix('s.lämmelår.1',
    defSv='Ett år då det plötsligt finns mycket många av ett litet djur i fjällen som liknar en mus.',
    defJa='ネズミに{似|に}た{山|やま}の{小|ちい}さな{動物|どうぶつ}（レミング）が、{急|きゅう}にとても{多|おお}くなる{年|とし}。',
    examples=[{'sv': 'Under ett lämmelår ser man de små djuren överallt i fjällen.', 'ja': 'レミングが{大発生|だいはっせい}する{年|とし}には、{山|やま}のあちこちでその{小|ちい}さな{動物|どうぶつ}が{見|み}られます。'},
              {'sv': 'Fjällrävarna får många ungar under ett lämmelår.', 'ja': 'レミングの{大発生|だいはっせい}の{年|とし}には、ホッキョクギツネがたくさん{子|こ}を{産|う}みます。'}],
    explanation={'sv': 'Ett lämmelår är ett år då ett litet djur i fjällen, som liknar en mus, plötsligt blir mycket vanligt. Förr hände det ungefär vart tredje till vart femte år. Då ser man de små djuren överallt, och fjällräven och många fåglar får gott om mat. Året efter blir djuren ofta mycket få igen.',
                 'ja': '「lämmelår」は、ネズミに{似|に}た{山|やま}の{小|ちい}さな{動物|どうぶつ}（レミング）が{急|きゅう}にとても{多|おお}くなる{年|とし}のことです。{以前|いぜん}はだいたい3～5{年|ねん}に{一度|いちど}{起|お}こりました。そのときはあちこちでその{小|ちい}さな{動物|どうぶつ}が{見|み}られ、ホッキョクギツネや{多|おお}くの{鳥|とり}は{食|た}べ{物|もの}に{困|こま}りません。その{翌年|よくねん}には、たいていまたとても{少|すく}なくなります。'})
fix('s.inventera.1', explanation={
    'sv': 'Att inventera betyder att man går igenom något noga och skriver upp allt. I naturen betyder det att man räknar och tar reda på vilka växter eller djur som finns på en plats, ofta varje år. Då kan man se om en art blir vanligare eller ovanligare. Ordet används också om att räkna varor i en affär.',
    'ja': '「inventera」は、{何|なに}かを{細|こま}かく{調|しら}べてすべて{記録|きろく}することです。{自然|しぜん}の{分野|ぶんや}では、ある{場所|ばしょ}にどんな{植物|しょくぶつ}や{動物|どうぶつ}がいるかを、たいてい{毎年|まいとし}{数|かぞ}えて{調|しら}べることを{言|い}います。そうすると、ある{種|しゅ}が{増|ふ}えているか{減|へ}っているかがわかります。お{店|みせ}の{商品|しょうひん}の{棚卸|たなおろ}しにも{使|つか}います。'})
fix('s.livsmiljö.1', usageNote={
    'sv': 'Livsmiljö är det vanliga ordet. Habitat betyder nästan samma sak men är mer vetenskapligt och används mest i böcker och rapporter om natur.',
    'ja': '「livsmiljö」はふつうの{言葉|ことば}です。「habitat」もほぼ{同|おな}じ{意味|いみ}ですが、より{専門的|せんもんてき}で、おもに{自然|しぜん}についての{本|ほん}や{報告書|ほうこくしょ}で{使|つか}われます。'})
fix('s.habitat.1', examples=[
    {'sv': 'Maskarnas habitat är fuktiga platser under stenar.', 'ja': 'ミミズの{生息地|せいそくち}は、{石|いし}の{下|した}の{湿|しめ}った{場所|ばしょ}です。'},
    {'sv': 'Många habitat vid kusten har förstörts.', 'ja': '{海岸|かいがん}の{多|おお}くの{生息地|せいそくち}が{壊|こわ}されてきました。'}])
fix('s.livsmiljö.1', examples=[
    {'sv': 'Gamla skogar är en viktig livsmiljö för många fåglar.', 'ja': '{古|ふる}い{森|もり}は、{多|おお}くの{鳥|とり}にとって{大切|たいせつ}な{生息環境|せいそくかんきょう}です。'},
    {'sv': 'Många arter blir färre när deras livsmiljöer försvinner.', 'ja': '{生息環境|せいそくかんきょう}がなくなると、{多|おお}くの{種|しゅ}が{減|へ}っていきます。'}])
fix('s.tillgång.1', examples=[
    {'sv': 'I år är tillgången på bär god.', 'ja': '{今年|ことし}はベリーがたくさんあります。'},
    {'sv': 'När tillgången på möss är stor, får rävarna många ungar.', 'ja': 'ネズミがたくさんいると、キツネはたくさんの{子|こ}を{産|う}みます。'}])
fix('s.revir.1', examples=[{'sv': 'Fågeln sjunger för att visa att trädgården är hans revir.', 'ja': 'その{鳥|とり}は、この{庭|にわ}が{自分|じぶん}の{縄張|なわば}りだと{示|しめ}すために{鳴|な}きます。'}])
fix('s.häckplats.1', examples=[
    {'sv': 'Ön är en viktig häckplats för många fåglar.', 'ja': 'その{島|しま}は{多|おお}くの{鳥|とり}にとって{大切|たいせつ}な{営巣地|えいそうち}です。'},
    {'sv': 'Svalorna kommer tillbaka till samma häckplatser varje vår.', 'ja': 'ツバメは{毎年|まいとし}{春|はる}に、{同|おな}じ{営巣地|えいそうち}に{戻|もど}ってきます。'}])
reading = ('Var bor djuren?', [
 'Lisa är guide i ett naturområde utanför staden. I dag går hon runt med en skolklass. – Varje art har sin egen livsmiljö, säger hon. En arts habitat är den sorts plats där arten lever och hittar allt som den behöver.',
 'Vid en gammal ek stannar gruppen. Högt uppe i trädet finns ett hål. – Där har en fågel sin häckplats, säger Lisa. Gamla träd med hål är viktiga för många fåglar.',
 'Under en stor sten hittar barnen några maskar. – Maskar trivs där det är fuktigt och skuggigt, säger Lisa. Under stenen har maskarna ett gömställe och skydd mot solen.',
 'I kanten av skogen ser de spår efter rådjur. Där är tillgången på mat god: gräs, blad och buskar. Lisa berättar att rådjurshanen försvarar ett revir på våren och sommaren.',
 'Lisa brukar också inventera djur i fjällen. Där varierar tillgången på mat mycket från år till år. Under ett lämmelår finns det mat överallt, och då får fjällräven många ungar. – Om vi förstör livsmiljöerna, kan en art som förekommer här i dag vara borta om några år, säger hon.'],
 [ch('q1', 'detail', 'Vad är en arts habitat, enligt Lisa?', ['Den sorts plats där arten lever', 'Det som arten äter', 'Den tid då arten får ungar', 'Hur många individer det finns'],
     'En arts habitat är den sorts plats där arten lever och hittar allt som den behöver.', 'ある{種|しゅ}の{生息地|せいそくち}とは、その{種|しゅ}が{住|す}み、{必要|ひつよう}なものを{見|み}つける{場所|ばしょ}の{種類|しゅるい}です。'),
  ch('q2', 'detail', 'Var har maskarna sitt gömställe?', ['Under en stor sten', 'Högt uppe i eken', 'I ett hål i trädet', 'I kanten av skogen'],
     'Under stenen har maskarna ett gömställe och skydd mot solen.', 'ミミズは{石|いし}の{下|した}に{隠|かく}れ{場所|ばしょ}を{持|も}っています。'),
  ch('q3', 'usage', 'Vilket ord passar? ”Rådjurshanen försvarar sitt … mot andra hanar.”', ['revir', 'skydd', 'gömställe', 'lämmelår'],
     'Lisa berättar att rådjurshanen försvarar ett revir på våren och sommaren.', '{同|おな}じ{種|しゅ}のほかの{動物|どうぶつ}から{守|まも}る{場所|ばしょ}は「revir（{縄張|なわば}り）」です。'),
  tf('q4', 'inference', 'Rådjuren hittar mycket mat i kanten av skogen.', True,
     'Där är tillgången på mat god: gräs, blad och buskar.', '{森|もり}の{端|はし}には{草|くさ}や{葉|は}、{低木|ていぼく}がたくさんあり、{食|た}べ{物|もの}が{豊富|ほうふ}です。'),
  tf('q5', 'inference', 'Fjällräven får många ungar under år när det finns lite mat.', False,
     'Under ett lämmelår finns det mat överallt, och då får fjällräven många ungar.', 'ホッキョクギツネがたくさん{子|こ}を{産|う}むのは、{食|た}べ{物|もの}が{多|おお}い{年|とし}です。')])
conv = ('Ni pratar om djur och deras livsmiljöer.',
 ['Vilka djur har du sett i naturen nära ditt hem? Var lever de?', 'Har du sett ett djur som försvarar sitt revir, till exempel en fågel eller en katt?',
  'Vad kan människor göra för att skydda livsmiljöer i naturen?', 'Skulle du vilja hjälpa till att inventera fåglar eller växter? Varför?'])
facts = [
 ('Daggmaskar behöver fuktig jord och söker skydd under stenar, stubbar och död ved. Hackspettar och många andra fåglar häckar i hål i gamla träd.', 'Nationalencyklopedin, uppslagen ”daggmaskar” och ”hackspettar”', 'aldrig'),
 {'text': 'Rådjursbocken hävdar revir på våren och sommaren.', 'source': 'Svenska Jägareförbundet, ”Rådjur”; Nationalencyklopedin, ”rådjur”', 'checked': '2026-12-03', 'recheck': 'aldrig'},
 ('Fjällämmelns lämmelår har återkommit ungefär vart tredje till femte år men har blivit mer oregelbundna; fjällräven får många ungar under goda lämmelår.', 'SLU Artdatabanken, ”Fjällämmel”; Naturvårdsverket, ”Åtgärdsprogram för fjällräv”', 'årligen'),
]
gk(244, 'livsmiljo-och-habitat', 'Livsmiljö och habitat', '{生息環境|せいそくかんきょう}と{生息地|せいそくち}',
   'Lär dig beskriva var djur lever och vad de behöver där, och varför det är viktigt att skydda deras livsmiljöer.',
   '{動物|どうぶつ}がどこに{住|す}み、そこで{何|なに}を{必要|ひつよう}としているかを{説明|せつめい}し、{生息環境|せいそくかんきょう}を{守|まも}ることがなぜ{大切|たいせつ}かを{学|まな}びます。',
   'B2', reading, conv, tags=['natur', 'ekologi'], factSources=facts)
