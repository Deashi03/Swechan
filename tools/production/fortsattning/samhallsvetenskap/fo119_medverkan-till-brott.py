import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fo import *
fix('s.medbrottsling.1', examples=[
    {'sv': 'Polisen letar fortfarande efter hans medbrottsling.', 'ja': '{警察|けいさつ}はまだ{彼|かれ}の{共犯者|きょうはんしゃ}を{探|さが}しています。'},
    {'sv': 'Hon ville inte berätta vilka hennes medbrottslingar var.', 'ja': '{彼女|かのじょ}は{共犯者|きょうはんしゃ}がだれなのかを{話|はな}そうとしませんでした。'}])
fix('s.anstiftan.1', examples=[
    {'sv': 'Hon dömdes för anstiftan till misshandel.', 'ja': '{彼女|かのじょ}は{暴行|ぼうこう}の{教唆|きょうさ}で{有罪|ゆうざい}になりました。'},
    {'sv': 'Hon erkände att hon hade pratat med honom, men inte att det var anstiftan.', 'ja': '{彼女|かのじょ}は{彼|かれ}と{話|はな}したことは{認|みと}めましたが、それが{教唆|きょうさ}だったことは{認|みと}めませんでした。'}])
reading = ('Fler än en gärningsperson', [
 'Ett brott begås ofta av flera personer tillsammans. Enligt brottsbalken kan inte bara den som själv utför brottet få straff, utan också den som på något sätt medverkar. Det kallas medverkan till brott.',
 'Lagen skiljer mellan två former av medverkan. Den första är anstiftan. Den som anstiftar ett brott får en annan person att begå det, till exempel genom att uppmana, övertala eller betala henne. Den som anstiftar gör alltså inte brottet själv, men kan ändå få ett hårt straff.',
 'Den andra formen är medhjälp. Den som hjälper till med råd eller handling kan dömas för medhjälp. Det kan vara att köra bilen, att låna ut verktyg eller att hålla utkik vid hörnet medan någon annan bryter upp en dörr. Straffet för medhjälp är ofta lägre än för den som själv utför brottet.',
 'I nyheterna kallas den som har varit med och begått ett brott ofta för medbrottsling. I lagen säger man hellre att flera personer har medverkat.',
 'Vad händer om någon ångrar sig? Den som frivilligt slutar innan brottet är fullbordat och ser till att det inte blir av, kan slippa straff. Det gäller både den som utför brottet och den som medverkar.'],
 [ch('q1', 'detail', 'Vilka två former av medverkan nämner texten?', ['Anstiftan och medhjälp', 'Försök och förberedelse', 'Uppsåt och oaktsamhet', 'Brott och straff'],
     'Lagen skiljer mellan två former av medverkan.', '{共犯|きょうはん}には{教唆|きょうさ}と{幇助|ほうじょ}の{二|ふた}つの{形|かたち}があります。'),
  tf('q2', 'detail', 'Den som anstiftar ett brott måste själv utföra det för att få straff.', False,
     'Den som anstiftar gör alltså inte brottet själv, men kan ändå få ett hårt straff.', '{教唆|きょうさ}した{人|ひと}は{自分|じぶん}で{実行|じっこう}しなくても、{重|おも}い{罰|ばつ}を{受|う}けることがあります。'),
  ch('q3', 'usage', 'Vilket uttryck beskriver den som står vid hörnet och tittar efter polisen?', ['Hålla utkik', 'Ångra sig', 'Uppmana', 'Anstifta'],
     'Det kan vara att köra bilen, att låna ut verktyg eller att hålla utkik vid hörnet medan någon annan bryter upp en dörr.', '{角|かど}で{警察|けいさつ}が{来|こ}ないか{見|み}ているのは「hålla utkik（{見張|みは}りをする）」です。'),
  tf('q4', 'inference', 'Den som körde bilen till brottet får ofta ett lägre straff än den som utförde brottet.', True,
     'Straffet för medhjälp är ofta lägre än för den som själv utför brottet.', '{車|くるま}を{運転|うんてん}したのは{幇助|ほうじょ}なので、{刑|けい}は{実行|じっこう}した{人|ひと}より{軽|かる}いことが{多|おお}いです。'),
  ch('q5', 'inference', 'När kan den som ångrar sig slippa straff?', ['När hon slutar frivilligt och ser till att brottet inte blir av', 'När brottet redan är fullbordat', 'När hon har uppmanat någon annan', 'När hon bara hade medhjälp'],
     'Den som frivilligt slutar innan brottet är fullbordat och ser till att det inte blir av, kan slippa straff.', '{犯罪|はんざい}が{完成|かんせい}する{前|まえ}に{自分|じぶん}からやめて、{犯罪|はんざい}が{起|お}きないようにすれば、{罰|ばつ}を{免|まぬか}れることがあります。')])
conv = ('Ni läser en nyhet om ett brott där flera personer var med och diskuterar vem som bär mest ansvar.',
 ['Ska den som anstiftar ett brott få lika hårt straff som den som utför det?', 'Är det rätt att den som ångrar sig i tid kan slippa straff?',
  'Var går gränsen mellan att uppmana någon och att bara ge ett råd?', 'Varför tror du att straffet för medhjälp ofta är lägre?'])
fo(119, 'medverkan-till-brott', 'Medverkan till brott', '{犯罪|はんざい}への{関与|かんよ}',
   'Lär dig förklara hur flera personer kan dela ansvaret för ett brott och vad som skiljer olika sätt att medverka.',
   '{何人|なんにん}かが{犯罪|はんざい}の{責任|せきにん}をどう{分|わ}け{合|あ}うか、また{関与|かんよ}のしかたの{違|ちが}いを{説明|せつめい}できるようになります。',
   'C1', reading, conv, tags=['juridik', 'brott'])
