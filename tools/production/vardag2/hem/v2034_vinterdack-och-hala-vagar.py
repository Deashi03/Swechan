import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v2 import *

fix('s.dubbdäck.1', explanation={'sv': 'Dubbdäck har små bitar av metall som sticker ut och tar tag i isen, så att bilen inte glider. De är vanliga i Sverige, särskilt i norr. Men de är dåliga för vägarna och gör luften sämre, så på vissa gator i Stockholm får man inte köra med dubbdäck. I Japan får man nästan aldrig använda sådana däck.',
 'ja': '「dubbdäck」には{小|ちい}さな{金属|きんぞく}が{突|つ}き{出|で}ていて{氷|こおり}をとらえるので、{車|くるま}が{滑|すべ}りません。スウェーデン、{特|とく}に{北部|ほくぶ}ではふつうです。しかし{道路|どうろ}を{傷|いた}め{空気|くうき}を{悪|わる}くするので、ストックホルムの{一部|いちぶ}の{通|とお}りではスパイクタイヤで{走|はし}ってはいけません。{日本|にほん}ではこのようなタイヤはほとんど{使|つか}えません。'})
fix('s.väglag.1', synonyms=[{'senseId': 's.plogad.1', 'relation': 'near'}], usageNote={'sv': 'Väglag säger hur hela vägen är att köra på. Hal och torr beskriver vägen på ett visst sätt: en hal väg ger dåligt väglag, och en torr väg ger oftast bra väglag.',
 'ja': '「väglag」は{道|みち}{全体|ぜんたい}が{走|はし}りやすいかどうかを{表|あらわ}します。「hal」（{滑|すべ}りやすい）や「torr」（{乾|かわ}いた）は、{道|みち}の{特定|とくてい}の{様子|ようす}を{表|あらわ}します。{滑|すべ}りやすい{道|みち}は{路面|ろめん}{状況|じょうきょう}が{悪|わる}く、{乾|かわ}いた{道|みち}はたいてい{良|よ}くなります。'})
fix('s.modd.1', synonyms=[{'senseId': 's.slask.1', 'relation': 'near'}], explanation={'sv': 'Modd är blöt snö och vatten som ligger på vägen, ofta när det är runt noll grader. Det liknar snö som håller på att smälta, men ordet används mest om vägar. Modd är farligt, för bilen kan glida, och det sprutar upp på vindrutan.',
 'ja': '「modd」は、0{度|ど}{前後|ぜんご}のときによく{道|みち}にたまる、{濡|ぬ}れた{雪|ゆき}と{水|みず}です。{解|と}けかけた{雪|ゆき}に{似|に}ていますが、おもに{道路|どうろ}について{使|つか}います。{車|くるま}が{滑|すべ}ったり、フロントガラスに{跳|は}ねかかったりするので{危険|きけん}です。'})

reading = ('Vintern kommer', [
 'Det är slutet av oktober. På radion säger de att det blir dåligt väglag i natt, med risk för halka.',
 'Erik har fortfarande sommardäck på bilen. Han ringer verkstaden och bokar ett däckbyte. – Vill du ha dubbdäck eller vanliga vinterdäck? frågar mannen. – Vanliga vinterdäck, säger Erik.',
 'På verkstaden kollar de också lufttrycket och mönsterdjupet. Ett av de gamla däcken är för slitet.',
 'Nästa morgon är vägarna hala. Det har regnat och sedan blivit kallt, så det blev blixthalka.',
 'En bil framför Erik glider lite åt sidan, men föraren kan snart köra rakt igen. Erik kör långsamt.',
 'På eftermiddagen blir det varmare. Snön blir till modd. Erik är glad att han har bytt däck i tid.',
 ], [
  ch('q1', 'detail', 'Vad säger de på radion?', ['Det blir dåligt väglag', 'Det blir varmt', 'Det blir sol', 'Vägarna är torra'],
     'På radion säger de att det blir dåligt väglag i natt, med risk för halka.', '{今夜|こんや}は{路面|ろめん}{状況|じょうきょう}が{悪|わる}くなると{言|い}っています。'),
  ch('q2', 'usage', 'Vilka däck väljer Erik till vintern?', ['Vanliga vinterdäck', 'Dubbdäck', 'Sommardäck', 'Inga nya däck'],
     '– Vanliga vinterdäck, säger Erik.', 'エリックはスパイクのない、ふつうの{冬|ふゆ}タイヤを{選|えら}びます。'),
  tf('q3', 'detail', 'På verkstaden kollar de lufttrycket.', True,
     'På verkstaden kollar de också lufttrycket och mönsterdjupet.', '{整備工場|せいびこうじょう}では{空気圧|くうきあつ}とタイヤの{溝|みぞ}の{深|ふか}さも{確認|かくにん}します。'),
  ch('q4', 'detail', 'Varför blev det blixthalka?', ['Det regnade och sedan blev det kallt', 'Det snöade mycket', 'Det var mycket sol', 'En bil körde för fort'],
     'Det har regnat och sedan blivit kallt, så det blev blixthalka.', '{雨|あめ}のあと{寒|さむ}くなったので、{急|きゅう}に{路面|ろめん}が{凍結|とうけつ}しました。'),
  tf('q5', 'inference', 'Erik bytte däck för sent.', False,
     'Erik är glad att han har bytt däck i tid.', 'エリックは{間|ま}に{合|あ}うようにタイヤを{替|か}えたので{喜|よろこ}んでいます。'),
 ])
conv = ('Ni pratar om vinter och bilkörning: snö, is och däck.',
 ['Snöar det mycket där du kommer ifrån?', 'Har man vinterdäck i Japan?', 'Har du halkat på is någon gång?', 'Vad är det värsta väglaget att köra i?'])
v2(34, 'vinterdack-och-hala-vagar', 'Vinterdäck och hala vägar', '{冬|ふゆ}タイヤと{滑|すべ}りやすい{道|みち}',
   'Lär dig prata om bilens däck och om hur vägen är på vintern, till exempel när den är hal eller när snön har börjat smälta.',
   '{車|くるま}のタイヤのことや、{冬|ふゆ}の{道|みち}の{様子|ようす}、{例|たと}えば{滑|すべ}りやすいときや{雪|ゆき}が{解|と}け{始|はじ}めたときについて{話|はな}せるようになります。',
   'B1', reading, conv, tags=['resor', 'bil', 'vinter'])
