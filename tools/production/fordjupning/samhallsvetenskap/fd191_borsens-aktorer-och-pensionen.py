import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
fix('s.pensionssystem.1', explanation={
 'sv': 'Det svenska pensionssystemet brukar beskrivas som tre delar. Den första är den allmänna pensionen från staten. Den andra är pensionen från arbetsgivaren. Den tredje är det egna, privata sparandet. Hur mycket pension man får beror mest på hur mycket man har arbetat och hur hög lön man har haft under livet.',
 'ja': 'スウェーデンの{年金制度|ねんきんせいど}は、よく{三|みっ}つの{部分|ぶぶん}で{説明|せつめい}されます。{一|ひと}つ{目|め}は{国|くに}の{公的年金|こうてきねんきん}、{二|ふた}つ{目|め}は{雇用主|こようぬし}からの{企業年金|きぎょうねんきん}、{三|みっ}つ{目|め}は{自分|じぶん}で{行|おこな}う{個人|こじん}の{貯蓄|ちょちく}です。もらえる{年金|ねんきん}の{額|がく}は、{主|おも}に{一生|いっしょう}の{間|あいだ}にどれだけ{働|はたら}いて{稼|かせ}いだかによって{決|き}まります。'})
reading = ('Vem äger aktierna?', [
 'På börsen möts många olika investerare. En del är småsparare, alltså vanliga människor som sparar ganska små summor i aktier och fonder. Det finns många småsparare i Sverige, men de äger ändå bara en liten del av aktierna.',
 'De största ägarna är institutionella investerare, till exempel pensionsfonder och försäkringsbolag. De investerar andra människors pengar och köper och säljer mycket stora summor. När de säljer kan kurserna gå ner mycket.',
 'I en fond arbetar en fondförvaltare som bestämmer vilka aktier fonden ska köpa och sälja. Fondförvaltaren läser rapporter från analytiker. En analytiker undersöker ett företags ekonomi och framtid och skriver om aktien ska köpas eller säljas. Men även analytiker kan ha fel. Ingen vet säkert hur kurserna kommer att gå, till exempel efter en börsintroduktion, när ett nytt företag börjar sälja sina aktier på börsen.',
 'För att handeln ska vara rättvis finns det regler. Insiderhandel är förbjudet: den som vet något hemligt om ett företag får inte köpa eller sälja aktier i det innan nyheten är känd för alla. Det kan ge fängelse.',
 'Många småsparare äger aktier utan att tänka på det, nämligen genom sin pension. Det svenska pensionssystemet har tre delar: den allmänna pensionen från staten, pensionen från arbetsgivaren och det egna sparandet. Varje månad betalas en pensionsavgift på 18,5 procent av lönen in till den allmänna pensionen. Av den går 16 procent till inkomstpensionen, som är den största delen. Ju mer man har arbetat och ju högre lön man har haft, desto högre inkomstpension får man.'],
 [ch('q1', 'detail', 'Vilka är de största ägarna på börsen?', ['Institutionella investerare', 'Småsparare', 'Analytiker', 'Fondförvaltare'],
     'De största ägarna är institutionella investerare, till exempel pensionsfonder och försäkringsbolag.', 'いちばん{大|おお}きな{株主|かぶぬし}は、{年金基金|ねんきんききん}や{保険会社|ほけんがいしゃ}などの{機関投資家|きかんとうしか}です。'),
  tf('q2', 'detail', 'Pensionsavgiften är 18,5 procent av lönen.', True,
     'Varje månad betalas en pensionsavgift på 18,5 procent av lönen in till den allmänna pensionen.', '{毎月|まいつき}、{給料|きゅうりょう}の18.5パーセントが{年金保険料|ねんきんほけんりょう}として{公的年金|こうてきねんきん}に{払|はら}い{込|こ}まれます。'),
  ch('q3', 'usage', 'En anställd vet att hennes företag snart ska få dåliga nyheter och säljer sina aktier. Vad kallas det?', ['Insiderhandel', 'Börsintroduktion', 'Inkomstpension', 'Pensionsavgift'],
     'Insiderhandel är förbjudet: den som vet något hemligt om ett företag får inte köpa eller sälja aktier i det innan nyheten är känd för alla.', '{秘密|ひみつ}の{情報|じょうほう}を{使|つか}って{株|かぶ}を{売|う}り{買|か}いすることは、インサイダー{取引|とりひき}です。'),
  tf('q4', 'inference', 'En analytiker kan säkert säga hur en aktie kommer att gå.', False,
     'Men även analytiker kan ha fel.', 'アナリストも{間違|まちが}えることがあります。'),
  ch('q5', 'inference', 'Hur kan en småsparare äga aktier utan att tänka på det?', ['Genom sin pension', 'Genom insiderhandel', 'Genom att vara analytiker', 'Genom en börsintroduktion'],
     'Många småsparare äger aktier utan att tänka på det, nämligen genom sin pension.', '{多|おお}くの{個人|こじん}は、{年金|ねんきん}を{通|つう}じて、{意識|いしき}せずに{株|かぶ}を{持|も}っています。')])
conv = ('Ni pratar om börsen och om pensioner.',
 ['Skulle du hellre spara i en fond med en fondförvaltare eller köpa aktier själv?', 'Varför tror du att insiderhandel är förbjudet?',
  'Hur fungerar pensionssystemet i Japan, jämfört med i Sverige?', 'När tycker du att man bör börja tänka på sin pension?'])
fd(191, 'borsens-aktorer-och-pensionen', 'Börsens aktörer och pensionen', '{株式市場|かぶしきしじょう}の{参加者|さんかしゃ}と{年金|ねんきん}',
   'Lär dig förstå vilka som köper och säljer aktier på börsen, vilka regler som gäller och hur din egen pension hänger ihop med börsen.',
   '{株式市場|かぶしきしじょう}で{誰|だれ}が{株|かぶ}を{売|う}り{買|か}いしているか、どんなルールがあるか、そして{自分|じぶん}の{年金|ねんきん}が{株式市場|かぶしきしじょう}とどうつながっているかを{理解|りかい}できるようになります。',
   'B2', reading, conv, tags=['ekonomi', 'pension'],
   factSources=[('Pensionsavgiften är 18,5 procent, varav 16 procent till inkomstpensionen', 'Pensionsmyndigheten', 'årligen')])
