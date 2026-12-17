import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from gk import *
# Etapp 6: "premiss", "slutledning", "övertygande", "filosofi" och "bibliotek" lärs ut först senare på vägen.
# Ord 9 får inte använda ord 10 (personangrepp) i sina texter.
fix('s.klassificera.1', examples=[
    {'sv': 'Aristoteles klassificerade djuren i olika grupper.', 'ja': 'アリストテレスは{動物|どうぶつ}をさまざまなグループに{分類|ぶんるい}しました。'},
    {'sv': 'Butiken klassificerar böckerna efter ämne.', 'ja': 'その{店|みせ}は{本|ほん}をテーマ{別|べつ}に{分類|ぶんるい}しています。'}])
fix('s.bärande.1', examples=[
    {'sv': 'Det bärande argumentet i artikeln är att barnen behöver en större skola.', 'ja': 'その{記事|きじ}の{中心|ちゅうしん}となる{論拠|ろんきょ}は、{子|こ}どもたちにはもっと{大|おお}きな{学校|がっこう}が{必要|ひつよう}だということです。'},
    {'sv': 'Den bärande tanken i boken är att alla kan förändra sig.', 'ja': 'その{本|ほん}の{中心|ちゅうしん}となる{考|かんが}えは、{誰|だれ}でも{変|か}われるということです。'}])
fix('s.deduktion.1', defSv='Ett sätt att dra en slutsats, där slutsatsen måste vara sann om det man bygger på är sant, till exempel från något som gäller alla till ett enskilt fall.',
    defJa='{結論|けつろん}を{導|みちび}く{方法|ほうほう}の{一|ひと}つで、もとになることが{正|ただ}しければ{結論|けつろん}も{必|かなら}ず{正|ただ}しくなるもの。たとえば、すべてに{当|あ}てはまることから{一|ひと}つの{場合|ばあい}を{導|みちび}く。',
    explanation={'sv': 'Vid deduktion går man ofta från det allmänna till det särskilda: Alla fåglar har vingar. En höna är en fågel. Alltså har hönan vingar. Om de två första meningarna är sanna kan slutsatsen inte vara falsk.',
                 'ja': '{演繹|えんえき}では、たいてい{一般的|いっぱんてき}なことから{個別|こべつ}のことへ{進|すす}みます。「すべての{鳥|とり}には{翼|つばさ}がある。ニワトリは{鳥|とり}だ。だからニワトリには{翼|つばさ}がある。」{最初|さいしょ}の{二|ふた}つの{文|ぶん}が{正|ただ}しければ、{結論|けつろん}が{間違|まちが}っていることはありえません。'})
fix('s.induktion.1', defSv='Ett sätt att dra en slutsats där man går från många enskilda fall till en allmän regel.',
    defJa='{多|おお}くの{個別|こべつ}の{例|れい}から{一般的|いっぱんてき}な{規則|きそく}を{導|みちび}く、{結論|けつろん}の{出|だ}し{方|かた}。')
fix('s.argumentationsfel.1', defSv='Ett fel i ett argument som gör att det låter bra fast det inte håller.',
    defJa='{論拠|ろんきょ}の{中|なか}の{誤|あやま}りで、{実際|じっさい}には{成|な}り{立|た}たないのに、もっともらしく{聞|き}こえるもの。',
    examples=[{'sv': 'Att ge sig på personen i stället för argumentet är ett vanligt argumentationsfel.', 'ja': '{論拠|ろんきょ}ではなく{人|ひと}を{攻撃|こうげき}するのは、よくある{論証|ろんしょう}の{誤|あやま}りです。'},
              {'sv': 'Läraren visade hur man känner igen vanliga argumentationsfel.', 'ja': '{先生|せんせい}は、よくある{論証|ろんしょう}の{誤|あやま}りの{見分|みわ}け{方|かた}を{教|おし}えました。'}],
    explanation={'sv': 'Ett argumentationsfel kan vara svårt att upptäcka, eftersom argumentet ofta låter bra. Ett vanligt argumentationsfel är att man ger sig på personen i stället för det hen säger. Det är bra att känna till sådana fel, både när man själv argumenterar och när man lyssnar på andra.',
                 'ja': '{論証|ろんしょう}の{誤|あやま}りは、{議論|ぎろん}がもっともらしく{聞|き}こえることが{多|おお}いので、{見|み}つけにくいことがあります。よくある{誤|あやま}りは、{相手|あいて}の{言|い}っていることではなく、{相手|あいて}その{人|ひと}を{攻撃|こうげき}することです。{自分|じぶん}が{議論|ぎろん}するときにも、{他|ほか}の{人|ひと}の{話|はなし}を{聞|き}くときにも、こうした{誤|あやま}りを{知|し}っておくと{役|やく}に{立|た}ちます。'})
fix('s.personangrepp.1', explanation={'sv': 'Ett personangrepp är när man går emot själva personen i stället för att diskutera saken. Man säger till exempel ”Du är dum” i stället för ”Du lämnade texten för sent”. Personangrepp gör ofta ett bråk värre, och de hjälper inte diskussionen. Man säger att någon går till personangrepp.',
    'ja': '{人身攻撃|じんしんこうげき}とは、{問題|もんだい}そのものを{話|はな}し{合|あ}うのではなく、{相手|あいて}の{人|ひと}を{攻撃|こうげき}することです。たとえば「{文章|ぶんしょう}を{出|だ}すのが{遅|おそ}かった」と{言|い}う{代|か}わりに「あなたはばかだ」と{言|い}います。{人身攻撃|じんしんこうげき}はけんかをひどくすることが{多|おお}く、{話|はな}し{合|あ}いの{役|やく}に{立|た}ちません。「gå till personangrepp（{人身攻撃|じんしんこうげき}に{出|で}る）」と{言|い}います。'})

fix('s.personangrepp.1', defSv='När man riktar kritik mot en person och vem hen är, i stället för det hen har gjort eller sagt.')
reading = ('Begrepp, definitioner och slutsatser', [
 'Ord som ”stol” och ”rättvisa” betecknar begrepp. Ett begrepp är en idé om vad en grupp av saker har gemensamt. När vi definierar ett begrepp letar vi efter dess särdrag, alltså de egenskaper som alla saker i gruppen har, men som andra saker inte har.',
 'Konkreta begrepp som ”stol” är lätta att klassificera. Abstrakta begrepp som ”rättvisa” är svårare. Att ha tre sidor är ett nödvändigt villkor för en triangel. Men det räcker inte ensamt, för sidorna måste också vara raka och sitta ihop.',
 'Med begrepp kan vi dra slutsatser. Vid deduktion går man från det allmänna till det enskilda: Alla fåglar har vingar. En höna är en fågel. Alltså har hönan vingar. Om de två första meningarna är sanna, är slutsatsen också sann. Vid induktion går man från många enskilda fall till en allmän regel: Solen har gått upp varje morgon, alltså går den upp i morgon också. En sådan slutsats kan vara rimlig, men den är aldrig helt säker.',
 'I en diskussion är det bärande argumentet det som resten bygger på. Om det är fel, faller ofta hela resonemanget. Ett argumentationsfel är ett argument som låter bra men inte håller.',
 'Ett vanligt argumentationsfel är personangrepp. Då ger man sig på personen i stället för det personen säger. Sara säger att staden behöver fler bussar. Kenji svarar: ”Du kan ju inte ens köra bil.” Svaret säger ingenting om bussarna.'],
 [ch('q1', 'detail', 'Vad är ett särdrag, enligt texten?', ['En egenskap som alla saker i gruppen har, men inte andra saker', 'Ett ord som betecknar en sak', 'Ett fel i ett argument', 'En regel som gäller alla fall'],
     'När vi definierar ett begrepp letar vi efter dess särdrag, alltså de egenskaper som alla saker i gruppen har, men som andra saker inte har.',
     '{特徴|とくちょう}（särdrag）とは、そのグループのすべてのものが{持|も}っていて、{他|ほか}のものは{持|も}っていない{性質|せいしつ}です。'),
  ch('q2', 'usage', 'Vilket ord passar? ”Alla fåglar har vingar. En höna är en fågel. Alltså har hönan vingar.” Det är ett exempel på …', ['deduktion', 'induktion', 'personangrepp', 'särdrag'],
     'Vid deduktion går man från det allmänna till det enskilda: Alla fåglar har vingar.',
     '{一般的|いっぱんてき}なことから{個別|こべつ}のことへ{進|すす}む{推論|すいろん}は「deduktion（{演繹|えんえき}）」です。'),
  tf('q3', 'detail', 'En slutsats som man drar genom induktion är alltid säker.', False,
     'En sådan slutsats kan vara rimlig, men den är aldrig helt säker.', '{帰納|きのう}による{結論|けつろん}はもっともらしいことはあっても、{決|けっ}して{完全|かんぜん}に{確|たし}かではありません。'),
  tf('q4', 'inference', 'Kenjis svar till Sara är ett argumentationsfel.', True,
     'Då ger man sig på personen i stället för det personen säger.', 'ケンジはバスについては{何|なに}も{言|い}わず、サラ{本人|ほんにん}を{攻撃|こうげき}しているので、{人身攻撃|じんしんこうげき}という{論証|ろんしょう}の{誤|あやま}りです。'),
  ch('q5', 'inference', 'Varför räcker det inte att ha tre sidor för att vara en triangel?', ['Sidorna måste också vara raka och sitta ihop', 'En triangel har fyra sidor', 'Triangeln är ett abstrakt begrepp', 'Det är ett personangrepp'],
     'Men det räcker inte ensamt, för sidorna måste också vara raka och sitta ihop.', '{辺|へん}が{三|みっ}つあるだけでは{足|た}りず、{辺|へん}がまっすぐでつながっていなければなりません。')])
conv = ('Ni försöker tillsammans definiera några vanliga ord och pröva några argument.',
 ['Försök definiera ordet ”vän”. Vilka särdrag behövs?', 'Är det lättare att definiera konkreta eller abstrakta begrepp? Varför?',
  'Ge ett exempel på en slutsats som du har dragit genom induktion.', 'Har du hört ett personangrepp i en diskussion? Vad hände?'])
gk(132, 'begrepp-definitioner-och-slutsatser', 'Begrepp, definitioner och slutsatser', '{概念|がいねん}・{定義|ていぎ}・{結論|けつろん}',
   'Lär dig vad ett begrepp är och hur man definierar det, hur man drar slutsatser genom deduktion och induktion och hur man känner igen ett vanligt argumentationsfel.',
   '{概念|がいねん}とは{何|なに}か、それをどう{定義|ていぎ}するか、{演繹|えんえき}と{帰納|きのう}でどのように{結論|けつろん}を{導|みちび}くか、そしてよくある{論証|ろんしょう}の{誤|あやま}りをどう{見分|みわ}けるかを{学|まな}びます。',
   'B2', reading, conv, tags=['filosofi', 'logik', 'argumentation'])
