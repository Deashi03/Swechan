import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
fix('s.läkemedelsrest.1', explanation={'sv': 'Läkemedelsrester kommer ut i avloppet när vi går på toaletten, men också när någon spolar ner gamla tabletter. Ett vanligt reningsverk tar inte bort alla läkemedelsrester, och de kan skada fiskar. Därför ska man lämna tillbaka gamla mediciner där man har köpt dem.',
 'ja': '{残留医薬品|ざんりゅういやくひん}は、トイレを{使|つか}ったときや、{古|ふる}い{錠剤|じょうざい}をトイレに{流|なが}したときに{下水|げすい}に{入|はい}ります。ふつうの{下水処理場|げすいしょりじょう}ではすべては{取|と}り{除|のぞ}けず、{魚|さかな}に{害|がい}を{与|あた}えることがあります。そのため、{古|ふる}い{薬|くすり}は{買|か}った{店|みせ}に{返|かえ}します。'})
fix('s.hårdgjord.1', explanation={'sv': 'Hårdgjorda ytor är till exempel gator, parkeringar, torg och tak. Där kan regnet inte sjunka ner i marken, utan allt rinner vidare till brunnar och ledningar. Motsatsen är mark som släpper igenom vatten, som gräs eller grus.',
 'ja': '{舗装|ほそう}された{面|めん}とは、たとえば{道路|どうろ}、{駐車場|ちゅうしゃじょう}、{広場|ひろば}、{屋根|やね}です。そこでは{雨|あめ}が{地面|じめん}にしみこまず、すべてますや{管|かん}へ{流|なが}れていきます。{反対|はんたい}は、{芝生|しばふ}や{砂利|じゃり}のような、{水|みず}を{通|とお}す{地面|じめん}です。'})
fix('s.regnbädd.1', examples=[
 {'sv': 'Längs gatan finns flera regnbäddar.', 'ja': '{通|とお}りにそっていくつかのレインガーデンがあります。'},
 {'sv': 'Kommunen har byggt regnbäddar i stället för några parkeringsplatser.', 'ja': '{市|し}は{駐車|ちゅうしゃ}スペースの{一部|いちぶ}をやめて、レインガーデンを{作|つく}りました。'}])
reading = ('Vatten som staden måste ta hand om', [
 'En stad måste ta hand om två sorters vatten: avloppsvatten från hus och regnvatten från gator och tak. Båda kan ställa till problem om man inte tar hand om dem rätt.',
 'I reningsverket blir det mycket slam kvar, en tjock och blöt massa av smuts och bakterier. Slammet pumpas till en rötkammare, en stor sluten behållare utan luft. Där bryter bakterier ner slammet, och det bildas biogas som kan användas som bränsle till bussar. Ett problem som reningsverken ännu inte har löst helt är läkemedelsrester. Små mängder av mediciner följer med vattnet ut i sjöar och hav, där de kan skada fiskar.',
 'Regnvatten som rinner av gator och tak kallas dagvatten. I naturen sjunker det mesta av regnet ner i marken. I staden är marken till stor del hårdgjord, täckt av asfalt, sten och betong. Där kan vattnet inte infiltrera, utan det blir en snabb avrinning. Vattnet rinner längs rännstenen och ner i en gatubrunn, och därifrån vidare i ledningar.',
 'Vid kraftiga regn hinner ledningarna inte ta emot allt vatten, och då kan vattnet stiga på gator och rinna in i källare. Ju mer av staden som är hårdgjord, desto större blir problemet.',
 'Därför försöker många kommuner göra mer av marken genomsläpplig, så att vattnet kan sjunka ner där det faller. Ett sätt är att bygga regnbäddar. En regnbädd ser ut som ett vanligt ställe med blommor och buskar, men den ligger lite lägre än marken runt omkring. Där samlas regnet från gatan, och växterna och jorden tar hand om det.'],
 [ch('q1', 'detail', 'Vad bildas när bakterier bryter ner slam i rötkammaren?', ['Biogas', 'Dagvatten', 'Läkemedelsrester', 'Asfalt'],
     'Där bryter bakterier ner slammet, och det bildas biogas som kan användas som bränsle till bussar.', 'そこで{細菌|さいきん}が{汚泥|おでい}を{分解|ぶんかい}し、バスの{燃料|ねんりょう}に{使|つか}えるバイオガスができます。'),
  tf('q2', 'detail', 'Reningsverken tar redan bort alla läkemedelsrester.', False,
     'Ett problem som reningsverken ännu inte har löst helt är läkemedelsrester.', '{下水処理場|げすいしょりじょう}がまだ{完全|かんぜん}には{解決|かいけつ}できていない{問題|もんだい}は、{残留医薬品|ざんりゅういやくひん}です。'),
  ch('q3', 'usage', 'Var rinner regnvattnet ner på gatan?', ['I en gatubrunn', 'I en rötkammare', 'I en regnbädd under asfalten', 'I reningsverkets slam'],
     'Vattnet rinner längs rännstenen och ner i en gatubrunn, och därifrån vidare i ledningar.', '{水|みず}は{側溝|そっこう}を{流|なが}れて{雨水|あまみず}ますに{入|はい}り、そこからさらに{管|かん}を{通|とお}っていきます。'),
  ch('q4', 'inference', 'Varför blir det mer avrinning i en stad än i naturen?', ['Marken är till stor del hårdgjord', 'Det regnar mer i staden', 'Det finns fler regnbäddar', 'Slammet stoppar vattnet'],
     'I staden är marken till stor del hårdgjord, täckt av asfalt, sten och betong.', '{町|まち}では、{地面|じめん}の{大部分|だいぶぶん}がアスファルトや{石|いし}、コンクリートで{舗装|ほそう}されています。'),
  tf('q5', 'inference', 'Regnbäddar gör att mindre vatten rinner ner i ledningarna vid kraftiga regn.', True,
     'Där samlas regnet från gatan, och växterna och jorden tar hand om det.', 'そこに{道路|どうろ}からの{雨|あめ}が{集|あつ}まり、{植物|しょくぶつ}と{土|つち}がそれを{受|う}け{止|と}めます。')])
conv = ('Ni pratar om vatten i staden och hur man kan ta hand om det bättre.',
 ['Har du varit med om en översvämning efter ett kraftigt regn?', 'Hur gör du med gamla mediciner som du inte behöver?',
  'Vad tycker du om att göra biogas av slam?', 'Vad kan man göra i din stad för att mer regn ska sjunka ner i marken?'])
fd(282, 'dagvatten-och-slam', 'Dagvatten och slam', '{雨水|あまみず}と{下水汚泥|げすいおでい}',
   'Lär dig förklara vad som händer med slammet från reningsverket och hur en stad kan ta hand om regnvatten.',
   '{下水処理場|げすいしょりじょう}の{汚泥|おでい}がどうなるか、そして{町|まち}が{雨水|あまみず}をどう{処理|しょり}できるかを{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['teknik', 'vatten'])
