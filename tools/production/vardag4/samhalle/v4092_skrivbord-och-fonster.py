import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v4 import *
reading = ('Pappas nya dator', [
 'Anders har köpt en ny dator, men han är inte van vid den. En lördag kommer hans dotter Elin och hjälper honom.',
 '– Var är alla program? frågar han. Elin visar startmenyn i hörnet. – Och här längst ner är aktivitetsfältet. Där ser du vilka program som är öppna. Hon lägger också en ikon för banken på skrivbordet. – Dubbelklicka på den, så öppnas bankens sida.',
 'Anders har många fönster öppna samtidigt och vet inte vilket som är vilket. Elin visar hur man minimerar de fönster som man inte behöver just nu. Sedan maximerar hon webbläsaren, så att texten blir lättare att läsa.',
 'Anders vill renovera badrummet och funderar på att ta ett privatlån. Han vill skriva ut ett erbjudande från banken, men skrivaren fungerar inte. Elin laddar ner en ny drivrutin, och sedan går det bra.',
 'Till sist ska Anders skicka bilder på det gamla badrummet till ett företag. Bilderna är för stora för mejlet. – Komprimera dem först, säger Elin och visar hur man gör.'],
 [ch('q1', 'detail', 'Var ser Anders vilka program som är öppna?', ['I aktivitetsfältet', 'I startmenyn', 'På skrivbordet', 'I webbläsaren'],
     'Där ser du vilka program som är öppna.', 'タスクバーを{見|み}ると、どのプログラムが{開|ひら}いているかがわかります。'),
  ch('q2', 'usage', 'Vad gör Elin med de fönster som Anders inte behöver just nu?', ['Hon minimerar dem.', 'Hon maximerar dem.', 'Hon skriver ut dem.', 'Hon komprimerar dem.'],
     'Elin visar hur man minimerar de fönster som man inte behöver just nu.', '{今|いま}{使|つか}わないウィンドウは{最小化|さいしょうか}します。'),
  tf('q3', 'detail', 'Skrivaren fungerar direkt.', False,
     'Elin laddar ner en ny drivrutin, och sedan går det bra.', 'プリンターは{最初|さいしょ}は{動|うご}かず、{新|あたら}しいドライバーをダウンロードしてから{使|つか}えるようになりました。'),
  tf('q4', 'inference', 'Anders behöver kanske låna pengar till badrummet.', True,
     'Anders vill renovera badrummet och funderar på att ta ett privatlån.', 'アンデシュはバスルームのリフォームのために{個人|こじん}ローンを{考|かんが}えているので、お{金|かね}を{借|か}りるかもしれません。'),
  ch('q5', 'inference', 'Varför ska Anders komprimera bilderna?', ['De är för stora för mejlet.', 'De är för små.', 'Företaget vill ha dem på papper.', 'Skrivaren fungerar inte.'],
     'Bilderna är för stora för mejlet.', '{写真|しゃしん}が{大|おお}きすぎてメールで{送|おく}れないので、{圧縮|あっしゅく}する{必要|ひつよう}があります。')])
conv = ('Du hjälper en äldre släkting eller vän med datorn.',
 ['Vad är svårast för dig när du får en ny dator?', 'Hur många fönster brukar du ha öppna samtidigt?',
  'Har du haft problem med en skrivare? Vad gjorde du?', 'Vem hjälper äldre människor med datorer och mobiler i din familj?'])
v4(92, 'skrivbord-och-fonster', 'Skrivbord och fönster', 'デスクトップとウィンドウ',
   'Lär dig förklara hur man hittar och ordnar program på datorn och löser vanliga små problem.',
   'パソコンでプログラムを{見|み}つけて{整理|せいり}する{方法|ほうほう}や、よくある{小|ちい}さなトラブルの{解決|かいけつ}{方法|ほうほう}を{説明|せつめい}できるようになります。',
   'B1', reading, conv, tags=['vardag', 'dator'])
