import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fo import *

fix('s.styrdokument.1', examples=[{'sv': 'Lärarna måste känna till skolans styrdokument.', 'ja': '{教員|きょういん}は{学校|がっこう}の{基本文書|きほんぶんしょ}を{知|し}っていなければなりません。'},
    {'sv': 'Kommunen har flera styrdokument för hur vården av äldre ska fungera.', 'ja': 'その{市|し}には、{高齢者|こうれいしゃ}のケアをどう{行|おこな}うかを{定|さだ}めた{基本文書|きほんぶんしょ}がいくつかあります。'}])
fix('s.Skolinspektionen.1', examples=[{'sv': 'Föräldrarna anmälde skolan till Skolinspektionen.', 'ja': '{保護者|ほごしゃ}たちは、{学校|がっこう}を{学校監督庁|がっこうかんとくちょう}に{通報|つうほう}しました。'},
    {'sv': 'Skolinspektionen granskade skolan och krävde att den skulle ge eleverna mer stöd.', 'ja': '{学校監督庁|がっこうかんとくちょう}はその{学校|がっこう}を{調査|ちょうさ}し、{生徒|せいと}への{支援|しえん}を{増|ふ}やすよう{求|もと}めました。'}])
fix('s.kränkande-behandling.1', defSv='När någon gör eller säger något som får en annan person att känna sig mindre värd, till exempel att retas, frysa ut eller slå.',
    defJa='{相手|あいて}が{自分|じぶん}には{価値|かち}がないと{感|かん}じるようなことをしたり{言|い}ったりすること。たとえば、からかう、{仲間|なかま}はずれにする、たたくなど。')

reading = ('Texterna som styr skolan', [
 'Den svenska skolan styrs av många texter. Ett samlat ord för dem är styrdokument. Det viktigaste är skollagen, som riksdagen beslutar. Sedan kommer läroplanerna, som regeringen beslutar, och till sist texterna för varje ämne.',
 'I grundskolan har varje ämne en kursplan. Den har tre delar: ämnets syfte, det centrala innehållet och betygskriterierna. Det centrala innehållet är en lista över det som eleverna ska arbeta med, till exempel vissa sorters texter i svenska. Läraren bestämmer själv i vilken ordning och på vilket sätt det ska tas upp. På gymnasiet heter samma sorts text ämnesplan.',
 'Vem ser till att skolan följer reglerna? Först huvudmannen, alltså den som driver skolan. För de flesta skolor är det kommunen, men en friskola kan ha ett företag eller en förening som huvudman. Två statliga myndigheter har också viktiga uppgifter. Skolverket skriver kursplanerna och hjälper skolorna. Skolinspektionen granskar skolorna och kan kräva att en skola rättar till fel.',
 'Styrdokumenten handlar inte bara om kunskaper. Enligt skollagen måste skolan arbeta mot mobbning och all annan kränkande behandling. Kränkande behandling behöver inte hända många gånger, som vid mobbning. Det räcker att en elev blir illa behandlad en gång. Då måste skolan snabbt ta reda på vad som har hänt.',
 'Varje skola ska också ha ordningsregler, till exempel om mobiler och om att komma i tid. Reglerna ska inte bara skrivas av vuxna. Eleverna ska få vara med och ta fram dem.',
 ], [
 ch('q1', 'detail', 'Vilka tre delar har en kursplan?', ['Syfte, centralt innehåll och betygskriterier', 'Skollag, läroplan och ämnesplan', 'Lektioner, prov och läxor', 'Mål, regler och planer mot mobbning'],
    'Den har tre delar: ämnets syfte, det centrala innehållet och betygskriterierna.',
    '{教科|きょうか}の{目的|もくてき}、{中心|ちゅうしん}となる{学習内容|がくしゅうないよう}、{成績|せいせき}の{基準|きじゅん}の{三|みっ}つです。'),
 tf('q2', 'detail', 'Det är Skolverket som granskar skolorna och kräver att de rättar till fel.', False,
    'Skolinspektionen granskar skolorna och kan kräva att en skola rättar till fel.',
    '{学校|がっこう}を{調査|ちょうさ}するのは{学校庁|がっこうちょう}ではなく、{学校監督庁|がっこうかんとくちょう}です。'),
 ch('q3', 'usage', 'Vilket ord använder man om ämnets text på gymnasiet?', ['Ämnesplan', 'Kursplan', 'Läroplan', 'Ordningsregel'],
    'På gymnasiet heter samma sorts text ämnesplan.',
    '{高校|こうこう}では「ämnesplan」と{言|い}います。'),
 tf('q4', 'inference', 'En skola måste göra något även om en elev bara har blivit illa behandlad en gång.', True,
    'Det räcker att en elev blir illa behandlad en gång.',
    '{一度|いちど}だけでも「kränkande behandling」にあたるので、{学校|がっこう}はすぐに{調|しら}べなければなりません。'),
 ch('q5', 'usage', 'Vem är huvudman för de flesta skolor?', ['Kommunen', 'Skolverket', 'Regeringen', 'Rektorn'],
    'För de flesta skolor är det kommunen, men en friskola kan ha ett företag eller en förening som huvudman.',
    'ほとんどの{学校|がっこう}の{設置者|せっちしゃ}は{市町村|しちょうそん}です。'),
 ])
conv = ('Ni pratar om regler och styrning i skolan.', ['Vilka ordningsregler fanns det i din skola?', 'Vem bestämmer vad eleverna ska lära sig i Japan?', 'Hur arbetade din skola mot mobbning?', 'Vad borde eleverna få bestämma om i skolan?'])
fo(159, 'styrdokument-och-regler-i-skolan', 'Skolans styrdokument', '{学校|がっこう}を{方向|ほうこう}づける{文書|ぶんしょ}',
   'Du lär dig vilka texter som styr den svenska skolan, vem som ansvarar för att reglerna följs och hur skolan ska skydda eleverna och låta dem vara med och bestämma om reglerna.',
   'スウェーデンの{学校|がっこう}を{方向|ほうこう}づける{文書|ぶんしょ}、{規則|きそく}が{守|まも}られるように{責任|せきにん}を{持|も}つのは{誰|だれ}か、そして{学校|がっこう}がどのように{生徒|せいと}を{守|まも}り、{規則|きそく}づくりに{参加|さんか}させるかがわかるようになります。',
   'B2', reading, conv, tags=['skola', 'utbildning', 'samhälle'], factSources=[
   ('Skollagen beslutas av riksdagen och läroplanerna av regeringen; grundskolans kursplaner har syfte, centralt innehåll och betygskriterier, och gymnasiet har ämnesplaner.', 'Skolverket (skolverket.se)', 'årligen'),
   ('Skolinspektionen granskar skolor och kan förelägga huvudmän att rätta till brister; huvudmannen ska vidta åtgärder mot kränkande behandling, och ordningsregler ska utarbetas under medverkan av eleverna.', 'Skollagen (2010:800) 5 kap. 5 §, 6 kap., 26 kap.', 'årligen')])
