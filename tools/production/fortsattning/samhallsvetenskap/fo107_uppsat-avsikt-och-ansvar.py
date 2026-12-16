import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fo import *
fix('s.avsiktlig.1', examples=[
    {'sv': 'Polisen tror att branden var avsiktlig.', 'ja': '{警察|けいさつ}は、{火事|かじ}は{意図的|いとてき}なものだったと{考|かんが}えています。'},
    {'sv': 'Hon slog honom avsiktligt.', 'ja': '{彼女|かのじょ}はわざと{彼|かれ}をたたきました。'}],
    explanation={'sv': 'Avsiktlig betyder att någon har gjort något med avsikt och inte av misstag. Ordet är lite formellt; i vardagen säger man ofta med avsikt.',
    'ja': '「avsiktlig」は、{誰|だれ}かが{間違|まちが}いではなく、わざと{何|なに}かをしたという{意味|いみ}です。{少|すこ}しかたい{言葉|ことば}で、ふだんは「med avsikt」とよく{言|い}います。'})
fix('s.likgiltig.1', synonyms=[{'senseId': 's.okänslig.1', 'relation': 'related'}], usageNote={'sv': 'Den som är likgiltig bryr sig inte om det som händer. Den som är hänsynslös gör som den vill, fast det skadar andra.',
    'ja': 'likgiltig な{人|ひと}は、{起|お}きていることを{気|き}にかけません。hänsynslös な{人|ひと}は、{他人|たにん}を{傷|きず}つけても{好|す}きなようにします。'})
fix('s.uppge.1', synonyms=[{'senseId': 's.hälsodeklaration.1', 'relation': 'related'}], usageNote={'sv': 'Man uppger till exempel sin stående medicin på en blankett hos läkaren.',
    'ja': 'たとえば、{病院|びょういん}の{用紙|ようし}に{常用薬|じょうようやく}（stående medicin）を{書|か}きます。'})
reading = ('Ville hon det som hände?', [
 'När en domstol bedömer ett brott räcker det inte att veta vad som hände. Domstolen måste också veta vad gärningspersonen ville. Huvudregeln i brottsbalken är att en gärning bara är ett brott om den är uppsåtlig.',
 'Uppsåt är ett juridiskt ord. I vardagen säger man att någon gör något med avsikt. Den som har uppsåt vet vad hon gör och vill att följden ska hända. Men man kan också ha uppsåt om man är likgiltig för följden, till exempel om man kastar en sten från en bro och inte bryr sig om att den kan träffa en bil.',
 'Därför frågar domstolen om personen kunde förutse vad som skulle hända. En avsiktlig handling är något annat än en oavsiktlig olycka. Om någon tappar en kopp hett kaffe på en annan person av misstag har hon inte haft uppsåt att skada.',
 'Det är ofta svårt att bevisa vad någon ville. Personen kan själv uppge att det var ett misstag, och då måste domstolen titta på vad som faktiskt hände. Vad gjorde personen före och efter gärningen?',
 'Även en uppsåtlig gärning blir ibland inte ett brott. Det beror på att det finns ansvarsfrihetsgrunder i lagen, till exempel nödvärn. Den som slår för att stoppa våld mot sig själv har alltså gjort det med avsikt, men kan ändå slippa straff.'],
 [ch('q1', 'detail', 'Vad är huvudregeln i brottsbalken?', ['En gärning är bara ett brott om den är uppsåtlig', 'Alla misstag är brott', 'Gärningspersonen får alltid bestämma', 'Nödvärn är alltid ett brott'],
     'Huvudregeln i brottsbalken är att en gärning bara är ett brott om den är uppsåtlig.', '{刑法典|けいほうてん}の{原則|げんそく}では、{故意|こい}による{行為|こうい}だけが{犯罪|はんざい}になります。'),
  tf('q2', 'inference', 'Man kan ha uppsåt även om man inte direkt vill skada någon.', True,
     'Men man kan också ha uppsåt om man är likgiltig för följden, till exempel om man kastar en sten från en bro och inte bryr sig om att den kan träffa en bil.', '{結果|けっか}がどうなってもかまわないと{思|おも}っている{場合|ばあい}も、{故意|こい}があるとされます。'),
  ch('q3', 'usage', 'Vilket ord betyder ungefär detsamma som uppsåt i vardagen?', ['Avsikt', 'Olycka', 'Misstag', 'Följd'],
     'I vardagen säger man att någon gör något med avsikt.', '{日常|にちじょう}では「uppsåt」の{代|か}わりに「med avsikt」と{言|い}います。'),
  tf('q4', 'detail', 'Den som tappar en kopp kaffe av misstag har haft uppsåt att skada.', False,
     'Om någon tappar en kopp hett kaffe på en annan person av misstag har hon inte haft uppsåt att skada.', 'うっかりしたことなので、{傷|きず}つける{故意|こい}はありません。'),
  ch('q5', 'inference', 'Varför kan den som slår i nödvärn slippa straff?', ['Nödvärn är en ansvarsfrihetsgrund', 'Det var ett misstag', 'Personen var likgiltig', 'Personen kunde inte förutse något'],
     'Det beror på att det finns ansvarsfrihetsgrunder i lagen, till exempel nödvärn.', '{正当防衛|せいとうぼうえい}は{違法性阻却事由|いほうせいそきゃくじゆう}なので、わざとしたことでも{罰|ばつ}を{免|まぬか}れることがあります。')])
conv = ('Ni läser om ett fall i domstolen där den misstänkta säger att allt var ett misstag.',
 ['Hur kan en domstol veta vad någon ville?', 'Ska man kunna få straff för något man gjorde oavsiktligt?',
  'Är det lika illa att vara likgiltig som att vilja skada någon?', 'Har du någon gång gjort något oavsiktligt som blev fel?'])
fo(107, 'uppsat-avsikt-och-ansvar', 'Uppsåt, avsikt och ansvar', '{故意|こい}・{意図|いと}・{責任|せきにん}',
   'Lär dig förklara vad uppsåt betyder i juridiken och hur man skiljer en avsiktlig handling från ett misstag.',
   '{法律|ほうりつ}での「{故意|こい}」の{意味|いみ}を{説明|せつめい}し、わざとした{行為|こうい}と{間違|まちが}いを{区別|くべつ}できるようになります。',
   'C1', reading, conv, tags=['juridik', 'brott'])
