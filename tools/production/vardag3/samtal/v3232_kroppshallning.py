import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v3 import *
reading = ('Kroppen pratar också', [
 'Johan ska träffa en chef och prata om ett nytt jobb. Hans syster Sara hjälper honom att öva. – Din hållning är viktig, säger hon. Sitt rak i ryggen! Johan rätar på ryggen. – Bra, och håll huvudet högt.',
 'Men Sara ställer en svår fråga, och Johan sjunker ihop. Han hänger med huvudet och ser slokörad ut. Han drar upp axlarna. – Sänk axlarna, säger Sara. Andas lugnt.',
 'Sara förklarar mer. Den som lutar sig fram ser intresserad ut. Den som lutar sig tillbaka ser lugn ut, men kanske lite för lugn. – Stå inte med händerna i sidorna, då ser du arg ut. Och stå inte med händerna i fickorna.',
 'Sedan visar Sara två sätt att stå. Först står hon bredbent och tar mycket plats. Sedan visar hon hur man gör sig liten. Johan skrattar och skruvar på sig. – Så där står jag ofta, säger han.',
 '– Ha inte armarna i kors, säger Sara. Då får du en sluten hållning. Och vänd inte ryggen till chefen när du går ut genom dörren. Dagen efter träffar Johan chefen. Han får jobbet!'],
 [ch('q1', 'detail', 'Vad ska Johan göra?', ['Träffa en chef och prata om ett nytt jobb', 'Hålla ett tal', 'Spela teater', 'Åka på semester'],
     'Johan ska träffa en chef och prata om ett nytt jobb.', 'ヨハンは{新|あたら}しい{仕事|しごと}のことで{上司|じょうし}になる{人|ひと}と{会|あ}います。'),
  ch('q2', 'detail', 'Vad händer när Sara ställer en svår fråga?', ['Johan sjunker ihop.', 'Johan skrattar.', 'Johan går hem.', 'Johan blir arg.'],
     'Men Sara ställer en svår fråga, och Johan sjunker ihop.', '{難|むずか}しい{質問|しつもん}をされると、ヨハンの{姿勢|しせい}はくずれてしまいます。'),
  ch('q3', 'usage', 'Vad menar Sara med ”Sänk axlarna”?', ['Ta det lugnt.', 'Stå upp.', 'Ta av dig jackan.', 'Prata högre.'],
     'Andas lugnt.', '「{肩|かた}の{力|ちから}を{抜|ぬ}いて、{落|お}ち{着|つ}いて」という{意味|いみ}です。'),
  tf('q4', 'detail', 'Enligt Sara ser man arg ut med händerna i sidorna.', True,
     '– Stå inte med händerna i sidorna, då ser du arg ut.', '{腰|こし}に{手|て}を{当|あ}てると{怒|おこ}っているように{見|み}える、とサラは{言|い}います。'),
  tf('q5', 'inference', 'Övningen med Sara hjälpte Johan.', True,
     'Han får jobbet!', '{練習|れんしゅう}のおかげで、ヨハンは{仕事|しごと}をもらえました。')])
conv = ('Ni pratar om kroppshållning och vad den visar.',
 ['Hur sitter du när du är nervös?', 'Vad tycker man om att stå med händerna i fickorna i ditt land?',
  'När behöver du sänka axlarna?', 'Hur visar man med kroppen att man är intresserad?'])
v3(232, 'kroppshallning', 'Kroppshållning', '{姿勢|しせい}',
   'Lär dig beskriva hur någon sitter och står, och vad hållningen säger om självkänsla, nervositet och intresse.',
   '{人|ひと}の{座|すわ}り{方|かた}や{立|た}ち{方|かた}を{説明|せつめい}し、{姿勢|しせい}から{自信|じしん}や{緊張|きんちょう}、{関心|かんしん}がどう{伝|つた}わるかについて{話|はな}せるようになります。',
   'B1', reading, conv, tags=['vardag', 'kommunikation', 'kroppsspråk'])
