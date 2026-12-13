import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fo import *
fix('s.stamma.1', defSv='Tala med avbrott och säga början av ord flera gånger, till exempel när man är nervös.')
fix('s.självbiografi.1', explanation={
    'sv': 'I en självbiografi skriver en person om sitt eget liv. Den som skriver har själv varit med om det hon berättar, men boken är ofta skriven långt senare. Hon vill kanske också ge en fin bild av sig själv.',
    'ja': '「självbiografi（{自伝|じでん}）」では、{本人|ほんにん}が{自分|じぶん}の{人生|じんせい}について{書|か}きます。{書|か}く{人|ひと}は{語|かた}っていることを{自分|じぶん}で{経験|けいけん}していますが、{本|ほん}はずっと{後|あと}になって{書|か}かれることが{多|おお}いです。また、{自分|じぶん}をよく{見|み}せたいと{思|おも}っているかもしれません。'})
fix('s.populärvetenskap.1', defSv='Böcker, artiklar och filmer som förklarar forskning så att alla kan förstå.',
    defJa='{専門家|せんもんか}でない{人|ひと}にもわかるように、{研究|けんきゅう}を{説明|せつめい}する{本|ほん}や{記事|きじ}、{映像|えいぞう}。',
    examples=[{'sv': 'Han läser gärna populärvetenskap om stjärnorna.', 'ja': '{彼|かれ}は{星|ほし}についての{一般向|いっぱんむ}けの{科学書|かがくしょ}をよく{読|よ}みます。'},
              {'sv': 'Många forskare skriver populärvetenskap för att nå fler läsare.', 'ja': '{多|おお}くの{研究者|けんきゅうしゃ}が、より{多|おお}くの{読者|どくしゃ}に{届|とど}くように{一般向|いっぱんむ}けの{科学|かがく}の{文章|ぶんしょう}を{書|か}いています。'}])
fix('s.dokumentär.1', defSv='En film som visar verkliga människor och händelser, på bio eller på tv.',
    defJa='{実際|じっさい}の{人々|ひとびと}や{出来事|できごと}を{見|み}せる、{映画館|えいがかん}やテレビで{見|み}る{映画|えいが}。')
fix('s.faktaruta.1', defSv='En liten ruta i en artikel eller en bok med viktiga fakta, till exempel siffror och viktiga år.')
reading = ('Skönlitteratur och sakprosa', [
 'På ett bibliotek står böckerna ofta i två stora grupper. Skönlitteratur är berättelser som författaren har hittat på. Sakprosa är texter om verkligheten, till exempel artiklar, kokböcker och böcker om historia eller naturen.',
 'I skönlitteratur får vi ofta höra personerna tala. Ett anföringsverb som sa, frågade eller viskade visar att någon säger något. Verbet kan också visa hur en person mår. Om en person stammar, förstår läsaren kanske att hon är nervös. Ibland talar en person länge utan att någon svarar. Det kallas en monolog, och den visar ofta vad personen verkligen tänker.',
 'Sakprosa finns i många former. En biografi berättar om en verklig människas liv och är skriven av någon annan. Författaren har ofta läst brev och dagböcker. I en självbiografi skriver personen i stället om sitt eget liv. Den är personlig, men den som skriver vill kanske ge en fin bild av sig själv.',
 'Populärvetenskap förklarar forskning med enkla ord, så att vanliga läsare kan förstå till exempel hur hjärnan fungerar. En reseskildring berättar om en resa och om platserna och människorna som författaren mötte. Allt har hänt på riktigt, men texten kan ändå vara lika spännande som en påhittad berättelse.',
 'Sakprosa finns inte bara i böcker. En dokumentär visar verkliga händelser på film. I tidningar och på nätet finns ofta en faktaruta, där de viktigaste siffrorna står samlade, så att läsaren snabbt hittar dem.'],
 [ch('q1', 'detail', 'Vem skriver en självbiografi?', ['Personen själv', 'En annan författare', 'En journalist', 'En forskare'],
     'I en självbiografi skriver personen i stället om sitt eget liv.', '{自伝|じでん}は、{本人|ほんにん}が{自分|じぶん}の{人生|じんせい}について{書|か}いたものです。'),
  tf('q2', 'detail', 'En monolog är när två personer talar med varandra.', False,
     'Ibland talar en person länge utan att någon svarar.', 'モノローグは、{一人|ひとり}の{人物|じんぶつ}が{誰|だれ}にも{答|こた}えられずに{長|なが}く{話|はな}すことです。'),
  ch('q3', 'usage', 'Vilket ord passar? En film om verkliga händelser är en …', ['dokumentär', 'biografi', 'monolog', 'faktaruta'],
     'En dokumentär visar verkliga händelser på film.', '{実際|じっさい}の{出来事|できごと}を{見|み}せる{映画|えいが}は「dokumentär（ドキュメンタリー）」です。'),
  tf('q4', 'inference', 'Den som läser en självbiografi bör tänka på att bilden av personen kanske är för fin.', True,
     'Den är personlig, men den som skriver vill kanske ge en fin bild av sig själv.', '{自伝|じでん}を{書|か}く{人|ひと}は{自分|じぶん}をよく{見|み}せたいかもしれないので、{読者|どくしゃ}は{注意|ちゅうい}が{必要|ひつよう}です。'),
  ch('q5', 'inference', 'Vad kan läsaren förstå när en person stammar?', ['Att hon kanske är nervös', 'Att hon är glad', 'Att hon talar ensam', 'Att hon ljuger'],
     'Om en person stammar, förstår läsaren kanske att hon är nervös.', '{人物|じんぶつ}がどもっていると、{読者|どくしゃ}はその{人|ひと}が{緊張|きんちょう}しているのだと{分|わ}かるかもしれません。')])
conv = ('Ni pratar om vad ni brukar läsa och titta på.',
 ['Läser du mest skönlitteratur eller sakprosa? Varför?', 'Vilken människa skulle du vilja läsa en biografi om?',
  'Har du sett en dokumentär som du minns särskilt väl?', 'Om du skrev en reseskildring om Sverige, vad skulle du ta med?'])
fo(40, 'skonlitteratur-och-sakprosa', 'Skönlitteratur och sakprosa', '{文学|ぶんがく}とノンフィクション',
   'Lär dig skilja mellan berättelser och texter om verkligheten och tala om olika former, från dialog och monolog till biografier och dokumentärer.',
   '{作|つく}られた{物語|ものがたり}と{現実|げんじつ}についての{文章|ぶんしょう}を{区別|くべつ}し、{会話|かいわ}やモノローグから{伝記|でんき}やドキュメンタリーまで、いろいろな{形|かたち}について{話|はな}せるようになります。',
   'B2', reading, conv, tags=['litteratur', 'sakprosa', 'texttyper'])
