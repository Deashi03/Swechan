import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fo import *
fix('s.modell.5', explanation={
 'sv': 'När man pratar om AI är en modell det som maskininlärning ger: något som har lärt sig av många exempel. Man tränar en modell, och sedan kan man använda den, till exempel för att översätta eller känna igen bilder. Ordet har också andra betydelser: en modell av en bil är en sort, och en modell av ett hus är en liten kopia.',
 'ja': 'AIの{話|はなし}で「modell」と{言|い}えば、{機械学習|きかいがくしゅう}によってできるもの、つまりたくさんの{例|れい}から{学|まな}んだもののことです。モデルを{訓練|くんれん}し、それから{翻訳|ほんやく}や{画像|がぞう}の{認識|にんしき}などに{使|つか}います。この{言葉|ことば}には{他|ほか}の{意味|いみ}もあり、{車|くるま}の「modell」は{機種|きしゅ}、{家|いえ}の「modell」は{小|ちい}さな{模型|もけい}のことです。'})
fix('s.parameter.3', explanation={
 'sv': 'En modell inom AI består till stor del av tal, som kallas parametrar. När modellen tränas ändrar datorn talen lite i taget, tills svaren blir bra. Ingen människa skriver in dem. När man skriver kod betyder parameter något annat: ett värde som man ger en funktion. Stora modeller har miljarder parametrar.',
 'ja': 'AIモデルの{大部分|だいぶぶん}は{数|かず}でできていて、それを「parametrar（パラメーター）」と{呼|よ}びます。モデルを{訓練|くんれん}するとき、コンピューターは{答|こた}えがよくなるまで、その{数|かず}を{少|すこ}しずつ{変|か}えていきます。{人間|にんげん}が{入力|にゅうりょく}するのではありません。コードを{書|か}くときの「parameter」は{別|べつ}の{意味|いみ}で、{関数|かんすう}に{渡|わた}す{値|あたい}のことです。{大|おお}きなモデルには{何十億|なんじゅうおく}ものパラメーターがあります。'})
reading = ('Vad är en modell inom AI?', [
 'Inom AI är en modell det som en dator har lärt sig av många exempel. Modellen kan sedan ge svar på nya frågor. Som alla modeller bygger den på en förenkling av verkligheten: den tar bara med det som behövs för att lösa uppgiften.',
 'En modell består till stor del av tal, som kallas parametrar. När modellen tränas ändras parametrarna lite i taget, tills svaren blir bra. Stora modeller har miljarder parametrar, och ingen människa skriver in dem för hand.',
 'Modellen är statistisk. Den säger vad som är mest troligt, inte vad som säkert stämmer. Därför kan den ha fel, även när den låter säker.',
 'Två vanliga uppgifter är klassificering och regression. Vid klassificering ska modellen välja en grupp, till exempel om ett mejl är skräppost eller inte. Bildigenkänning är ofta en sorts klassificering: modellen säger vad som finns på bilden. I sjukvården kan bildigenkänning hjälpa läkare att ställa en diagnos, men det är läkaren som tar beslutet. Vid regression ska modellen i stället svara med ett tal på en kontinuerlig skala, till exempel priset på en lägenhet.',
 'En språkmodell i en chatt läser ofta chatthistoriken, alltså de tidigare meddelandena i samtalet, innan den svarar. Det betyder inte att modellen ändrar sina parametrar. Den tar bara hänsyn till det som redan har sagts.'],
 [ch('q1', 'detail', 'Vad händer med parametrarna när en modell tränas?', ['De ändras lite i taget', 'De skrivs in för hand', 'De tas bort', 'De blir färre'],
     'När modellen tränas ändras parametrarna lite i taget, tills svaren blir bra.', '{訓練|くんれん}の{間|あいだ}、パラメーターは{少|すこ}しずつ{変|か}わります。'),
  tf('q2', 'detail', 'En statistisk modell säger vad som säkert stämmer.', False,
     'Den säger vad som är mest troligt, inte vad som säkert stämmer.', '{統計的|とうけいてき}なモデルは、{最|もっと}もありそうなことを{示|しめ}すだけです。'),
  ch('q3', 'usage', 'Vilken uppgift är det när modellen ska säga vad en lägenhet kostar?', ['Regression', 'Klassificering', 'Bildigenkänning', 'Diagnos'],
     'Vid regression ska modellen i stället svara med ett tal på en kontinuerlig skala, till exempel priset på en lägenhet.', '{数|かず}で{答|こた}えるのは{回帰|かいき}です。'),
  tf('q4', 'inference', 'Enligt texten ska en modell för bildigenkänning ensam bestämma vilken sjukdom en patient har.', False,
     'I sjukvården kan bildigenkänning hjälpa läkare att ställa en diagnos, men det är läkaren som tar beslutet.', '{画像認識|がぞうにんしき}は{医者|いしゃ}を{助|たす}けますが、{判断|はんだん}するのは{医者|いしゃ}です。'),
  ch('q5', 'inference', 'Varför kan en språkmodell svara på något som sades tidigare i samma samtal?', ['Den läser chatthistoriken', 'Den ändrar sina parametrar', 'Den gör en regression', 'Den har en diagnos'],
     'En språkmodell i en chatt läser ofta chatthistoriken, alltså de tidigare meddelandena i samtalet, innan den svarar.', 'チャット{履歴|りれき}を{読|よ}むので、{前|まえ}に{言|い}われたことに{答|こた}えられます。')])
conv = ('Ni pratar om vad AI-modeller kan och inte kan.',
 ['Vilka uppgifter skulle du vilja att en AI-modell gjorde åt dig?', 'Skulle du lita på en diagnos som en dator har ställt? Varför eller varför inte?',
  'Brukar du radera din chatthistorik? Varför?', 'Vilka förenklingar gör vi själva när vi förstår världen?'])
fo(198, 'modeller-och-parametrar', 'Modeller och parametrar', 'モデルとパラメーター',
   'Lär dig förklara vad en AI-modell är, hur den tränas och vilka sorters uppgifter den kan lösa.',
   'AIモデルとは{何|なに}か、どう{訓練|くんれん}されるのか、そしてどんな{種類|しゅるい}の{課題|かだい}を{解|と}けるのかを{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['teknik', 'ai'])
