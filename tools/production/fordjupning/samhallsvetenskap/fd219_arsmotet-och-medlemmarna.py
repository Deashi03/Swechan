import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
reading = ('Årsmötet i en förening', [
 'En gång om året har varje förening ett årsmöte. Det är föreningens högsta beslutande möte, och alla medlemmar som har rösträtt får vara med. Föreningen använder sitt medlemsregister för att skicka en kallelse till alla. Registret innehåller personuppgifter, så föreningen får inte lämna ut det till vem som helst.',
 'Före mötet skriver styrelsen en verksamhetsberättelse. Där står vad föreningen har gjort under året, hur många medlemmar den har och hur ekonomin ser ut. Föreningens revisor, som oftast är en vanlig medlem, har gått igenom kvitton, bokföring och protokoll. På mötet läser revisorn upp sin rapport. Om allt har gått rätt till föreslår revisorn att styrelsen ska få ansvarsfrihet, och sedan röstar medlemmarna om det.',
 'Därefter väljs en ny styrelse. Valberedningen har under året pratat med medlemmarna och frågat vem som vill sitta i styrelsen. Nu lägger den fram sitt förslag. Medlemmarna kan ändå föreslå andra personer.',
 'Medlemmarna kan också påverka genom att skriva en motion, alltså ett skriftligt förslag till årsmötet. En medlem i en idrottsklubb kan till exempel föreslå att klubben ska erbjuda familjemedlemskap, så att hela familjen kan vara med för en enda avgift. Styrelsen svarar på motionen, och sedan röstar årsmötet.',
 'Det finns olika sorters medlemmar. En stödmedlem betalar avgift för att stödja föreningen men är inte med i verksamheten. En hedersmedlem har gjort mycket för föreningen och får bli medlem som ett tack, ofta utan att betala. Många föreningar erbjuder också en medlemsförmån, till exempel lägre pris på kurser eller gratis lån av föreningens båtar.'],
 [ch('q1', 'detail', 'Vem föreslår vilka som ska sitta i den nya styrelsen?', ['Valberedningen', 'Revisorn', 'Stödmedlemmarna', 'Kassören'],
     'Valberedningen har under året pratat med medlemmarna och frågat vem som vill sitta i styrelsen.', '{役員選考委員会|やくいんせんこういいんかい}が、{誰|だれ}が{理事会|りじかい}に{入|はい}りたいかを{会員|かいいん}に{聞|き}いて{回|まわ}ります。'),
  tf('q2', 'detail', 'Föreningen får lämna ut medlemsregistret till vem som helst.', False,
     'Registret innehåller personuppgifter, så föreningen får inte lämna ut det till vem som helst.', '{会員名簿|かいいんめいぼ}には{個人情報|こじんじょうほう}が{含|ふく}まれるので、{誰|だれ}にでも{渡|わた}すことはできません。'),
  ch('q3', 'usage', 'Yuki vill att klubben ska köpa en ny båt och skriver ett förslag till årsmötet. Vad skriver hon?', ['En motion', 'En verksamhetsberättelse', 'Ett medlemsregister', 'En medlemsförmån'],
     'Medlemmarna kan också påverka genom att skriva en motion, alltså ett skriftligt förslag till årsmötet.', '{会員|かいいん}が{年次総会|ねんじそうかい}に{出|だ}す{書面|しょめん}の{提案|ていあん}は「motion」です。'),
  tf('q4', 'inference', 'Om revisorn hittar allvarliga fel kanske styrelsen inte får ansvarsfrihet.', True,
     'Om allt har gått rätt till föreslår revisorn att styrelsen ska få ansvarsfrihet, och sedan röstar medlemmarna om det.', 'すべてが{正|ただ}しく{行|おこな}われていれば、{監事|かんじ}は{責任解除|せきにんかいじょ}を{提案|ていあん}します。そうでなければ、{責任解除|せきにんかいじょ}されないこともあります。'),
  ch('q5', 'inference', 'Vilken sorts medlem är troligen en tidigare ordförande som har lett klubben i trettio år?', ['Hedersmedlem', 'Stödmedlem', 'Revisor', 'Valberedning'],
     'En hedersmedlem har gjort mycket för föreningen och får bli medlem som ett tack, ofta utan att betala.', '{団体|だんたい}のために{多|おお}くのことをした{人|ひと}は、お{礼|れい}として{名誉会員|めいよかいいん}になります。')])
conv = ('Ni pratar om årsmöten och om att vara medlem i en förening.',
 ['Har du varit med på ett årsmöte? Hur gick det till?', 'Vilken medlemsförmån skulle få dig att gå med i en förening?',
  'Skulle du vilja sitta i en valberedning eller vara revisor? Varför?', 'Finns det liknande möten i föreningar i Japan?'])
fd(219, 'arsmotet-och-medlemmarna', 'Årsmötet och medlemmarna', '{年次総会|ねんじそうかい}と{会員|かいいん}',
   'Lär dig följa ett årsmöte i en svensk förening och förstå hur medlemmarna kan granska styrelsen och påverka beslut.',
   'スウェーデンの{団体|だんたい}の{年次総会|ねんじそうかい}の{流|なが}れを{追|お}い、{会員|かいいん}が{理事会|りじかい}をどう{確認|かくにん}し、{決定|けってい}にどう{関|かか}われるかを{理解|りかい}できるようになります。',
   'B2', reading, conv, tags=['samhälle', 'föreningsliv'])
