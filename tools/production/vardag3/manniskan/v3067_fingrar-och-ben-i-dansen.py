import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v3 import *
fix('s.barfota.1', defSv='Utan något på fötterna.', defJa='{足|あし}に{何|なに}もはかずに。')
reading = ('Första danslektionen', [
 'I torsdags gick Lisa på sin första lektion i modern dans. Alla dansade barfota på det varma trägolvet, och Lisa tyckte att det kändes konstigt i början.',
 'Läraren Per började med händerna. – Sträck ut fingrarna, sa han. Långfingret ska peka mot taket och lillfingret ut åt sidan. Lisa hade en ring på ringfingret, och den fick hon ta av, så att den inte skulle skada någon.',
 'Sedan skulle alla vända sig åt vänster. Lisa är högerhänt och vände sig åt fel håll hela tiden. Kenji, som stod bredvid henne, är vänsterhänt. – För mig är det lätt åt vänster, skrattade han.',
 'Efter en stund gick de på tå över golvet, långsamt och tyst. Det gjorde ont i vaderna! – Det här kommer ni att känna i morgon, sa Per.',
 'Till sist låg alla på golvet. – Böj benen och känn hur knäskålen rör sig, sa Per. Sedan skulle de lägga en hand i knävecket. På väg hem var Lisa trött men glad. Hon ska gå tillbaka nästa torsdag.'],
 [tf('q1', 'detail', 'Alla dansade med skor på sig.', False,
     'Alla dansade barfota på det varma trägolvet, och Lisa tyckte att det kändes konstigt i början.', 'みんなは{暖|あたた}かい{木|き}の{床|ゆか}の{上|うえ}で、はだしで{踊|おど}りました。'),
  ch('q2', 'detail', 'Varför tog Lisa av sin ring?', ['Så att den inte skulle skada någon', 'För att den var för stor', 'För att hon hade tappat den', 'För att läraren ville ha den'],
     'Lisa hade en ring på ringfingret, och den fick hon ta av, så att den inte skulle skada någon.', 'だれかをけがさせないように、{薬指|くすりゆび}の{指輪|ゆびわ}を{外|はず}しました。'),
  ch('q3', 'usage', 'Varför var det lätt för Kenji att vända sig åt vänster?', ['Han är vänsterhänt', 'Han är högerhänt', 'Han har dansat i många år', 'Han stod längst fram'],
     'Kenji, som stod bredvid henne, är vänsterhänt.', 'ケンジは{左利|ひだりき}きなので、{左|ひだり}に{向|む}くのが{簡単|かんたん}です。'),
  tf('q4', 'inference', 'Det är jobbigt för benen att gå på tå länge.', True,
     'Det gjorde ont i vaderna!', 'つま{先立|さきだ}ちで{歩|ある}いたので、ふくらはぎが{痛|いた}くなりました。'),
  ch('q5', 'inference', 'Vad tycker Lisa om kursen?', ['Hon tycker om den och vill fortsätta', 'Hon vill sluta', 'Hon tycker att den är för lätt', 'Hon vill byta lärare'],
     'Hon ska gå tillbaka nästa torsdag.', 'リサは{疲|つか}れていますが{楽|たの}しく、{来週|らいしゅう}の{木曜日|もくようび}もまた{行|い}くつもりです。')])
conv = ('Ni pratar om kroppen och om att röra sig.',
 ['Är du högerhänt eller vänsterhänt?', 'Går du gärna barfota? Var?', 'Har du dansat någon gång? Hur kändes det?',
  'Vilken del av kroppen brukar göra ont efter träning?'])
v3(67, 'fingrar-och-ben-i-dansen', 'Fingrar och ben i dansen', 'ダンスで{使|つか}う{指|ゆび}と{脚|あし}',
   'Lär dig namnen på fingrarna och delar av benet, och berätta om du är höger- eller vänsterhänt och hur kroppen känns efter träning.',
   '{指|ゆび}や{脚|あし}の{部分|ぶぶん}の{名前|なまえ}を{覚|おぼ}え、{右利|みぎき}きか{左利|ひだりき}きか、{運動|うんどう}のあと{体|からだ}がどう{感|かん}じるかを{話|はな}せるようになります。',
   'A2', reading, conv, tags=['kroppen', 'dans'])
