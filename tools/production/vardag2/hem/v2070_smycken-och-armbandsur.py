import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v2 import *

fix('s.ring.2', examples=[{'sv': 'Många svampar har en ring på foten.', 'ja': '{多|おお}くのきのこは{柄|え}につばがあります。'}])
fix('s.brosch.1', examples=[{'sv': 'Mormor har en gammal brosch på koftan.', 'ja': 'おばあちゃんはカーディガンに{古|ふる}いブローチをつけています。'},
    {'sv': 'Hon satte en brosch på jackan.', 'ja': '{彼女|かのじょ}はジャケットにブローチを{留|と}めました。'}],
    explanation={'sv': 'En brosch är ett smycke som man sätter fast på en kofta eller jacka. Förr var broscher mycket vanliga, och många har fått en av sin mormor.',
     'ja': '「brosch」はカーディガンやジャケットに{留|と}めるアクセサリーです。{昔|むかし}はとても{一般的|いっぱんてき}で、おばあちゃんから{受|う}け{継|つ}いだ{人|ひと}も{多|おお}いです。'})

reading = ('Farmors smyckeskrin', [
 'Mia hälsar på sin farmor på äldreboendet. Farmor tar fram ett gammalt smyckeskrin av trä och öppnar det.',
 '– Här har jag mina smycken, säger hon. Vill du titta?',
 'Längst upp ligger ett halsband med vita pärlor. – Är pärlorna äkta? frågar Mia. – Ja, de kommer från Japan, säger farmor. Jag fick dem av farfar.',
 'Under det finns ett tunt halsband av guld med ett litet hänge som ett hjärta, två armband och många par örhängen. Det finns också en stor brosch, som farmor alltid hade på koftan när hon gick i kyrkan.',
 'Längst ner ligger farfars gamla armbandsur. Det går inte längre, men farmor vill inte slänga det. – Han hade det varje dag i fyrtio år, säger hon.',
 'Till sist tar farmor av sig en ring och ger den till Mia. – Den här ska du ha när du blir stor, säger hon. Mia blir alldeles tyst och kramar henne.',
 ], [
  ch('q1', 'detail', 'Var har farmor sina smycken?', ['I ett smyckeskrin av trä', 'I en väska', 'I en låda i köket', 'På banken'],
     'Farmor tar fram ett gammalt smyckeskrin av trä och öppnar det.', 'おばあちゃんは{木|き}の{古|ふる}いアクセサリーケースを{出|だ}して{開|あ}けます。'),
  tf('q2', 'detail', 'Pärlorna är inte äkta.', False,
     '– Ja, de kommer från Japan, säger farmor.', '{真珠|しんじゅ}は{本物|ほんもの}で、{日本|にほん}のものです。'),
  ch('q3', 'usage', 'Var hänger hjärtat?', ['På ett halsband av guld', 'På ett armband', 'På koftan', 'På armbandsuret'],
     'Under det finns ett tunt halsband av guld med ett litet hänge som ett hjärta, två armband och många par örhängen.', '「hänge」はネックレスに{下|さ}げる{飾|かざ}りです。ハートは{金|きん}のネックレスについています。'),
  ch('q4', 'detail', 'Vad hade farmor på koftan i kyrkan?', ['En brosch', 'Ett armband', 'Örhängen', 'En ring'],
     'Det finns också en stor brosch, som farmor alltid hade på koftan när hon gick i kyrkan.', '{教会|きょうかい}に{行|い}くとき、おばあちゃんはいつもカーディガンにブローチをつけていました。'),
  tf('q5', 'inference', 'Armbandsuret är viktigt för farmor fast det inte fungerar.', True,
     'Det går inte längre, men farmor vill inte slänga det.', '{腕時計|うでどけい}はもう{動|うご}きませんが、おじいちゃんの{思|おも}い{出|で}なので、おばあちゃんは{捨|す}てたくありません。'),
 ])
conv = ('Ni pratar om smycken och klockor, och om saker som man har fått av någon i familjen.',
 ['Har du något smycke som du har varje dag?', 'Har du fått något smycke eller en klocka av någon i familjen?', 'Har man armbandsur i dag, eller räcker telefonen?', 'Vilka smycken är vanliga att ge i present i Japan?'])
v2(70, 'smycken-och-armbandsur', 'Smycken och armbandsur', 'アクセサリーと{腕時計|うでどけい}',
   'Lär dig säga vad olika smycken heter, berätta var man har dem och prata om smycken som har gått i arv i familjen.',
   'いろいろなアクセサリーの{名前|なまえ}を{言|い}い、どこにつけるかを{説明|せつめい}し、{家族|かぞく}で{受|う}け{継|つ}いだアクセサリーについて{話|はな}せるようになります。',
   'B1', reading, conv, tags=['kläder', 'smycken', 'familj'])
