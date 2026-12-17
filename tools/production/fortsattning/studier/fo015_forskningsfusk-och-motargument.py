import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fo import *
fix('s.förfalska.1', defSv='Ändra något så att det ser riktigt ut fast det inte är det.',
    defJa='{正|ただ}しくないのに、{正|ただ}しく{見|み}えるように{変|か}える。')
fix('s.intressekonflikt.1', explanation={
    'sv': 'En intressekonflikt finns till exempel om en forskare prövar en ny medicin och samtidigt får pengar från företaget som säljer den. Det betyder inte att forskaren gör något fel, men läsaren måste få veta det. Därför skriver man i vetenskapliga artiklar om det finns någon intressekonflikt.',
    'ja': 'たとえば、{新|あたら}しい{薬|くすり}を{試|ため}している{研究者|けんきゅうしゃ}が、その{薬|くすり}を{売|う}る{会社|かいしゃ}からお{金|かね}をもらっていると、{利益相反|りえきそうはん}があります。それは{研究者|けんきゅうしゃ}が{不正|ふせい}をしているという{意味|いみ}ではありませんが、{読者|どくしゃ}はそれを{知|し}る{必要|ひつよう}があります。そのため{学術論文|がくじゅつろんぶん}には、{利益相反|りえきそうはん}があるかどうかを{書|か}きます。'})
reading = ('När forskning blir fel', [
 'Forskning bygger på att man kan lita på resultaten. Forskningsfusk är därför mycket allvarligt. Det finns tre vanliga former. Den som fabricerar hittar på uppgifter från början, till exempel svar från deltagare som aldrig har funnits. Den som förfalskar ändrar riktiga uppgifter, till exempel tar bort siffror som inte passar. Den tredje formen är att ta någon annans text och säga att den är ens egen.',
 'Tänk dig ett exempel. En forskare har en tes: elever i grundskolan lär sig mer om de inte får några läxor. Han säger att han har frågat tusen elever i årskurs 7–9. Senare visar det sig att många av svaren är fabricerade.',
 'Andra forskare kan bemöta en sådan studie. De läser den noga, gör egna mätningar och jämför resultaten. Om de nya mätningarna visar något helt annat, kan de vederlägga tesen. Då har de visat med belägg att den inte stämmer.',
 'Ibland är problemet inte forskningsfusk utan en intressekonflikt. Om en forskare får pengar från ett företag som säljer det som hon prövar, kan det påverka hennes arbete, även om hon inte vill det. Därför måste forskare berätta om sådana pengar i sina artiklar.',
 'En bra forskare är nyanserad. Hon skriver inte att läxor är helt bra eller helt dåliga, utan visar vad som gäller för vilka elever och i vilka ämnen. En nyanserad slutsats är ofta svårare att sälja i en rubrik, men den ligger närmare verkligheten.'],
 [ch('q1', 'detail', 'Vad gör den som förfalskar uppgifter?', ['Ändrar riktiga uppgifter', 'Hittar på svar från början', 'Bemöter kritik', 'Tar pengar från ett företag'],
     'Den som förfalskar ändrar riktiga uppgifter, till exempel tar bort siffror som inte passar.', '{改|かい}ざんする{人|ひと}は、たとえば{合|あ}わない{数字|すうじ}を{消|け}すなど、{本当|ほんとう}のデータを{変|か}えます。'),
  tf('q2', 'detail', 'Forskaren i texten säger att han har frågat elever i årskurs 7–9.', True,
     'Han säger att han har frågat tusen elever i årskurs 7–9.', '{研究者|けんきゅうしゃ}は、7〜9{年生|ねんせい}の{生徒|せいと}{千人|せんにん}に{質問|しつもん}したと{言|い}っています。'),
  ch('q3', 'usage', 'Vilket ord passar? Forskarna visade med nya mätningar att tesen var fel. De … den.', ['vederlade', 'fabricerade', 'förfalskade', 'bemötte'],
     'Om de nya mätningarna visar något helt annat, kan de vederlägga tesen.', '{新|あたら}しい{測定|そくてい}で{主張|しゅちょう}が{間違|まちが}っていると{示|しめ}すことを「vederlägga（{論破|ろんぱ}する）」と{言|い}います。'),
  tf('q4', 'inference', 'En intressekonflikt betyder alltid att det är forskningsfusk.', False,
     'Ibland är problemet inte forskningsfusk utan en intressekonflikt.', '{利益相反|りえきそうはん}は{不正|ふせい}と{同|おな}じではありません。{研究|けんきゅう}に{影響|えいきょう}するおそれがある{状態|じょうたい}です。'),
  ch('q5', 'inference', 'Varför är en nyanserad slutsats svårare att sälja i en rubrik?', ['Den säger inte att något är helt bra eller helt dåligt', 'Den bygger på fabricerade svar', 'Den gäller bara några få elever', 'Den handlar bara om grundskolan'],
     'Hon skriver inte att läxor är helt bra eller helt dåliga, utan visar vad som gäller för vilka elever och i vilka ämnen.', '{多面的|ためんてき}な{結論|けつろん}は「{完全|かんぜん}によい」「{完全|かんぜん}に{悪|わる}い」と{言|い}い{切|き}らないので、{短|みじか}い{見出|みだ}しにしにくいのです。')])
conv = ('Ni diskuterar fusk i forskning och hur man svarar på andras argument.',
 ['Varför tror du att en forskare kan välja att fabricera resultat?', 'Hur kan man som läsare se om en studie har en intressekonflikt?',
  'Vilken tes skulle du vilja driva i en text om skolan?', 'Är det svårt att vara nyanserad när man diskuterar något man bryr sig om?'])
fo(15, 'forskningsfusk-och-motargument', 'Forskningsfusk och motargument', '{研究不正|けんきゅうふせい}と{反論|はんろん}',
   'Lär dig förstå vilka former av fusk som finns i forskning och hur forskare prövar och svarar på varandras påståenden.',
   '{研究|けんきゅう}にどんな{不正|ふせい}があるか、そして{研究者|けんきゅうしゃ}がお{互|たが}いの{主張|しゅちょう}をどのように{確|たし}かめ、{反論|はんろん}するかを{理解|りかい}できるようになります。',
   'C1', reading, conv, tags=['studier', 'forskning', 'argumentation'])
