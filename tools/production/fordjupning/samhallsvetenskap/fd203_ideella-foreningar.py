import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
reading = ('Föreningslivet i Sverige', [
 'Civilsamhället är den del av samhället som varken är staten, kommunen eller företag. Hit hör föreningar, kyrkor, organisationer och frivilliga nätverk. I Sverige är det mycket vanligt att vara med i en förening, och många är med i flera.',
 'De flesta föreningar är ideella. De arbetar för ett gemensamt ändamål, till exempel idrott, kultur eller att hjälpa andra, och inte för att medlemmarna ska bli rika. Om föreningen har ett allmännyttigt ändamål, till exempel att hjälpa barn med läxor, kan den slippa betala skatt på en del av sina inkomster. Många föreningar skriver också att de är partipolitiskt och religiöst obundna. Då får alla vara med, oavsett vad de röstar på eller tror på.',
 'Varje förening har stadgar. Där står föreningens namn och ändamål, vem som får bli medlem och när årsmötet ska hållas. Det är årsmötet som väljer styrelsen och som kan ändra stadgarna.',
 'Styrelsen leder arbetet mellan årsmötena. Den har en ordförande, som leder styrelsemötena, och en vice ordförande, som tar över när ordföranden inte kan. Kassören har hand om föreningens pengar och berättar på varje möte hur mycket som finns på kontot. Dessutom finns det ofta suppleanter. En suppleant är med på mötena och lyssnar, men får bara rösta när en vanlig ledamot är borta. Det gör att styrelsen kan fatta beslut även när någon är sjuk.',
 'Många lokala föreningar är med i ett riksförbund, som samlar föreningar från hela landet. Riksförbundet ordnar kurser för ledarna och talar för alla medlemmar när det gäller politik. På så sätt kan en liten förening i en by få en röst i hela Sverige.'],
 [ch('q1', 'detail', 'Vem väljer styrelsen i en förening?', ['Årsmötet', 'Kassören', 'Riksförbundet', 'Kommunen'],
     'Det är årsmötet som väljer styrelsen och som kan ändra stadgarna.', '{理事会|りじかい}を{選|えら}び、{規約|きやく}を{変|か}えられるのは{年次総会|ねんじそうかい}です。'),
  tf('q2', 'detail', 'En suppleant får alltid rösta på styrelsemötena.', False,
     'En suppleant är med på mötena och lyssnar, men får bara rösta när en vanlig ledamot är borta.', '{補欠|ほけつ}は{会議|かいぎ}に{出|で}て{聞|き}いていますが、{投票|とうひょう}できるのは{正式|せいしき}な{委員|いいん}が{欠席|けっせき}したときだけです。'),
  ch('q3', 'usage', 'Vem i styrelsen har hand om föreningens pengar?', ['Kassören', 'Suppleanten', 'Vice ordföranden', 'Riksförbundet'],
     'Kassören har hand om föreningens pengar och berättar på varje möte hur mycket som finns på kontot.', 'お{金|かね}を{管理|かんり}するのは{会計係|かいけいがかり}（kassör）です。'),
  tf('q4', 'inference', 'En förening som är religiöst obunden kan ha medlemmar med olika tro.', True,
     'Då får alla vara med, oavsett vad de röstar på eller tror på.', 'その{場合|ばあい}、{投票先|とうひょうさき}や{信仰|しんこう}に{関係|かんけい}なく、{誰|だれ}でも{参加|さんか}できます。'),
  ch('q5', 'inference', 'Hur kan en liten förening få en röst i hela Sverige?', ['Genom att vara med i ett riksförbund', 'Genom att ha många suppleanter', 'Genom att ändra stadgarna', 'Genom att betala skatt'],
     'På så sätt kan en liten förening i en by få en röst i hela Sverige.', '{全国連盟|ぜんこくれんめい}に{加盟|かめい}することで、{村|むら}の{小|ちい}さな{協会|きょうかい}もスウェーデン{全体|ぜんたい}で{発言|はつげん}できるようになります。')])
conv = ('Ni pratar om föreningar och om att engagera sig.',
 ['Är du eller har du varit med i en förening? Vad gjorde ni?', 'Vilken roll i en styrelse skulle passa dig bäst? Varför?',
  'Hur ser föreningslivet ut i Japan, jämfört med i Sverige?', 'Vad betyder civilsamhället för ett land, tycker du?'])
fd(203, 'ideella-foreningar', 'Ideella föreningar', '{非営利団体|ひえいりだんたい}',
   'Lär dig förstå hur en svensk förening är organiserad, vem som gör vad i styrelsen och vilken roll föreningarna har i samhället.',
   'スウェーデンの{協会|きょうかい}がどのように{組織|そしき}されているか、{理事会|りじかい}で{誰|だれ}が{何|なに}をするか、{団体|だんたい}が{社会|しゃかい}でどんな{役割|やくわり}を{持|も}っているかを{理解|りかい}できるようになります。',
   'B2', reading, conv, tags=['samhälle', 'föreningsliv'])
