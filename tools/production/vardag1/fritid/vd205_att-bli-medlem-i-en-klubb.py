import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from vd import *
fix('s.idrottsförening.1', examples=[{'sv': 'Barnen spelar fotboll i en idrottsförening nära skolan.', 'ja': '{子|こ}どもたちは{学校|がっこう}の{近|ちか}くのスポーツクラブでサッカーをしています。'}])
fix('s.årsmöte.1', examples=[{'sv': 'Årsmötet valde en ny ordförande.', 'ja': '{年次総会|ねんじそうかい}で、{新|あたら}しい{会長|かいちょう}が{選|えら}ばれました。'}],
    usageNote={'sv': 'Årsmötet bestämmer mer än någon annan i föreningen, också mer än ordföranden.',
               'ja': '{年次総会|ねんじそうかい}は{団体|だんたい}の{中|なか}でいちばん{強|つよ}い{決定権|けっていけん}をもち、{会長|かいちょう}よりも{上|うえ}です。'})
fix('s.förbund.2', examples=[{'sv': 'Förbundet ordnar matcher och tävlingar i hela landet.', 'ja': '{連盟|れんめい}が{全国|ぜんこく}の{試合|しあい}や{大会|たいかい}を{運営|うんえい}しています。'}])
reading = ('Saki börjar i en klubb', [
 'Saki är nio år och vill spela fotboll. Hennes kompis Ida är redan medlem i en idrottsförening nära skolan. En tisdag går Saki och hennes pappa Takeshi dit för att prova. Klubben har ett litet klubbhus bredvid planen.',
 'I Japan tränar många barn i skolans klubbar, bukatsu. I Sverige är det vanligare att barnen går med i en förening på fritiden. Takeshi förstår att föreningslivet är en viktig del av det svenska samhället. Nästan alla vuxna som hjälper till i klubben gör det ideellt, utan lön.',
 'För att bli medlem betalar man en medlemsavgift varje år. Pengarna går till planen, bollar och resor. Klubben får också pengar av en sponsor, ett företag i staden. Två gånger om året säljer barnen lotter.',
 'Föreningen har en ordförande, och på årsmötet i mars kan alla medlemmar vara med och bestämma. Klubben är också med i ett förbund för fotboll, som bestämmer reglerna och ordnar tävlingar i hela landet.',
 'Efter den första träningen är Saki glad och smutsig. – Får jag börja här? frågar hon. Takeshi säger ja, och han lovar tränaren att baka till fikat i klubbhuset.'],
 [ch('q1', 'detail', 'Var spelar Ida fotboll?', ['I en idrottsförening nära skolan', 'I skolan på lektionerna', 'I en klubb i Japan', 'Hemma på gården'],
     'Hennes kompis Ida är redan medlem i en idrottsförening nära skolan.', '{学校|がっこう}の{近|ちか}くのスポーツクラブです。'),
  ch('q2', 'usage', 'Vad betyder det att de vuxna hjälper till ideellt?', ['De får ingen lön för det', 'De är tränare på heltid', 'De betalar ingen medlemsavgift', 'De bestämmer allt i klubben'],
     'Nästan alla vuxna som hjälper till i klubben gör det ideellt, utan lön.', '「ideellt」は、{給料|きゅうりょう}をもらわずに、という{意味|いみ}です。'),
  ch('q3', 'detail', 'Vem bestämmer reglerna för fotboll i hela landet?', ['Förbundet', 'Ordföranden i klubben', 'Sponsorn', 'Föräldrarna'],
     'Klubben är också med i ett förbund för fotboll, som bestämmer reglerna och ordnar tävlingar i hela landet.', 'スウェーデンサッカー{連盟|れんめい}です。'),
  tf('q4', 'detail', 'Klubben får pengar från ett företag i staden.', True,
     'Klubben får också pengar av en sponsor, ett företag i staden.', '{町|まち}の{会社|かいしゃ}がスポンサーになっています。'),
  tf('q5', 'inference', 'Bara ordföranden får vara med och bestämma på årsmötet.', False,
     'Föreningen har en ordförande, och på årsmötet i mars kan alla medlemmar vara med och bestämma.', '{年次総会|ねんじそうかい}では、{会員|かいいん}なら{誰|だれ}でも{参加|さんか}して{決|き}めることができます。')])
conv = ('Ni pratar om föreningar och klubbar, i Sverige och i Japan.',
 ['Är du eller någon i din familj medlem i en förening eller klubb?', 'Vad är skillnaden mellan bukatsu i Japan och en svensk idrottsförening?',
  'Skulle du vilja hjälpa till ideellt i en förening? Hur?', 'Vad tycker du om att barn säljer lotter för att klubben ska få pengar?'])
vd(205, 'att-bli-medlem-i-en-klubb', 'Att bli medlem i en klubb', 'クラブの{会員|かいいん}になる',
   'Lär dig att berätta hur en svensk förening fungerar: hur man blir medlem, hur klubben får pengar och hur medlemmarna är med och bestämmer.',
   'スウェーデンの{団体|だんたい}のしくみについて、{会員|かいいん}になる{方法|ほうほう}、クラブがお{金|かね}を{得|え}る{方法|ほうほう}、{会員|かいいん}がどのように{決定|けってい}に{加|くわ}わるかを{話|はな}せるようになります。',
   'B1', reading, conv, tags=['föreningsliv', 'sport', 'samhälle'])
