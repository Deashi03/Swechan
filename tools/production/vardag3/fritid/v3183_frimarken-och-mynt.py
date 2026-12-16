import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v3 import *
fix('s.prova.2', examples=[{'sv': 'Alla på scenen provar sina kostymer inför föreställningen.', 'ja': '{舞台|ぶたい}に{立|た}つ{全員|ぜんいん}が、{公演|こうえん}に{向|む}けて{衣装|いしょう}を{試着|しちゃく}します。'},
 {'sv': 'Får jag prova de här byxorna?', 'ja': 'このズボンを{試着|しちゃく}してもいいですか。'}])

reading = ('Morfars frimärken', [
 'Johan samlar på frimärken. Det började när han var tio år och fick ett frimärksalbum av sin morfar Nils. I albumet satt frimärken från hela världen, och Johan ville genast ha fler.',
 'Morfar visade hur en samlare arbetar. Man tar aldrig i frimärkena med fingrarna utan använder en pincett. Med en lupp ser man om tandningen är hel och om poststämpeln går att läsa. Ett stämplat frimärke har suttit på ett brev. Ett frimärke som aldrig har använts är ofta värt mer.',
 'Johan tycker bäst om serier, där flera frimärken hör ihop. Hans favorit är en serie med svenska fåglar: varje frimärke har ett eget motiv och en egen valör. När det kommer nya frimärken köper han också ett förstadagsbrev.',
 'De första frimärkena i Sverige gavs ut den 1 juli 1855. Världens första frimärke kom redan 1840 i Storbritannien. Så gamla frimärken har Johan inte, men han drömmer om dem.',
 'Morfar samlade också på mynt och sedlar. I en låda ligger gamla mynt som man präglade för över hundra år sedan och ett minnesmynt i silver. Morfar arbetade på posten i många år, och hans gamla jacka från jobbet hänger kvar i garderoben. Johan har provat den, men den är för stor. – Samlingen är din nu, sa morfar förra året. Varje söndag sitter Johan med albumet och lådan och sorterar.',
 ], [
 ch('q1', 'detail', 'Hur började Johan samla på frimärken?', ['Han fick ett frimärksalbum av sin morfar', 'Han hittade ett gammalt brev', 'Han köpte ett minnesmynt', 'Han gick en kurs'],
    'Det började när han var tio år och fick ett frimärksalbum av sin morfar Nils.', '{祖父|そふ}から{切手|きって}アルバムをもらったのが{始|はじ}まりでした。'),
 ch('q2', 'usage', 'Vad är ett stämplat frimärke?', ['Ett frimärke som har suttit på ett brev', 'Ett frimärke som aldrig har använts', 'Ett frimärke utan tandning', 'Ett frimärke med hög valör'],
    'Ett stämplat frimärke har suttit på ett brev.', '{消印|けしいん}のある{切手|きって}は、{手紙|てがみ}に{貼|は}られて{使|つか}われたものです。'),
 ch('q3', 'detail', 'Vad har varje frimärke i Johans favoritserie?', ['Ett eget motiv och en egen valör', 'Samma motiv och samma valör', 'En poststämpel från Kiruna', 'En bild av morfar'],
    'Varje frimärke har ett eget motiv och en egen valör.', 'シリーズの{切手|きって}はそれぞれ{図柄|ずがら}と{額面|がくめん}が{違|ちが}います。'),
 tf('q4', 'detail', 'De första svenska frimärkena gavs ut år 1840.', False,
    'De första frimärkena i Sverige gavs ut den 1 juli 1855.', 'スウェーデンの{最初|さいしょ}の{切手|きって}は1855{年|ねん}7{月|がつ}1{日|ついたち}に{発行|はっこう}されました。1840{年|ねん}はイギリスの{世界|せかい}{最初|さいしょ}の{切手|きって}の{年|とし}です。'),
 tf('q5', 'inference', 'Johan har fått morfars samling av mynt och sedlar.', True,
    'Morfar arbetade på posten i många år, och hans gamla jacka från jobbet hänger kvar i garderoben. Johan har provat den, men den är för stor. – Samlingen är din nu, sa morfar förra året.', '{祖父|そふ}は{去年|きょねん}「コレクションはもうお{前|まえ}のものだ」と{言|い}いました。'),
 ])
conv = ('Ni pratar om att samla på frimärken och mynt.',
 ['Har du eller någon i din familj samlat på frimärken eller mynt?', 'Vilka motiv tycker du passar på ett frimärke från Japan eller Sverige?', 'Varför tror du att färre människor samlar på frimärken i dag?', 'Vad skulle du själv vilja samla på?'])
v3(183, 'frimarken-och-mynt', 'Frimärken och mynt', '{切手|きって}と{硬貨|こうか}',
   'Du lär dig att tala om frimärken och mynt som hobby: hur en samlare hanterar och granskar sina frimärken, vad som skiljer ett stämplat frimärke från ett oanvänt och hur man beskriver serier, motiv och valörer.',
   '{趣味|しゅみ}としての{切手|きって}や{硬貨|こうか}について{話|はな}せるようになります。{収集家|しゅうしゅうか}が{切手|きって}をどう{扱|あつか}い、どこを{確|たし}かめるのか、{消印|けしいん}のある{切手|きって}と{未使用|みしよう}の{切手|きって}の{違|ちが}い、シリーズ・{図柄|ずがら}・{額面|がくめん}の{言|い}い{方|かた}を{学|まな}びます。',
   'B1', reading, conv, factSources=[('De första svenska frimärkena gavs ut den 1 juli 1855.', 'PostNord, Postmuseum (postmuseum.se)', 'aldrig'), ('Världens första frimärke gavs ut 1840 i Storbritannien.', 'Postmuseum (postmuseum.se)', 'aldrig')], tags=['hobby', 'samlande', 'frimärken'])
