import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v2 import *

fix('s.sportfotografi.1', examples=[{'sv': 'Inom sportfotografi måste man vara snabb med kameran.', 'ja': 'スポーツ{写真|しゃしん}では、カメラをすばやく{扱|あつか}わなければなりません。'}])
fix('s.belysa.1', explanation={'sv': 'Belysa betyder att man riktar ljus mot något, till exempel en lampa mot en tavla eller en strålkastare mot en scen. Ordet är lite formellt; i vardagen säger man oftare lysa på. Ordet används också om att förklara en fråga.',
    'ja': '「belysa」は、{絵|え}にランプを{向|む}けたり{舞台|ぶたい}にライトを{当|あ}てたりするように、{何|なに}かに{光|ひかり}を{当|あ}てることです。{少|すこ}しかたい{言葉|ことば}で、ふだんは「lysa på」とよく{言|い}います。{問題|もんだい}を{説明|せつめい}するという{意味|いみ}でも{使|つか}います。'})
fix('s.sidoljus.1', examples=[
    {'sv': 'I sidoljus syns varje liten linje i den gamla mannens ansikte.', 'ja': 'サイドライトの{中|なか}では、{年老|としお}いた{男性|だんせい}の{顔|かお}のしわが{一|ひと}つ{一|ひと}つ{見|み}えます。'},
    {'sv': 'Fotografen ställde lampan till vänster för att få ett hårt sidoljus.', 'ja': 'カメラマンは、{強|つよ}いサイドライトにするために、ライトを{左|ひだり}に{置|お}きました。'}])

reading = ('Hundra år av bilder', [
 'Kenji och hans kollega Elin går på en stor fotoutställning i Stockholm. Utställningen visar bilder från hundra år, och den är ordnad efter genre.',
 'Först kommer gatufotografi från stora städer och en vägg med sportfotografi. Kenji tycker mest om dokumentärfotografi. En fotograf har följt en familj på en fiskebåt i tio år. – Det är som en roman utan ord, säger han.',
 'I nästa rum hänger porträtt. Många av dem är tagna med sidoljus, så att halva ansiktet är mörkt. – Ljussättningen är lika viktig som personen, säger Elin. Hon har själv jobbat som bröllopsfotograf. En bild visar bara en silhuett av ett par mot en röd himmel.',
 'Det sista rummet handlar om nyheter. En pressfotograf har tagit bilder av en översvämning. Rummet är mörkt, och en liten lampa belyser varje bild.',
 'I butiken köper Kenji en fotobok, och på väg hem köper Elin en gammal kamera på en loppis. – Nu ska jag börja fotografera med film igen, säger hon.',
 ], [
  ch('q1', 'detail', 'Hur är utställningen ordnad?', ['Efter genre', 'Efter färg', 'Efter fotografernas namn', 'Efter bildernas storlek'],
     'Utställningen visar bilder från hundra år, och den är ordnad efter genre.', 'ジャンルごとに{並|なら}べられています。'),
  ch('q2', 'usage', 'Hur ser ett ansikte ut i sidoljus?', ['Halva ansiktet är mörkt.', 'Hela ansiktet är ljust.', 'Man ser bara en svart form.', 'Ansiktet är suddigt.'],
     'Många av dem är tagna med sidoljus, så att halva ansiktet är mörkt.', 'サイドライトでは、{顔|かお}の{半分|はんぶん}が{暗|くら}くなります。'),
  ch('q3', 'detail', 'Vad har dokumentärfotografen gjort?', ['Följt en familj på en fiskebåt i tio år', 'Tagit bilder av en översvämning', 'Tagit bilder på ett bröllop', 'Gjort en fotobok'],
     'En fotograf har följt en familj på en fiskebåt i tio år.', '{漁船|ぎょせん}の{家族|かぞく}を10{年間|ねんかん}{追|お}いかけました。'),
  tf('q4', 'detail', 'Elin har arbetat som bröllopsfotograf.', True,
     'Hon har själv jobbat som bröllopsfotograf.', 'エリンは{以前|いぜん}、ウェディングフォトグラファーとして{働|はたら}いていました。'),
  tf('q5', 'inference', 'Elin vill börja fotografera på ett äldre sätt.', True,
     '– Nu ska jag börja fotografera med film igen, säger hon.', 'エリンは{古|ふる}いカメラを{買|か}って、またフィルムで{撮|と}りたいと{思|おも}っています。'),
 ])
conv = ('Ni pratar om olika sorters fotografi och om ljus i bilder.',
 ['Vilken genre inom fotografi tycker du bäst om?', 'Har du varit på en fotoutställning? Vad såg du?', 'Har du tagit en bild med en silhuett? Hur blev den?', 'Skulle du vilja göra en fotobok? Vad skulle den handla om?'])
v2(197, 'fotografiska-genrer-och-ljus', 'Fotografiska genrer och ljus', '{写真|しゃしん}のジャンルと{光|ひかり}',
   'Lär dig prata om olika sorters fotografi och om hur ljuset gör en bild, till exempel när du besöker en fotoutställning.',
   '{写真展|しゃしんてん}に{行|い}ったときなどに、いろいろな{種類|しゅるい}の{写真|しゃしん}や、{光|ひかり}が{写真|しゃしん}をどう{変|か}えるかについて{話|はな}せるようになります。',
   'B1', reading, conv, tags=['fritid', 'fotografi', 'konst'])
