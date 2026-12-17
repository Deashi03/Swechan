import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v4 import *
reading = ('Badrummet på morgonen', [
 'På morgonen är det kö till badrummet. Erik ska raka sig. Han har raklödder i ansiktet och en ny rakhyvel. Efteråt tar han lite rakvatten, och det svider.',
 'Farfar har vitt skägg och en mustasch. Han använder en trimmer och en rakapparat i stället för rakhyvel.',
 'På helgen är Erik orakad. ”Lite skäggstubb är okej”, säger Aiko.',
 'Mia sitter vid köksbordet och filar naglarna med en nagelfil. Sedan målar hon dem med blått nagellack.',
 'Aiko smörjer in nagelbanden med olja. Ibland går hon på manikyr, och till farmors födelsedag ger hon henne en pedikyr i present.',
 'Mias kompis vill vaxa benen, men Mia tycker att det låter som att det gör ont.'],
 [ch('q1', 'detail', 'Vad använder Erik för att raka sig?', ['Rakhyvel och raklödder', 'Rakapparat', 'Trimmer', 'Nagelfil'],
     'Han har raklödder i ansiktet och en ny rakhyvel.', 'エリックは{顔|かお}にシェービングフォームをつけて、{新|あたら}しいカミソリでひげを{剃|そ}ります。'),
  ch('q2', 'detail', 'Hur ser farfar ut?', ['Han har vitt skägg och mustasch.', 'Han är orakad.', 'Han har skäggstubb.', 'Han har inget skägg.'],
     'Farfar har vitt skägg och en mustasch.', 'おじいさんには{白|しろ}いあごひげと{口|くち}ひげがあります。'),
  tf('q3', 'detail', 'Aiko tycker att lite skäggstubb är okej.', True,
     '”Lite skäggstubb är okej”, säger Aiko.', 'アイコは、{少|すこ}しくらいの{無精|ぶしょう}ひげならかまわないと{言|い}っています。'),
  ch('q4', 'usage', 'Vad betyder det att Erik är orakad på helgen?', ['Han rakar sig inte.', 'Han rakar sig två gånger om dagen.', 'Han har inget skägg alls.', 'Han klipper håret.'],
     'På helgen är Erik orakad.', '「orakad」はひげを{剃|そ}っていないという{意味|いみ}です。エリックは{週末|しゅうまつ}にはひげを{剃|そ}りません。'),
  tf('q5', 'inference', 'Mia vill också vaxa benen.', False,
     'Mias kompis vill vaxa benen, men Mia tycker att det låter som att det gör ont.', 'ミアはワックス{脱毛|だつもう}は{痛|いた}そうだと{思|おも}っているので、やりたくありません。')])
conv = ('Ni pratar om nagelvård och rakning: vad ni gör varje dag och vad som är vanligt i Sverige och Japan.',
 ['Hur ofta klipper du naglarna?', 'Har du provat manikyr?', 'Vad tycker du om skägg?', 'Är det vanligt med skägg i Japan?'])
v4(202, 'nagelvard-och-rakning', 'Nagelvård och rakning', 'ネイルケアとひげ{剃|そ}り',
   'Lär dig prata om hur man tar hand om naglarna och om skägg och rakning.',
   '{爪|つめ}の{手入|てい}れや、ひげとひげ{剃|そ}りについて{話|はな}せるようになります。',
   'B1', reading, conv, tags=['skönhet'])
