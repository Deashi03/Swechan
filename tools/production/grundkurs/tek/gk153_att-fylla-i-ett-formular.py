import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from gk import *
fix('s.fylla-i.1', defSv='Skriva det som behövs på ett papper eller i ett fält.')
fix('s.alternativknapp.1', defSv='En liten rund knapp i en grupp av knappar där man bara kan välja en.',
    defJa='グループの{中|なか}から{一|ひと}つだけ{選|えら}べる、{小|ちい}さな{丸|まる}いボタン。')
fix('s.rullgardinsmeny.1', defSv='En meny som öppnas nedåt när man klickar på den, så att man kan välja en sak i en lista.')
fix('s.e-postadress.1', defSv='Den adress som man skickar mejl till, till exempel namn@företag.se.')
fix('s.validering.1', examples=[
    {'sv': 'Efter en validering fick han jobba i sitt gamla yrke igen.', 'ja': '{能力|のうりょく}の{認定|にんてい}を{受|う}けたあと、{彼|かれ}はまた{元|もと}の{職業|しょくぎょう}で{働|はたら}けるようになりました。'},
    {'sv': 'Valideringen visade att hon redan kunde det mesta i kursen.', 'ja': '{認定|にんてい}の{結果|けっか}、{彼女|かのじょ}はコースの{内容|ないよう}をほとんど{知|し}っていることがわかりました。'}])
fix('s.nätbutik.1', examples=[{'sv': 'Nätbutiken har fler varor än butiken i stan.', 'ja': 'オンラインショップのほうが、{町|まち}の{店|みせ}より{品数|しなかず}が{多|おお}いです。'}])

reading = ('Kenji handlar på nätet', [
 'Kenji vill köpa en ny jacka i en nätbutik. Innan han kan betala måste han fylla i ett formulär med sina uppgifter. Allt som han skriver eller väljer i formuläret kallas inmatning.',
 'I det första fältet står det med grå text ”Förnamn och efternamn”. Det är en platshållartext. Den visar vad man ska skriva och försvinner när man börjar skriva. Bredvid några fält finns en asterisk, en liten stjärna. Den betyder att fältet är obligatoriskt: det måste fyllas i.',
 'Längre ner väljer Kenji land i en rullgardinsmeny. Sedan ska han välja hur jackan ska skickas. Där finns tre alternativknappar, och han kan bara välja en av dem. Till sist finns det två kryssrutor: en för att få nyheter och en för att godkänna butikens villkor. I kryssrutor kan man välja flera saker, eller ingen alls.',
 'Kenji klickar på ”Betala”, men formuläret skickas inte. Vid hans e-postadress står det med röd text: ”Adressen saknar @”. Det är validering. Datorn kontrollerar att uppgifterna har rätt form innan de sparas.',
 'Validering görs ofta två gånger. Först kontrollerar webbläsaren inmatningen, så att kunden får veta om felet direkt. Sedan kontrollerar butikens dator uppgifterna en gång till, eftersom det går att ändra det som webbläsaren skickar.'],
 [ch('q1', 'detail', 'Vad betyder en asterisk vid ett fält?', ['Att fältet måste fyllas i', 'Att fältet är fel', 'Att man kan välja flera saker', 'Att fältet är tomt'],
     'Den betyder att fältet är obligatoriskt: det måste fyllas i.', 'アスタリスクは、その{欄|らん}が{必須|ひっす}で、{必|かなら}ず{記入|きにゅう}しなければならないことを{表|あらわ}します。'),
  tf('q2', 'detail', 'Platshållartexten står kvar när man börjar skriva.', False,
     'Den visar vad man ska skriva och försvinner när man börjar skriva.', 'プレースホルダーは、{書|か}き{始|はじ}めると{消|き}えます。'),
  ch('q3', 'usage', 'Vad använder man när man bara får välja ett av flera val?', ['Alternativknappar', 'Kryssrutor', 'En platshållartext', 'En asterisk'],
     'Där finns tre alternativknappar, och han kan bara välja en av dem.', 'ラジオボタンでは、{一|ひと}つだけ{選|えら}ぶことができます。'),
  tf('q4', 'inference', 'Kenji har glömt att skriva @ i sin e-postadress.', True,
     'Vid hans e-postadress står det med röd text: ”Adressen saknar @”.', 'メールアドレスの{横|よこ}に「@がありません」と{赤|あか}い{文字|もじ}で{出|で}ているので、@を{書|か}き{忘|わす}れたとわかります。'),
  ch('q5', 'inference', 'Varför kontrollerar butikens dator uppgifterna en gång till?', ['Det går att ändra det som webbläsaren skickar', 'Kenji har inte fyllt i något', 'Webbläsaren har ingen validering', 'Nätbutiken saknar en rullgardinsmeny'],
     'Sedan kontrollerar butikens dator uppgifterna en gång till, eftersom det går att ändra det som webbläsaren skickar.', 'ブラウザが{送|おく}るデータは{書|か}き{換|か}えられるので、{店|みせ}のコンピューターでももう{一度|いちど}{確|たし}かめます。')])
conv = ('Ni pratar om att handla på nätet och fylla i formulär.',
 ['Vad köpte du senast i en nätbutik? Hur gick det?', 'Vilka uppgifter tycker du inte om att lämna i ett formulär?',
  'Läser du villkoren innan du klickar i kryssrutan? Varför eller varför inte?', 'Vad är det mest irriterande med formulär på nätet?'])
gk(153, 'att-fylla-i-ett-formular', 'Att fylla i ett formulär', 'フォームに{入力|にゅうりょく}する',
   'Lär dig namnen på delarna i ett formulär på nätet och förklara hur datorn kontrollerar det som man skriver in.',
   'ウェブのフォームの{各部分|かくぶぶん}の{名前|なまえ}を{覚|おぼ}え、{入力|にゅうりょく}した{内容|ないよう}をコンピューターがどのように{確|たし}かめるかを{説明|せつめい}できるようになります。',
   'B1', reading, conv, tags=['webb', 'teknik', 'nätet'])
