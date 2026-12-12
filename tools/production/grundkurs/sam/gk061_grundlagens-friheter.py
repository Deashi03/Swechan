import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from gk import *
fix('s.mötesfrihet.1', explanation={
    'sv': 'Mötesfrihet betyder att människor får träffas i grupp för att berätta något, diskutera eller visa vad de tycker. Det är en av de grundläggande friheterna i Sveriges grundlag. För stora möten på en offentlig plats behöver man ofta lov från polisen.',
    'ja': '「mötesfrihet」は、{情報|じょうほう}を{伝|つた}えたり、{話|はな}し{合|あ}ったり、{意見|いけん}を{示|しめ}したりするために、{人|ひと}が{集|あつ}まってよいという{権利|けんり}です。スウェーデンの{基本法|きほんほう}にある{基本的|きほんてき}な{自由|じゆう}の{一|ひと}つです。{公共|こうきょう}の{場所|ばしょ}で{大|おお}きな{集会|しゅうかい}を{開|ひら}くときは、たいてい{警察|けいさつ}の{許可|きょか}が{必要|ひつよう}です。'})
fix('s.demonstrationsfrihet.1', examples=[
    {'sv': 'Demonstrationsfriheten gör att man får protestera på gatan.', 'ja': 'デモの{自由|じゆう}があるので、{通|とお}りで{抗議|こうぎ}することができます。'},
    {'sv': 'Regimen tog bort demonstrationsfriheten.', 'ja': '{政権|せいけん}はデモの{自由|じゆう}をなくしました。'}])
fix('s.föreningsfrihet.1', defSv='Rätten att bilda och vara med i föreningar, till exempel partier, och att låta bli.',
    examples=[{'sv': 'Tack vare föreningsfriheten får man bilda ett nytt parti.', 'ja': '{結社|けっしゃ}の{自由|じゆう}のおかげで、{新|あたら}しい{政党|せいとう}を{作|つく}ることができます。'},
              {'sv': 'Föreningsfriheten betyder också att ingen måste vara med i ett parti.', 'ja': '{結社|けっしゃ}の{自由|じゆう}とは、だれも{政党|せいとう}に{入|はい}らなくてもよいということでもあります。'}],
    explanation={'sv': 'Föreningsfrihet betyder att man får gå samman med andra i en förening eller ett parti. Det innebär också att ingen kan bestämma att man måste vara med i en förening. I diktaturer får föreningar som regimen inte kontrollerar ofta inte finnas.',
                 'ja': '「föreningsfrihet」は、{団体|だんたい}や{政党|せいとう}でほかの{人|ひと}と{集|あつ}まってよいという{権利|けんり}です。また、{誰|だれ}にも{団体|だんたい}への{加入|かにゅう}を{強制|きょうせい}されないという{意味|いみ}もあります。{独裁国家|どくさいこっか}では、{政権|せいけん}が{管理|かんり}していない{団体|だんたい}は{存在|そんざい}を{許|ゆる}されないことがよくあります。'})
fix('s.olaglig.1', defSv='Som man inte får göra enligt lag.', defJa='{法律|ほうりつ}によって、してはいけないとされている。')
fix('s.likhet-inför-lagen.1', explanation={
    'sv': 'Likhet inför lagen betyder att alla ska behandlas lika av domstolar och myndigheter, oavsett om de är rika eller fattiga, kända eller okända. Det står i Sveriges grundlag att domstolar och myndigheter ska behandla alla lika och inte hjälpa någon sida.',
    'ja': '「likhet inför lagen」は、お{金持|かねも}ちでも{貧|まず}しくても、{有名|ゆうめい}でもそうでなくても、{裁判所|さいばんしょ}や{役所|やくしょ}からすべての{人|ひと}が{平等|びょうどう}に{扱|あつか}われるべきだということです。スウェーデンの{基本法|きほんほう}には、{裁判所|さいばんしょ}と{役所|やくしょ}はすべての{人|ひと}を{平等|びょうどう}に{扱|あつか}い、どちらの{側|がわ}にも{立|た}ってはいけないと{書|か}かれています。'})

reading = ('Friheter som grundlagen skyddar', [
 'I Sveriges grundlag står det vilka friheter alla har. Förutom yttrandefrihet finns det till exempel mötesfrihet. Den betyder att människor får träffas i grupp för att diskutera frågor om samhället.',
 'Demonstrationsfrihet betyder att man får samlas på en gata eller ett torg för att visa vad man tycker. En demonstration kan till exempel handla om klimatet eller om skolan. Föreningsfrihet betyder att man får bilda en förening eller ett parti, men också att ingen måste vara med i en förening.',
 'Religionsfrihet betyder att alla får tro på vad de vill, eller inte tro alls. Staten får inte bestämma vilken religion man ska ha.',
 'Kan staten inskränka friheterna? Riksdagen får inskränka vissa friheter genom lag, till exempel mötesfriheten, men bara av särskilda skäl, till exempel för att skydda andra människor. Det är till exempel olagligt att använda våld på en demonstration. Religionsfriheten får däremot ingen lag inskränka.',
 'En annan viktig idé i grundlagen är likhet inför lagen. Domstolar och myndigheter ska behandla alla lika, oavsett om man är rik eller fattig. Ett jämlikt samhälle ger också alla barn samma chans. Därför har alla barn skolplikt: de måste gå i skolan i tio år.'],
 [ch('q1', 'detail', 'Vad betyder föreningsfrihet, enligt texten?', ['Att man får bilda en förening och att ingen måste vara med i en', 'Att alla måste vara med i ett parti', 'Att man får tro på vad man vill', 'Att man får samlas på ett torg'],
     'Föreningsfrihet betyder att man får bilda en förening eller ett parti, men också att ingen måste vara med i en förening.', '{結社|けっしゃ}の{自由|じゆう}とは、{団体|だんたい}や{政党|せいとう}を{作|つく}ってよいこと、そしてだれも{団体|だんたい}に{入|はい}らなくてもよいことです。'),
  tf('q2', 'detail', 'Riksdagen får inskränka religionsfriheten genom lag.', False,
     'Religionsfriheten får däremot ingen lag inskränka.', '{信教|しんきょう}の{自由|じゆう}は、どんな{法律|ほうりつ}でも{制限|せいげん}できません。'),
  ch('q3', 'usage', 'Vilket ord passar? ”Det är … att använda våld på en demonstration.”', ['olagligt', 'jämlikt', 'fritt', 'grundläggande'],
     'Det är till exempel olagligt att använda våld på en demonstration.', '{法律|ほうりつ}でしてはいけないことは「olaglig（{違法|いほう}な）」と{言|い}います。'),
  ch('q4', 'inference', 'Vilken frihet använder en grupp som samlas på ett torg för att protestera?', ['Demonstrationsfrihet', 'Religionsfrihet', 'Skolplikt', 'Tryckfrihet'],
     'Demonstrationsfrihet betyder att man får samlas på en gata eller ett torg för att visa vad man tycker.', '{通|とお}りや{広場|ひろば}に{集|あつ}まって{意見|いけん}を{示|しめ}す{権利|けんり}は、デモの{自由|じゆう}です。'),
  tf('q5', 'inference', 'En rik person ska få bättre hjälp av domstolen än en fattig.', False,
     'Domstolar och myndigheter ska behandla alla lika, oavsett om man är rik eller fattig.', '{裁判所|さいばんしょ}と{役所|やくしょ}は、お{金持|かねも}ちでも{貧|まず}しくても、すべての{人|ひと}を{平等|びょうどう}に{扱|あつか}わなければなりません。')])
conv = ('Ni pratar om de friheter som grundlagen skyddar.',
 ['Har du varit med i en demonstration? Vad handlade den om?', 'Vilka föreningar är du med i, eller skulle vilja vara med i?',
  'Varför får staten inte bestämma vilken religion man ska ha?', 'När kan det vara rätt att inskränka en frihet, tycker du?'])
gk(61, 'grundlagens-friheter', 'Grundlagens friheter', '{基本法|きほんほう}が{守|まも}る{自由|じゆう}',
   'Lär dig vilka friheter den svenska grundlagen skyddar, när de får inskränkas och vad likhet inför lagen betyder.',
   'スウェーデンの{基本法|きほんほう}がどんな{自由|じゆう}を{守|まも}っているか、それがどんなときに{制限|せいげん}できるか、そして{法|ほう}の{下|もと}の{平等|びょうどう}とは{何|なに}かを{学|まな}びます。',
   'B2', reading, conv, tags=['politik', 'demokrati', 'rättigheter'],
   factSources=[('Regeringsformen skyddar bland annat mötesfrihet, demonstrationsfrihet, föreningsfrihet och religionsfrihet.', 'Regeringsformen 2 kap. 1 § (riksdagen.se)', 'årligen'),
                ('Mötes-, demonstrations- och föreningsfriheten får begränsas genom lag av vissa skäl, men religionsfriheten får inte begränsas.', 'Regeringsformen 2 kap. 20–24 § (riksdagen.se)', 'årligen'),
                ('Domstolar och myndigheter ska beakta allas likhet inför lagen och iaktta saklighet och opartiskhet.', 'Regeringsformen 1 kap. 9 § (riksdagen.se)', 'årligen'),
                ('Skolplikten i Sverige är tioårig.', 'Skollagen (2010:800) 7 kap. (riksdagen.se)', 'årligen')])
