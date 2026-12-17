import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v4 import *
reading = ('Olles vecka', [
 'Olle är sjuttioåtta år och har varit pensionär i tretton år. – Jag har aldrig haft så mycket att göra, säger han. Han och hans fru Eva håller igång från morgon till kväll.',
 'Varje morgon löser Olle korsordet i tidningen medan Eva läser nyheterna. På tisdagar går de på vattengympa i simhallen. Med pensionärsrabatt kostar det inte så mycket.',
 'På onsdagar träffas en studiecirkel om fåglar hemma hos dem. Den ordnas av pensionärsföreningen, som också gör resor och har dans en gång i månaden. Där är alla seniorer, men ingen kallar sig gammal.',
 'Efter lunch tar Olle alltid en middagsvila i soffan. – En halvtimme, inte mer, säger han. Annars sover han inte på natten.',
 'Sedan Eva ramlade i höstas går hon med rollator när hon ska till affären. Hon får inte längre stå på en stege. När en lampa i taket gick sönder förra veckan ringde de därför kommunens fixartjänst. En man kom dagen efter och bytte lampan.'],
 [ch('q1', 'detail', 'Vad gör Olle varje morgon?', ['Han löser korsordet i tidningen.', 'Han går på vattengympa.', 'Han tar en middagsvila.', 'Han går till affären.'],
     'Varje morgon löser Olle korsordet i tidningen medan Eva läser nyheterna.', 'オッレは{毎朝|まいあさ}、{新聞|しんぶん}のクロスワードを{解|と}きます。'),
  tf('q2', 'detail', 'Vattengympan är dyr för Olle och Eva.', False,
     'Med pensionärsrabatt kostar det inte så mycket.', 'シニア{割引|わりびき}があるので、あまりお{金|かね}がかかりません。'),
  ch('q3', 'usage', 'Vad betyder ”håller igång från morgon till kväll”?', ['De är aktiva hela dagen.', 'De sover länge på morgonen.', 'De arbetar fortfarande.', 'De tittar på tv hela dagen.'],
     'Han och hans fru Eva håller igång från morgon till kväll.', '「hålla igång」は、あまり{休|やす}まずにいつも{何|なに}かをして{過|す}ごすことです。'),
  tf('q4', 'inference', 'Olle vilar inte länge efter lunch, för då sover han dåligt på natten.', True,
     'Annars sover han inte på natten.', '{長|なが}く{休|やす}むと{夜|よる}{眠|ねむ}れないので、30{分|ぷん}だけにしています。'),
  ch('q5', 'detail', 'Vem bytte lampan i taket?', ['En man från kommunens fixartjänst', 'Olle', 'Eva', 'En granne'],
     'När en lampa i taket gick sönder förra veckan ringde de därför kommunens fixartjänst.', '{市|し}の{便利屋|べんりや}サービスの{男性|だんせい}が{来|き}て、{電球|でんきゅう}を{替|か}えました。')])
conv = ('Ni pratar om hur äldre människor har det i vardagen.',
 ['Vad gör äldre människor du känner på dagarna?', 'Vilken hjälp får äldre från kommunen i Sverige och i Japan?',
  'Skulle du vilja gå i en studiecirkel? Om vad?', 'Tar du någon gång en middagsvila?'])
v4(141, 'aldres-vardag', 'Äldres vardag', '{高齢者|こうれいしゃ}の{日常|にちじょう}',
   'Lär dig prata om hur pensionärer fyller sina dagar och om hjälp och rabatter som finns för äldre i Sverige.',
   '{年金生活者|ねんきんせいかつしゃ}がどのように{毎日|まいにち}を{過|す}ごしているか、またスウェーデンで{高齢者|こうれいしゃ}が{受|う}けられる{支援|しえん}や{割引|わりびき}について{話|はな}せるようになります。',
   'B1', reading, conv, tags=['vardag', 'äldre', 'fritid'])
