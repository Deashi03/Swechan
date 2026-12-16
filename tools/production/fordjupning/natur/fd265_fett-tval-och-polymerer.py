import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
reading = ('Från fettmolekyler till långa kedjor', [
 'Nästan allt fett i maten består av triglycerider. En triglycerid är en molekyl där tre fettsyror sitter på en molekyl glycerol. Fet fisk, som lax, sill och makrill, innehåller mycket omättat fett med fettsyror som kroppen behöver.',
 'Fett löser sig inte i vatten. Om man skakar olja och vatten i en flaska, delar de sig snart igen. Men med hjälp av ett ämne som tycker om både vatten och fett kan man få oljan att stanna kvar som mycket små droppar. En sådan blandning kallas emulsion. Mjölk och majonnäs är emulsioner. I majonnäs är det något i äggulan som håller ihop blandningen.',
 'Fett kan också bli tvål. Om man blandar fett med en stark bas, delas triglyceriderna upp i glycerol och fettsyror, och fettsyrorna blir tvål. Reaktionen kallas förtvålning. Förr gjorde många människor sin egen tvål på det sättet, av fett från djur.',
 'En annan viktig grupp av molekyler är polymerer. En polymer är en mycket stor molekyl som består av tusentals små molekyler, monomerer, som sitter ihop i en lång kedja. Man kan jämföra en monomer med en pärla och en polymer med ett långt halsband.',
 'Det finns polymerer i naturen, till exempel stärkelse, cellulosa och naturgummi, som rinner ut ur gummiträd när man skär i barken. Men de flesta polymerer som vi använder i dag är plaster, som görs av olja. Polyeten är den vanligaste plasten. Av den gör man plastpåsar och flaskor. Polyester och nylon är plaster som man kan göra trådar av. De används ofta i kläder, eftersom de är starka och torkar snabbt.'],
 [ch('q1', 'detail', 'Vad består en triglycerid av?', ['Glycerol och tre fettsyror', 'Tre molekyler glycerol', 'Monomerer i en lång kedja', 'Fett och en stark bas'],
     'En triglycerid är en molekyl där tre fettsyror sitter på en molekyl glycerol.', 'トリグリセリドは、グリセロール1{分子|ぶんし}に3つの{脂肪酸|しぼうさん}がついた{分子|ぶんし}です。'),
  ch('q2', 'usage', 'Vilken av dessa är en emulsion?', ['Majonnäs', 'Polyeten', 'Tvål', 'Nylon'],
     'Mjölk och majonnäs är emulsioner.', '{牛乳|ぎゅうにゅう}とマヨネーズは{乳濁液|にゅうだくえき}です。'),
  tf('q3', 'detail', 'Vid förtvålning blandar man fett med en stark syra.', False,
     'Om man blandar fett med en stark bas, delas triglyceriderna upp i glycerol och fettsyror, och fettsyrorna blir tvål.', 'けん{化|か}では、{脂肪|しぼう}を{強|つよ}い{酸|さん}ではなく{強|つよ}い{塩基|えんき}と{混|ま}ぜます。'),
  ch('q4', 'inference', 'Vad motsvarar pärlorna i jämförelsen med ett halsband?', ['Monomerer', 'Polymerer', 'Fettsyror', 'Droppar av olja'],
     'Man kan jämföra en monomer med en pärla och en polymer med ett långt halsband.', 'モノマーは{真珠|しんじゅ}の{玉|たま}、ポリマーは{長|なが}いネックレスにたとえられます。'),
  tf('q5', 'detail', 'Naturgummi är en polymer som finns i naturen.', True,
     'Det finns polymerer i naturen, till exempel stärkelse, cellulosa och naturgummi, som rinner ut ur gummiträd när man skär i barken.', '{天然|てんねん}ゴムは、でんぷんやセルロースと{同|おな}じく、{自然|しぜん}の{中|なか}にあるポリマーです。')])
conv = ('Ni pratar om fett i maten och om plast i vardagen.',
 ['Hur ofta äter du fet fisk? Vilken sort tycker du bäst om?', 'Vilka av dina kläder är gjorda av polyester eller nylon?',
  'Hur försöker man använda mindre plast i Japan och i Sverige?', 'Har du gjort majonnäs eller tvål själv? Hur gick det?'])
fd(265, 'fett-tval-och-polymerer', 'Fett, tvål och polymerer', '{脂肪|しぼう}、{石|せっ}けん、ポリマー',
   'Lär dig beskriva hur fett är byggt och vad man kan göra av det, och förklara vad polymerer är och hur plast och gummi används.',
   '{脂肪|しぼう}がどのようにできていて、そこから{何|なに}が{作|つく}れるかを{説明|せつめい}し、ポリマーとは{何|なに}か、プラスチックやゴムがどう{使|つか}われるかを{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['kemi', 'polymerer'])
