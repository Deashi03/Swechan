import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from vd import *
fix('s.lindrig.1', explanation={
    'sv': 'Lindrig betyder att något inte är så starkt eller så allvarligt. Man använder ordet mest om smärta, sjukdomar och skador, till exempel lindrig smärta eller en lindrig förkylning. Om smärtan är stark säger man i stället svår. Ordet är vanligt när läkare och sjuksköterskor pratar.',
    'ja': '「lindrig」は、それほど{強|つよ}くない、{深刻|しんこく}ではないという{意味|いみ}です。「{軽|かる}い{痛|いた}み」「{軽|かる}い{風邪|かぜ}」のように、{痛|いた}み・{病気|びょうき}・けがについておもに{使|つか}います。{痛|いた}みが{強|つよ}いときは、かわりに「svår（ひどい）」と{言|い}います。{医者|いしゃ}や{看護師|かんごし}がよく{使|つか}う{言葉|ことば}です。'})
reading = ('Anders hos läkaren', [
 'Anders har haft ont i ryggen i tre veckor. Till slut ringer han vårdcentralen och får en tid hos en läkare. Läkaren heter Sofia, och hon vill veta exakt hur det känns.',
 '– Var gör det ont? frågar hon. – Längst ner i ryggen, säger Anders. Det är en molande värk som finns där hela dagen. Den är inte så stark, men den går aldrig över.',
 '– Blir smärtan någon gång stickande? frågar Sofia. – Ja, när jag böjer mig fram. Då känns det som små stick. Och på morgonen värker det mer än på kvällen.',
 'Sofia trycker försiktigt på hans rygg. – Är det ömt här? – Ja, mycket! säger Anders. Han berättar också att han ofta får kramp i benen på natten. Ibland har han en brännande känsla i halsen efter maten, men det är nog något annat.',
 'Sofia tror att det är ett lindrigt problem med musklerna. Hon ger honom några övningar som han ska göra varje dag. – Rör dig mycket, säger hon. Om det fortfarande gör ont om en månad ska du komma tillbaka.'],
 [ch('q1', 'detail', 'Hur länge har Anders haft ont i ryggen?', ['Tre veckor', 'Tre dagar', 'Ett år', 'En natt'],
     'Anders har haft ont i ryggen i tre veckor.', 'アンデシュは3{週間|しゅうかん}、{背中|せなか}が{痛|いた}んでいます。'),
  ch('q2', 'usage', 'Anders har en ”molande” värk. Hur känns den?', ['Den är inte så stark, men den går inte över', 'Den är kort och skarp', 'Den känns het som eld', 'Den kommer bara på natten'],
     'Den är inte så stark, men den går aldrig över.', '「molande」は、{強|つよ}くはないけれど、ずっと{続|つづ}く{鈍|にぶ}い{痛|いた}みです。'),
  tf('q3', 'detail', 'Smärtan blir stickande när Anders böjer sig fram.', True,
     'Då känns det som små stick.', '{前|まえ}かがみになると、{小|ちい}さく{刺|さ}されるような{痛|いた}みを{感|かん}じます。'),
  tf('q4', 'detail', 'Anders får ofta kramp i armarna.', False,
     'Han berättar också att han ofta får kramp i benen på natten.', 'アンデシュがよくけいれんを{起|お}こすのは、{夜|よる}の{脚|あし}です。'),
  ch('q5', 'inference', 'Vad tror läkaren om Anders rygg?', ['Att problemet inte är så allvarligt', 'Att han måste stanna på sjukhuset', 'Att han måste sluta jobba', 'Att det är något med halsen'],
     'Sofia tror att det är ett lindrigt problem med musklerna.', 'ソフィアは、{筋肉|きんにく}の{軽|かる}い{問題|もんだい}だと{考|かんが}えています。')])
conv = ('Ni pratar om att beskriva smärta för en läkare.',
 ['Hur beskriver du smärta på japanska? Vilka ord använder du?', 'Vad är skillnaden mellan stickande och molande smärta?',
  'Vad gör du när du får kramp?', 'Är det svårt att förklara för en läkare hur det gör ont på ett annat språk?'])
vd(173, 'beratta-for-lakaren-hur-det-gor-ont', 'Berätta för läkaren hur det gör ont', '{医者|いしゃ}に{痛|いた}み{方|かた}を{伝|つた}える',
   'Lär dig beskriva var och hur det gör ont, så att en läkare förstår om smärtan är skarp, het eller håller på länge.',
   'どこがどのように{痛|いた}いのかを、{鋭|するど}い{痛|いた}みか、{焼|や}けるような{痛|いた}みか、{長|なが}く{続|つづ}く{痛|いた}みかが{医者|いしゃ}に{伝|つた}わるように{説明|せつめい}できるようになります。',
   'B1', reading, conv, tags=['hälsa', 'smärta', 'vård'])
