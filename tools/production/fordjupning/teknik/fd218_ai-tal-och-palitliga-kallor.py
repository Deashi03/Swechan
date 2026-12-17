import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
fix('s.vattenmärke.1', examples=[
 {'sv': 'Gratisversionen sätter ett vattenmärke på alla bilder.', 'ja': '{無料版|むりょうばん}では、すべての{画像|がぞう}に{透|す}かしが{入|はい}ります。'},
 {'sv': 'Vissa bilder från AI har dolda vattenmärken som bara datorer kan läsa.', 'ja': 'AI{画像|がぞう}の{中|なか}には、コンピューターだけが{読|よ}み{取|と}れる{隠|かく}れた{透|す}かしが{入|はい}っているものがあります。'}])
fix('s.taligenkänning.1', defSv='Teknik som gör att en dator kan uppfatta vad någon säger och göra om det till text eller order.',
 explanation={'sv': 'Taligenkänning är tekniken bakom att telefonen skriver ner det du säger, eller att en röstassistent förstår en fråga. Datorn lyssnar på ljudet, delar upp det i små delar och gissar vilka ord det är. Taligenkänning fungerar sämre med mycket bakgrundsljud, otydligt tal och ovanliga dialekter. Motsatsen, att datorn läser text högt, kallas talsyntes.',
 'ja': '「taligenkänning（{音声認識|おんせいにんしき}）」は、{電話|でんわ}が{話|はな}したことを{文字|もじ}にしたり、{音声|おんせい}アシスタントが{質問|しつもん}を{理解|りかい}したりするための{技術|ぎじゅつ}です。コンピューターは{音|おと}を{聞|き}き、{小|ちい}さな{部分|ぶぶん}に{分|わ}けて、どの{言葉|ことば}かを{推測|すいそく}します。{周|まわ}りの{音|おと}が{多|おお}いとき、はっきりしない{話|はな}し{方|かた}、めずらしい{方言|ほうげん}では、うまく{働|はたら}かないことがあります。{反対|はんたい}に、コンピューターが{文章|ぶんしょう}を{読|よ}み{上|あ}げることは「talsyntes（{音声合成|おんせいごうせい}）」と{言|い}います。'})
reading = ('När datorn lyssnar och skriver', [
 'För bara några år sedan var det svårt för en dator att förstå vad människor sa. I dag finns taligenkänning i nästan varje telefon. Man kan diktera ett sms i stället för att skriva det, och man kan styra bilen eller lamporna hemma med ett röstkommando som ”Ring mamma” eller ”Tänd i köket”.',
 'Tekniken används också i arbetslivet. En journalist kan ladda upp en ljudfil från en intervju och få en text tillbaka på några minuter. Taligenkänning fungerar ändå sämre när det finns mycket bakgrundsljud eller när någon talar en ovanlig dialekt. Därför måste man alltid läsa igenom texten efteråt.',
 'Ett större problem finns i de språkmodeller som skriver svar på frågor. De kan göra en hallucination, alltså skriva något som låter säkert men som är fel. En modell kan hitta på ett citat, en siffra eller en artikel som inte finns. Den gör det inte för att ljuga, utan för att den skapar text som låter rimlig.',
 'Därför behövs en faktakontroll. Det bästa är att gå till originalkällan, till exempel forskarnas egen rapport eller lagtexten, och inte nöja sig med en text som berättar om den. Varje gång en uppgift berättas vidare kan något bli fel.',
 'AI kan också skapa bilder. Allt fler verktyg sätter ett vattenmärke på sina bilder, ibland ett som bara en dator kan hitta, så att man kan se att bilden är gjord av AI. Samtidigt finns det frågor om upphovsrätt. Modellerna har lärt sig av texter och bilder som människor har skapat, och många av dem vill själva bestämma hur deras verk används.'],
 [ch('q1', 'detail', 'Vad kan en journalist göra med en ljudfil från en intervju?', ['Få den omgjord till text', 'Sätta ett vattenmärke på den', 'Göra en hallucination', 'Styra bilen med den'],
     'En journalist kan ladda upp en ljudfil från en intervju och få en text tillbaka på några minuter.', '{記者|きしゃ}はインタビューの{音声|おんせい}ファイルをアップロードして、{数分|すうふん}で{文字|もじ}にしてもらえます。'),
  tf('q2', 'detail', 'Taligenkänning fungerar lika bra med alla dialekter.', False,
     'Taligenkänning fungerar ändå sämre när det finns mycket bakgrundsljud eller när någon talar en ovanlig dialekt.', 'それでも、{周|まわ}りの{音|おと}が{多|おお}いときや、めずらしい{方言|ほうげん}で{話|はな}すときは、{音声認識|おんせいにんしき}はうまく{働|はたら}きません。'),
  ch('q3', 'usage', 'Vad gör man när man dikterar ett sms?', ['Man säger texten högt till telefonen', 'Man skriver texten med fingrarna', 'Man kontrollerar fakta i texten', 'Man laddar ner en ljudfil'],
     'Man kan diktera ett sms i stället för att skriva det, och man kan styra bilen eller lamporna hemma med ett röstkommando som ”Ring mamma” eller ”Tänd i köket”.', 'SMSを{書|か}く{代|か}わりに{音声入力|おんせいにゅうりょく}したり、「ママに{電話|でんわ}」「{台所|だいどころ}の{電気|でんき}をつけて」のような{音声|おんせい}コマンドで{車|くるま}や{家|いえ}の{明|あ}かりを{操作|そうさ}したりできます。'),
  ch('q4', 'inference', 'Varför är det bäst att gå till originalkällan?', ['Uppgifter kan bli fel när de berättas vidare', 'Originalkällan är alltid kortast', 'Språkmodeller skriver originalkällor', 'Det krävs enligt upphovsrätten'],
     'Varje gång en uppgift berättas vidare kan något bli fel.', '{情報|じょうほう}が{伝|つた}えられるたびに、どこかが{間違|まちが}ってしまうことがあります。'),
  tf('q5', 'inference', 'En språkmodell som hittar på en källa gör det för att lura läsaren.', False,
     'Den gör det inte för att ljuga, utan för att den skapar text som låter rimlig.', 'それは{嘘|うそ}をつくためではなく、もっともらしく{聞|き}こえる{文章|ぶんしょう}を{作|つく}るからです。')])
conv = ('Ni pratar om hur ni använder röst och AI i vardagen och hur man vet vad som är sant.',
 ['Brukar du diktera meddelanden? Fungerar det bra på ditt språk?', 'Har du fått ett svar från en AI som var fel? Vad hände?',
  'Hur gör du en faktakontroll när du läser något på nätet?', 'Vem tycker du ska äga en bild som en AI har gjort?'])
fd(218, 'ai-tal-och-palitliga-kallor', 'AI, tal och pålitliga källor', 'AI、{音声|おんせい}、{信頼|しんらい}できる{情報源|じょうほうげん}',
   'Lär dig förklara hur taligenkänning används, varför svar från AI kan vara fel och hur man kontrollerar uppgifter.',
   '{音声認識|おんせいにんしき}がどう{使|つか}われているか、AIの{答|こた}えがなぜ{間違|まちが}うことがあるか、そして{情報|じょうほう}をどう{確|たし}かめるかを{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['teknik', 'AI'])
