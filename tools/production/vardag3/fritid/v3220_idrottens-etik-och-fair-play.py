import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v3 import *
fix('s.osportslig.1', examples=[
    {'sv': 'Det var osportsligt att inte tacka för matchen.', 'ja': '{試合|しあい}のお{礼|れい}を{言|い}わなかったのは、スポーツマンらしくありませんでした。'},
    {'sv': 'Publiken blev arg när spelaren gjorde något så osportsligt.', 'ja': 'その{選手|せんしゅ}がそんなスポーツマンらしくないことをしたので、{観客|かんきゃく}は{怒|おこ}りました。'}])
fix('s.dopingkontroll.1', defSv='En kontroll där en idrottare lämnar ett prov som testas för förbjudna medel.',
    defJa='{選手|せんしゅ}が{検体|けんたい}を{提出|ていしゅつ}し、{禁止薬物|きんしやくぶつ}が{含|ふく}まれていないか{調|しら}べる{検査|けんさ}。')
fix('s.matchfixning.1', examples=[
    {'sv': 'Två spelare har stängts av för matchfixning.', 'ja': '{二人|ふたり}の{選手|せんしゅ}が{八百長|やおちょう}で{出場停止|しゅつじょうていし}になりました。'},
    {'sv': 'Förbundet utreder om matchen var fixad.', 'ja': '{連盟|れんめい}はその{試合|しあい}が{八百長|やおちょう}だったかどうかを{調査|ちょうさ}しています。'}])
reading = ('Det viktigaste är hur man spelar', [
 'Efter varje match i Leos klubb ställer sig barnen på rad, tackar motståndarna och skakar hand med dem. I klubben ska alla visa respekt för motståndare, domare och lagkamrater. Det kallas fair play.',
 'En dag fuskar en spelare i det andra laget: han låtsas att han blir fälld för att få en straff. Erik säger att det är osportsligt. – Fusk förstör spelet för alla, säger han. Leo lär sig också att vara en god förlorare och gratulera det andra laget, även när han är besviken.',
 'På tv pratar man om doping. En känd idrottare har åkt fast i en dopingkontroll. Sara berättar att Antidoping Sverige kan testa alla som är medlemmar i en förening inom RF, både på tävling och på träning. Kenji minns att alla i Japan pratade om matchfixning 2011, när det upptäcktes inom sumo.',
 'På lördagen går Erik och Leo på fotboll på den stora arenan i stan. När bortalaget gör ett snyggt mål klappar några supportrar på hemmaläktaren händerna. – Det är också fair play, säger Erik.',
 'Klubben arbetar också med inkludering. Alla barn ska få vara med, oavsett var de kommer ifrån eller hur mycket pengar familjen har. Om någon utsätts för rasism eller mobbning ska ledarna ta det på allvar. – Att vinna är roligt, säger Sara, men det viktigaste är hur man spelar.'],
 [ch('q1', 'detail', 'Vad gör barnen efter varje match?', ['Tackar motståndarna och skakar hand', 'Går direkt hem', 'Pratar med domaren om reglerna', 'Delar ut priser'],
     'Efter varje match i Leos klubb ställer sig barnen på rad, tackar motståndarna och skakar hand med dem.', '{相手|あいて}にお{礼|れい}を{言|い}って{握手|あくしゅ}します。'),
  ch('q2', 'usage', 'Varför säger Erik att spelaren är osportslig?', ['Han låtsas att han blir fälld', 'Han gör tre mål', 'Han är skadad', 'Han tackar inte domaren'],
     'En dag fuskar en spelare i det andra laget: han låtsas att han blir fälld för att få en straff.', 'ペナルティをもらうために{倒|たお}されたふりをしたからです。'),
  ch('q3', 'detail', 'Vad hände i Japan 2011?', ['Man upptäckte matchfixning inom sumo', 'Japan vann ett mästerskap i fotboll', 'Doping blev tillåtet', 'Alla klubbar fick nya regler'],
     'Kenji minns att alla i Japan pratade om matchfixning 2011, när det upptäcktes inom sumo.', '{相撲|すもう}の{八百長|やおちょう}が{発覚|はっかく}しました。'),
  tf('q4', 'detail', 'Bara de bästa idrottarna kan få lämna prov i en dopingkontroll.', False,
     'Sara berättar att Antidoping Sverige kan testa alla som är medlemmar i en förening inom RF, både på tävling och på träning.', 'RFに{加盟|かめい}するクラブの{会員|かいいん}なら、{誰|だれ}でも{検査|けんさ}を{受|う}ける{可能性|かのうせい}があります。'),
  tf('q5', 'inference', 'Erik tycker att supportrarna gör något bra när de klappar för bortalaget.', True,
     '– Det är också fair play, säger Erik.', 'エリックは、{相手|あいて}チームのいいゴールに{拍手|はくしゅ}するのもフェアプレーだと{考|かんが}えています。')])
conv = ('Ni pratar om fair play, fusk och värderingar i idrotten.',
 ['Vad betyder fair play för dig? Ge ett exempel.', 'Är du en god eller en dålig förlorare? Berätta.',
  'Vad tycker du ska hända med en idrottare som har åkt fast för doping?', 'Hur kan en klubb arbeta för att alla barn ska känna sig välkomna?'])
v3(220, 'idrottens-etik-och-fair-play', 'Idrottens etik och fair play', 'スポーツの{倫理|りんり}とフェアプレー',
   'Lär dig prata om rätt och fel i idrotten: att visa respekt för motståndaren, varför fusk och doping förstör tävlingar och hur föreningar arbetar för att alla ska få vara med.',
   'スポーツにおける{正|ただ}しいこととまちがったことについて{話|はな}せるようになります。{相手|あいて}を{尊重|そんちょう}すること、ずるやドーピングがなぜ{大会|たいかい}をだめにするのか、クラブが{誰|だれ}でも{参加|さんか}できるようにどう{取|と}り{組|く}んでいるかを{学|まな}びます。',
   'B1', reading, conv, tags=['sport', 'etik', 'samhälle'])
