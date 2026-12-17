import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v3 import *
fix('s.ordaccent.1', explanation={'sv': 'Ordaccenten är hur tonen går upp och ner i ett längre ord, till exempel huset eller sommar. Tanken med den första sortens ton är en behållare för bensin, men tanken med den andra är något man tänker. Japanska har också en sorts ordaccent, men den fungerar på ett annat sätt.',
 'ja': '{語|ご}アクセントは、「huset」や「sommar」のような{長|なが}めの{単語|たんご}で{音|おと}がどう{上|あ}がり{下|さ}がりするかということです。「tanken」は{一|ひと}つ{目|め}の{型|かた}だとガソリンのタンク、{二|ふた}つ{目|め}の{型|かた}だと「{考|かんが}え」になります。{日本語|にほんご}にも{一種|いっしゅ}の{語|ご}アクセントがありますが、しくみは{違|ちが}います。'})
fix('s.enstavig.1', defSv='Om ett ord: som bara har en vokal, som hus och bil.',
    defJa='{単語|たんご}について：「hus」や「bil」のように、{母音|ぼいん}が{一|ひと}つしかない（{音節|おんせつ}が{一|ひと}つの）。',
    explanation={'sv': 'Ett enstavigt ord har bara en vokal, som hus, bil och glas. Enstaviga ord har alltid accent 1.',
                 'ja': '{一音節|いちおんせつ}の{単語|たんご}は、「hus」「bil」「glas」のように{母音|ぼいん}が{一|ひと}つだけです。{一音節|いちおんせつ}の{単語|たんご}は、いつもアクセント1です。'})
fix('s.flerstavig.1', defSv='Om ett ord: som inte är enstavigt, utan har två eller fler vokaler, som huset och sommar.',
    defJa='{単語|たんご}について：{一音節|いちおんせつ}ではなく、「huset」や「sommar」のように{母音|ぼいん}が{二|ふた}つ{以上|いじょう}ある。',
    explanation={'sv': 'Ett flerstavigt ord har två eller fler vokaler, som sommar och tomater. Det är bara flerstaviga ord som kan ha accent 2.',
                 'ja': '{多音節|たおんせつ}の{単語|たんご}は、「sommar」や「tomater」のように{母音|ぼいん}が{二|ふた}つ{以上|いじょう}あります。アクセント2になれるのは{多音節|たおんせつ}の{単語|たんご}だけです。'})
reading = ('Tanken eller tanken?', [
 'Kenji läser en bok på svenska om ett brott. Polisen hittar en bil som har stått still hela natten, och en polis säger: ”Tanken var tom.” Kenji läser meningen högt för sin vän Elsa. Hon skrattar: – Du sa att det var tomt i ditt huvud!',
 'Elsa förklarar att flerstaviga ord på svenska har en av två ordaccenter. Med accent 1 går tonen ner en gång. Med accent 2 går tonen upp och ner två gånger i många dialekter, till exempel i Stockholm. Det är det som ger svenskan dess tydliga melodi.',
 'Oftast hörs ingen stor betydelseskillnad, men i några ordpar är accenten viktig. Tanken med accent 1 är en behållare för bensin, och tanken med accent 2 är något man tänker. Enstaviga ord, som bil och hus, har bara en stavelse. De har alltid accent 1.',
 'Japanska har också en sorts ordaccent. Det japanska ordet はし kan betyda både pinnar och bro, beroende på tonen. Därför tror Elsa att Kenji borde höra skillnaden lätt. Men Kenji blandar ofta ihop accenterna, eftersom de svenska tonerna går på ett annat sätt.',
 'Melodin skiljer sig också mellan olika delar av landet. I Skåne, Göteborg och Dalarna låter ordaccenterna olika, och i Finland använder de flesta som talar svenska inga ordaccenter alls. Kenji härmar Elsa tills han kan uttala båda accenterna.'],
 [ch('q1', 'detail', 'Vad läser Kenji?', ['En bok om ett brott', 'En kokbok', 'En tidning', 'En bok om musik'],
     'Kenji läser en bok på svenska om ett brott.', 'ケンジはスウェーデン{語|ご}で{事件|じけん}の{本|ほん}を{読|よ}んでいます。'),
  ch('q2', 'inference', 'Varför skrattar Elsa?', ['Kenji sa tanken med fel accent.', 'Kenji läste för fort.', 'Boken var rolig.', 'Kenji läste fel bok.'],
     'Hon skrattar: – Du sa att det var tomt i ditt huvud!', 'ケンジがアクセント2で「tanken（{考|かんが}え）」と{言|い}ったので、{頭|あたま}が{空|から}っぽだという{意味|いみ}になりました。'),
  ch('q3', 'usage', 'Vilken accent har ett enstavigt ord som hus?', ['Accent 1', 'Accent 2', 'Ingen accent', 'Båda'],
     'De har alltid accent 1.', '{一音節|いちおんせつ}の{単語|たんご}は、いつもアクセント1です。'),
  tf('q4', 'detail', 'Japanska har också ord där tonen skiljer betydelsen åt.', True,
     'Det japanska ordet はし kan betyda både pinnar och bro, beroende på tonen.', '「はし」は{音|おと}の{上|あ}がり{下|さ}がりで「{箸|はし}」にも「{橋|はし}」にもなります。'),
  tf('q5', 'inference', 'Alla som talar svenska använder ordaccenterna på samma sätt.', False,
     'I Skåne, Göteborg och Dalarna låter ordaccenterna olika, och i Finland använder de flesta som talar svenska inga ordaccenter alls.', '{地域|ちいき}によって{語|ご}アクセントは{違|ちが}い、フィンランドではほとんど{使|つか}われません。')])
conv = ('Ni pratar om ordaccenter och om språk där tonen kan ändra ett ords betydelse.',
 ['Kan du höra skillnaden mellan accent 1 och accent 2?', 'Har du varit med om ett missförstånd på grund av en ordaccent?',
  'Vilka japanska ord skiljer sig bara i tonen?', 'Hur låter melodin i din egen dialekt?'])
v3(55, 'ordaccenter', 'Ordaccenter', '{語|ご}アクセント',
   'Lär dig förstå hur svenskans två ordaccenter låter, när de kan ändra ett ords betydelse och hur melodin skiljer sig mellan olika delar av landet.',
   'スウェーデン{語|ご}の{二|ふた}つの{語|ご}アクセントがどう{聞|き}こえるか、いつ{単語|たんご}の{意味|いみ}を{変|か}えるか、{地域|ちいき}によってメロディーがどう{違|ちが}うかがわかるようになります。',
   'B1', reading, conv, tags=['vardag', 'uttal', 'språk'])
