import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
reading = ('En resa genom Nordamerika', [
 'Nordamerika är en stor kontinent med många olika naturregioner. Om man reser från väster till öster, går man från höga berg över platta slätter till gamla, låga berg vid Atlanten.',
 'I väster ligger Klippiga bergen, en lång bergskedja från Kanada ner genom USA. Många toppar är över 4 000 meter höga och har snö en stor del av året. I skogarna och längs floderna lever grizzlybjörnen, en stor brun björn som gärna fångar fisk.',
 'Öster om bergen börjar prärien, ett stort och platt område med gräs och nästan inga träd. Där levde förr miljontals bisonar, och många av ursprungsfolken levde av att jaga dem. På 1800-talet sköts nästan alla bisonar, men i dag finns det åter några hundratusen. I dag är stora delar av prärien åkrar med vete och majs.',
 'Mitt i landet rinner Mississippifloden från norr till söder och ut i Mexikanska golfen, ett stort och varmt hav söder om USA. Längre österut ligger Appalacherna. De är mycket äldre än Klippiga bergen, och därför har de hunnit nötas ner och blivit låga och runda.',
 'Vid gränsen mellan Kanada och USA finns Stora sjöarna, fem sjöar som är så stora att de ser ut som ett hav när man står på stranden. Den största av dem är världens största insjö med sötvatten om man räknar ytan. Mellan två av sjöarna ligger Niagarafallen, där vattnet faller ner med ett dån som hörs långt bort.'],
 [ch('q1', 'detail', 'Var ligger Klippiga bergen?', ['I västra Nordamerika', 'I östra Nordamerika', 'Mitt på prärien', 'Vid Mexikanska golfen'],
     'I väster ligger Klippiga bergen, en lång bergskedja från Kanada ner genom USA.', 'ロッキー{山脈|さんみゃく}は{北|きた}アメリカの{西部|せいぶ}にあります。'),
  ch('q2', 'usage', 'Vilket djur levde det miljontals av på prärien?', ['Bisonen', 'Grizzlybjörnen', 'Renen', 'Lämmeln'],
     'Där levde förr miljontals bisonar, och många av ursprungsfolken levde av att jaga dem.', '{大草原|だいそうげん}には、{昔|むかし}{何百万頭|なんびゃくまんとう}ものバイソンがいました。'),
  tf('q3', 'inference', 'Appalacherna är låga eftersom de är så gamla.', True,
     'De är mycket äldre än Klippiga bergen, och därför har de hunnit nötas ner och blivit låga och runda.', 'アパラチア{山脈|さんみゃく}はとても{古|ふる}いので、{削|けず}られて{低|ひく}く{丸|まる}くなりました。'),
  ch('q4', 'detail', 'Var rinner Mississippifloden ut?', ['I Mexikanska golfen', 'I Stora sjöarna', 'I Atlanten vid Kanada', 'I Niagarafallen'],
     'Mitt i landet rinner Mississippifloden från norr till söder och ut i Mexikanska golfen, ett stort och varmt hav söder om USA.', 'ミシシッピ{川|がわ}はメキシコ{湾|わん}に{流|なが}れ{込|こ}みます。'),
  tf('q5', 'detail', 'Niagarafallen ligger mellan två av Stora sjöarna.', True,
     'Mellan två av sjöarna ligger Niagarafallen, där vattnet faller ner med ett dån som hörs långt bort.', 'ナイアガラの{滝|たき}は、{五大湖|ごだいこ}のうちの{二|ふた}つの{湖|みずうみ}の{間|あいだ}にあります。')])
conv = ('Ni pratar om naturen i Nordamerika.',
 ['Vilken del av Nordamerika skulle du helst vilja besöka? Varför?', 'Har du sett ett stort vattenfall, till exempel Niagarafallen?',
  'Varför tror du att nästan alla bisonar sköts på 1800-talet?', 'Vilka naturregioner i Japan liknar de i texten?'])
F = [('Övre sjön (Lake Superior) är världens största sötvattensjö räknat efter yta. Niagarafallen ligger på Niagarafloden mellan Eriesjön och Ontariosjön.', 'Encyclopaedia Britannica, ”Lake Superior”, ”Niagara Falls”', 'aldrig'),
     ('Bisonen jagades nästan till utrotning på 1800-talet; i dag finns flera hundratusen bisonar i Nordamerika, de flesta i privata hjordar.', 'Encyclopaedia Britannica, ”bison”', 'aldrig')]
fd(461, 'nordamerikas-naturregioner', 'Nordamerikas naturregioner', '{北米|ほくべい}の{自然地域|しぜんちいき}',
   'Lär dig beskriva de stora naturregionerna i Nordamerika, från bergen i väster till sjöarna och floderna i öster.',
   '{西|にし}の{山|やま}から{東|ひがし}の{湖|みずうみ}や{川|かわ}まで、{北米|ほくべい}の{大|おお}きな{自然地域|しぜんちいき}を{説明|せつめい}できるようになります。',
   'B1', reading, conv, tags=['geografi', 'nordamerika'], factSources=F)
