import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
fix('s.energiåtervinning.1', explanation={
    'sv': 'Energiåtervinning betyder att man bränner avfall i en särskild stor ugn och använder värmen. I Sverige blir den till fjärrvärme som värmer upp hus, och ofta också till el. Det är bättre än att gräva ner soporna i marken, men sämre än materialåtervinning.',
    'ja': '「energiåtervinning」は、{専用|せんよう}の{施設|しせつ}でごみを{燃|も}やし、その{熱|ねつ}を{使|つか}うことです。スウェーデンでは、{家|いえ}を{暖|あたた}める{地域暖房|ちいきだんぼう}になり、{電気|でんき}にもなることがよくあります。ごみを{地面|じめん}に{埋|う}めるよりはよいですが、マテリアルリサイクルには{及|およ}びません。'})
fix('s.materialåtervinning.1', synonyms=[{'senseId': 's.återvunnen.1', 'relation': 'related'}], explanation={
    'sv': 'Materialåtervinning betyder att materialet i en gammal sak används igen. Gamla burkar blir nya burkar, tidningar blir nytt papper och glas blir nytt glas. Det är bättre för miljön än att bränna avfallet, eftersom man behöver mindre nya råvaror. Glas och metall kan man använda igen många gånger.',
    'ja': '「materialåtervinning」は、{古|ふる}いものの{素材|そざい}をもう{一度|いちど}{使|つか}うことです。{古|ふる}い{缶|かん}は{新|あたら}しい{缶|かん}に、{新聞|しんぶん}は{新|あたら}しい{紙|かみ}に、ガラスは{新|あたら}しいガラスになります。{新|あたら}しい{原料|げんりょう}が{少|すく}なくてすむので、ごみを{燃|も}やすより{環境|かんきょう}によい{方法|ほうほう}です。ガラスや{金属|きんぞく}は{何度|なんど}でも{使|つか}い{直|なお}せます。'})
fix('s.ansamlas.1', examples=[
    {'sv': 'Gifterna ansamlas i fiskarnas fett.', 'ja': '{毒|どく}は{魚|さかな}の{脂肪|しぼう}に{蓄積|ちくせき}します。'},
    {'sv': 'Gifterna har ansamlats i havsörnarna under många år.', 'ja': '{毒|どく}は{何年|なんねん}もかけて、オジロワシの{体|からだ}に{蓄積|ちくせき}してきました。'}])
fix('s.fettvävnad.1', examples=[
    {'sv': 'Isbjörnar har tjock fettvävnad under huden.', 'ja': 'ホッキョクグマは{皮膚|ひふ}の{下|した}に{厚|あつ}い{脂肪組織|しぼうそしき}があります。'},
    {'sv': 'Miljögifterna samlas i fiskens fettvävnad.', 'ja': '{有害化学物質|ゆうがいかがくぶっしつ}は、{魚|さかな}の{脂肪組織|しぼうそしき}にたまります。'}])
reading = ('Från soppåse till nytt material', [
 'Det bästa sättet att minska avfallet är att köpa mindre och använda saker länge. Men det som ändå blir avfall kan tas om hand på olika sätt. Materialåtervinning är bäst: då används materialet i en gammal sak igen, och man behöver mindre nya råvaror. Energiåtervinning kommer på andra plats: då bränner man avfallet och använder värmen till fjärrvärme och el.',
 'För att materialåtervinningen ska fungera måste förpackningarna vara rena. Därför ska man skölja ur burkar och flaskor innan man lämnar dem. Man behöver inte diska dem, det räcker att få bort det mesta av innehållet. Kartonger kan man platta till, så att de tar mindre plats i soptunnan.',
 'Glaset sorteras på två sätt: färgat glas och ofärgat glas. Om man blandar dem, blir det nya glaset färgat, och då kan det inte användas till alla förpackningar. Glas kan smältas och bli nytt glas hur många gånger som helst. Också metall kan återvinnas många gånger, och en återvunnen burk av aluminium kräver bara en liten del av den energi som behövs för att göra en ny.',
 'Vissa ämnen ska man inte få in i kretsloppet. Långlivade miljögifter, till exempel PCB och vissa ämnen som gör kläder och papper vattentäta, bryts nästan inte ner alls. De följer med vattnet ut i sjöar och hav, där de tas upp av små djur.',
 'Sedan ansamlas gifterna i näringskedjan: fisken äter de små djuren, och fåglar och däggdjur äter fisken. Eftersom gifterna löser sig lätt i fett, samlas de i djurens fettvävnad, och halterna blir högst hos djuren högst upp i kedjan, som havsörn och isbjörn. Därför är det farligt om sådana ämnen kommer in i materialåtervinningen och hamnar i nya produkter.'],
 [ch('q1', 'detail', 'Vilket sätt att ta hand om avfall är bäst enligt texten?', ['Materialåtervinning', 'Energiåtervinning', 'Att bränna avfallet', 'Att gräva ner det'],
     'Materialåtervinning är bäst: då används materialet i en gammal sak igen, och man behöver mindre nya råvaror.', 'マテリアルリサイクルがいちばんよい{方法|ほうほう}です。'),
  tf('q2', 'usage', 'Man måste diska förpackningarna innan man lämnar dem till återvinning.', False,
     'Man behöver inte diska dem, det räcker att få bort det mesta av innehållet.', '{洗|あら}う{必要|ひつよう}はなく、{中身|なかみ}をだいたい{取|と}り{除|のぞ}けば{十分|じゅうぶん}です。'),
  ch('q3', 'inference', 'Varför ska man inte blanda färgat och ofärgat glas?', ['Det nya glaset blir färgat', 'Glaset går sönder', 'Det blir för tungt', 'Det kan inte smältas'],
     'Om man blandar dem, blir det nya glaset färgat, och då kan det inte användas till alla förpackningar.', 'まぜると{新|あたら}しいガラスに{色|いろ}がついてしまい、すべての{容器|ようき}には{使|つか}えなくなります。'),
  ch('q4', 'detail', 'Var samlas långlivade miljögifter i djurens kroppar?', ['I fettvävnaden', 'I benen', 'I blodet', 'I huden'],
     'Eftersom gifterna löser sig lätt i fett, samlas de i djurens fettvävnad, och halterna blir högst hos djuren högst upp i kedjan, som havsörn och isbjörn.', '{毒|どく}は{脂肪|しぼう}に{溶|と}けやすいので、{動物|どうぶつ}の{脂肪組織|しぼうそしき}にたまります。'),
  tf('q5', 'detail', 'Halterna av miljögifter blir högst hos djuren högst upp i näringskedjan.', True,
     'Eftersom gifterna löser sig lätt i fett, samlas de i djurens fettvävnad, och halterna blir högst hos djuren högst upp i kedjan, som havsörn och isbjörn.', '{有害化学物質|ゆうがいかがくぶっしつ}の{濃度|のうど}は、{食物連鎖|しょくもつれんさ}のいちばん{上|うえ}の{動物|どうぶつ}でもっとも{高|たか}くなります。')])
conv = ('Ni pratar om sopor, återvinning och miljögifter.',
 ['Hur sorterar du dina sopor hemma?', 'Vad är svårast att sortera, tycker du?',
  'Hur skiljer sig återvinningen i Japan från den i Sverige?', 'Köper du saker som är gjorda av återvunnet material?'])
fd(508, 'atervinning-och-miljogifter', 'Återvinning och miljögifter', 'リサイクルと{有害化学物質|ゆうがいかがくぶっしつ}',
   'Lär dig förklara hur man sorterar och återvinner avfall på rätt sätt och varför långlivade miljögifter samlas i djur högt upp i näringskedjan.',
   'ごみを{正|ただ}しく{分別|ぶんべつ}してリサイクルする{方法|ほうほう}と、{分解|ぶんかい}されにくい{有害化学物質|ゆうがいかがくぶっしつ}がなぜ{食物連鎖|しょくもつれんさ}の{上|うえ}のほうの{動物|どうぶつ}にたまるのかを{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['miljö', 'avfall'])
