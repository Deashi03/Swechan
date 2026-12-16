import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
fix('s.avfallstrappa.1', defSv='En bild av en trappa som visar i vilken ordning det är bäst att ta hand om avfall: först förebygga, sedan återbruk, återvinning, förbränna och sist gräva ner det i marken.',
 defJa='ごみをどの{順番|じゅんばん}で{扱|あつか}うのがよいかを{階段|かいだん}の{形|かたち}で{示|しめ}したもの。まずごみを{出|だ}さないようにし、{次|つぎ}にリユース、リサイクル、{焼却|しょうきゃく}、{最後|さいご}に{埋|う}め{立|た}て。',
 explanation={
 'sv': 'Avfallstrappan är ett sätt att visa vad som är bäst för miljön. Högst upp står att förebygga avfall, alltså att inte köpa mer än man behöver. Sedan kommer återbruk, materialåtervinning och energiåtervinning. Längst ner står att gräva ner avfallet i marken, något som man ska undvika. Trappan bygger på EU:s regler om avfall.',
 'ja': '「avfallstrappa」は、{環境|かんきょう}にとって{何|なに}がいちばんよいかを{示|しめ}す{考|かんが}え{方|かた}です。いちばん{上|うえ}はごみを{出|だ}さないようにすること、つまり{必要|ひつよう}{以上|いじょう}に{買|か}わないことです。{次|つぎ}にリユース、マテリアルリサイクル、サーマルリサイクルが{続|つづ}きます。いちばん{下|した}は{埋|う}め{立|た}てで、できるだけ{避|さ}けるべきものです。この{階段|かいだん}は、EUのごみに{関|かん}する{規則|きそく}に{基|もと}づいています。'})
fix('s.dagvattensystem.1', defSv='Alla brunnar, rör, öppna kanaler och dammar som tar hand om regnvatten och smältvatten i en stad.',
 defJa='{町|まち}の{雨水|あまみず}や{雪解|ゆきど}け{水|みず}を{処理|しょり}する、{排水口|はいすいこう}・{管|くだ}・{溝|みぞ}・{池|いけ}などの{全体|ぜんたい}。',
 examples=[
 {'sv': 'Stadens dagvattensystem klarade inte det kraftiga regnet.', 'ja': '{町|まち}の{雨水排水|うすいはいすい}システムは、その{激|はげ}しい{雨|あめ}に{対応|たいおう}できませんでした。'},
 {'sv': 'I det nya bostadsområdet är dagvattensystemet byggt med öppna kanaler och dammar i stället för rör.', 'ja': '{新|あたら}しい{住宅地|じゅうたくち}の{雨水排水|うすいはいすい}システムは、{管|くだ}ではなく{溝|みぞ}や{池|いけ}で{作|つく}られています。'}],
 explanation={
 'sv': 'Dagvatten är själva vattnet som rinner av från tak och gator. Dagvattensystemet är allt som tar hand om det: brunnar i gatan, ledningar, öppna kanaler, dammar och gröna ytor. Förr ville man få bort vattnet så fort som möjligt i rör. I dag försöker man i stället låta vattnet stanna och sjunka ner där det faller.',
 'ja': '「dagvatten」は、{屋根|やね}や{道路|どうろ}から{流|なが}れる{水|みず}そのものです。「dagvattensystem」は、それを{処理|しょり}するもの{全体|ぜんたい}です。{道路|どうろ}の{排水口|はいすいこう}、{管|くだ}、{溝|みぞ}、{池|いけ}、{緑地|りょくち}などが{含|ふく}まれます。{昔|むかし}はできるだけ{早|はや}く{管|くだ}で{水|みず}を{流|なが}してしまおうとしていました。{今|いま}は{反対|はんたい}に、{雨|あめ}が{降|ふ}ったその{場所|ばしょ}で{水|みず}をとどめ、{地面|じめん}にしみ{込|こ}ませようとしています。'})
fix('s.svackdike.1', defSv='En bred och grund grop med gräs, ofta längs en väg, som leder regnvatten och låter det rinna långsamt.',
 defJa='{道路|どうろ}{沿|ぞ}いなどにある、{草|くさ}の{生|は}えた{広|ひろ}くて{浅|あさ}い{溝|みぞ}で、{雨水|あまみず}を{流|なが}しながら{遅|おく}らせるもの。',
 explanation={
 'sv': 'Ett svackdike är så grunt att man knappt ser det. När det inte regnar ser det ut som en vanlig gräsmatta. Vid regn samlas vattnet där och rinner långsamt vidare, samtidigt som en del sjunker ner i marken. Andra gropar för vatten längs vägar är ofta djupare och har brantare kanter.',
 'ja': '「svackdike」はとても{浅|あさ}いので、ほとんどそれとわかりません。{雨|あめ}が{降|ふ}っていないときは、ふつうの{芝生|しばふ}のように{見|み}えます。{雨|あめ}のときは{水|みず}がそこに{集|あつ}まってゆっくり{流|なが}れ、{同時|どうじ}に{一部|いちぶ}は{地面|じめん}にしみ{込|こ}みます。{道路|どうろ}{沿|ぞ}いのほかの{溝|みぞ}は、もっと{深|ふか}く、{縁|ふち}も{急|きゅう}になっていることが{多|おお}いです。'})
fix('s.översvämningsskydd.1', defSv='Murar, vallar, portar och annat som ska stoppa vatten, så att det inte täcker ett område.',
 defJa='{水|みず}が{地域|ちいき}にあふれないようにするための{壁|かべ}・{堤防|ていぼう}・{水門|すいもん}など。')
reading = ('Sopor och regnvatten i staden', [
 'En stad måste ta hand om två saker som ingen vill ha kvar: sopor och regnvatten. Båda kräver system som de flesta aldrig tänker på.',
 'Vad som är bäst att göra med avfall visas i avfallstrappan. Högst upp står att inte skapa avfall alls, till exempel genom att inte köpa mer än man behöver. Sedan kommer återbruk, återvinning och att förbränna avfallet för att få värme. Längst ner står att gräva ner det i marken, något som man ska undvika.',
 'För insamlingen av sopor finns flera lösningar. I äldre flerbostadshus finns ibland ett sopnedkast, en lucka i trapphuset där påsen faller ner till ett rum i källaren. I många nya områden finns underjordsbehållare, stora behållare under marken där bara luckan syns. De rymmer mycket och luktar mindre. I vissa områden finns till och med sopsug: påsen sugs med luft genom rör under marken till en station långt bort, så att inga sopbilar behöver köra in mellan husen.',
 'Regnvatten från tak och gator tas om hand av stadens dagvattensystem. Ingenjörerna måste dimensionera rören, alltså bestämma hur stora de ska vara för att klara de regn man räknar med. Men regnen har blivit kraftigare, och då räcker rören inte alltid.',
 'Därför försöker man i dag låta vattnet stanna och sjunka ner där det faller. Längs vägar gör man svackdiken, breda och grunda gropar med gräs där vattnet rinner långsamt. Under parkeringar och parker bygger man fördröjningsmagasin, där vattnet samlas vid ett skyfall och sedan släpps ut lite i taget. Där vattnet ändå kan stiga byggs översvämningsskydd, till exempel murar och vallar längs en älv.'],
 [ch('q1', 'detail', 'Vad står högst upp i avfallstrappan?', ['Att inte skapa avfall alls', 'Att förbränna avfallet', 'Att gräva ner det i marken', 'Att återvinna allt'],
     'Högst upp står att inte skapa avfall alls, till exempel genom att inte köpa mer än man behöver.', 'いちばん{上|うえ}は、そもそもごみを{出|だ}さないことです。'),
  ch('q2', 'inference', 'Vad är fördelen med sopsug?', ['Inga sopbilar behöver köra in mellan husen', 'Man behöver inte sortera', 'Soporna försvinner helt', 'Det blir billigare mat'],
     'I vissa områden finns till och med sopsug: påsen sugs med luft genom rör under marken till en station långt bort, så att inga sopbilar behöver köra in mellan husen.', 'ごみ{真空|しんくう}{輸送|ゆそう}システムがあれば、{収集車|しゅうしゅうしゃ}が{建物|たてもの}の{間|あいだ}に{入|はい}ってくる{必要|ひつよう}がありません。'),
  ch('q3', 'usage', 'Vad gör en ingenjör som dimensionerar ett rör?', ['Bestämmer hur stort röret ska vara', 'Lagar ett gammalt rör', 'Gräver ner röret', 'Målar röret'],
     'Ingenjörerna måste dimensionera rören, alltså bestämma hur stora de ska vara för att klara de regn man räknar med.', '「dimensionera」とは、どれくらいの{大|おお}きさにするかを{決|き}めることです。'),
  tf('q4', 'detail', 'Ett fördröjningsmagasin släpper ut allt vatten på en gång.', False,
     'Under parkeringar och parker bygger man fördröjningsmagasin, där vattnet samlas vid ett skyfall och sedan släpps ut lite i taget.', '{雨水貯留施設|うすいちょりゅうしせつ}は、{水|みず}を{少|すこ}しずつ{流|なが}します。'),
  tf('q5', 'inference', 'Kraftigare regn gör det svårare för gamla rör att ta hand om vattnet.', True,
     'Men regnen har blivit kraftigare, och då räcker rören inte alltid.', '{雨|あめ}が{強|つよ}くなったので、{古|ふる}い{管|くだ}では{足|た}りないことがあります。')])
conv = ('Ni pratar om sopor, sortering och regn i staden.',
 ['Hur slänger du soporna där du bor?', 'Vilket steg i avfallstrappan tycker du är svårast att följa i vardagen?',
  'Har du varit med om ett skyfall i en stad? Vad hände?', 'Hur tar man hand om sopor i Japan jämfört med i Sverige?'])
fd(414, 'avfallshantering', 'Avfallshantering', '{廃棄物処理|はいきぶつしょり}',
   'Lär dig förklara hur en stad samlar in sopor och tar hand om regnvatten, och varför städerna bygger om sina system.',
   '{町|まち}がどのようにごみを{集|あつ}め、{雨水|あまみず}を{処理|しょり}しているか、そしてなぜ{町|まち}がそのしくみを{作|つく}り{直|なお}しているのかを{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['avfall', 'vatten', 'infrastruktur'])
