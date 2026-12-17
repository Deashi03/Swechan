import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from gk import *
# s.skuld.2 (från m.skam-och-skuld): utan bolånet och skyldig
fix('s.skuld.2',
    examples=[{'sv': 'De har stora skulder till banken, mest för huset.', 'ja': '{彼|かれ}らには{銀行|ぎんこう}に{大|おお}きな{借金|しゃっきん}があり、ほとんどは{家|いえ}のためのものです。'}],
    explanation={'sv': 'En skuld är pengar som man måste betala tillbaka till någon, till exempel en bank. Man säger att man har skulder och betalar av på en skuld. Pluralformen är skulder.',
                 'ja': '「skuld」は、{銀行|ぎんこう}などに{返|かえ}さなければならないお{金|かね}のことです。「skulder を{持|も}つ」「betala av på en skuld（{借金|しゃっきん}を{返|かえ}す）」のように{使|つか}います。{複数形|ふくすうけい}は「skulder」です。'})
# s.underskott.1 och .2 (från m.budget-och-sparande): utan utgifterna, inkomsterna, överskott, sömn
fix('s.underskott.1', defSv='När man betalar mer pengar än man får in.', defJa='{入|はい}ってくるお{金|かね}より{多|おお}く{払|はら}うこと。',
    explanation={'sv': 'Ett underskott betyder att pengarna inte räcker: man har betalat mer än man har fått in. Då måste man ta av sina sparade pengar eller låna. Om det händer ofta, kan man få en skuld.',
                 'ja': '「underskott」は、お{金|かね}が{足|た}りない、つまり{入|はい}ってきたより{多|おお}く{払|はら}ったという{意味|いみ}です。そのときは{貯金|ちょきん}を{使|つか}うか、お{金|かね}を{借|か}りなければなりません。それがよく{起|お}こると、{借金|しゃっきん}ができることがあります。'})
fix('s.underskott.2', examples=[
    {'sv': 'Det är underskott på lärare i många kommuner.', 'ja': '{多|おお}くの{自治体|じちたい}で{教師|きょうし}が{不足|ふそく}しています。'},
    {'sv': 'Det är underskott på bostäder i många städer.', 'ja': '{多|おお}くの{都市|とし}で{住宅|じゅうたく}が{不足|ふそく}しています。'}])
# s.udda.2 kommer före jämn i modulen; s.udda.1 (från m.underklader-och-strumpor) utan strumpor
fix('s.udda.2', explanation={
    'sv': 'Ett udda tal går inte att dela i två lika delar utan att en blir över. Udda tal slutar på 1, 3, 5, 7 eller 9. Varannat heltal är udda: 1, 3, 5 och så vidare.',
    'ja': '{奇数|きすう}を2つの{同|おな}じ{数|かず}に{分|わ}けようとすると、1つ{余|あま}ります。{奇数|きすう}の{一|いち}の{位|くらい}は1、3、5、7、9のどれかです。1、3、5のように、{整数|せいすう}の1つおきが{奇数|きすう}です。'})
fix('s.udda.1', defSv='Som inte hör ihop med de andra, till exempel två olika vantar.',
    defJa='{左右|さゆう}{違|ちが}う{手袋|てぶくろ}のように、ほかのものと{組|くみ}になっていない。',
    examples=[{'sv': 'Han har udda vantar i dag.', 'ja': '{彼|かれ}は{今日|きょう}、{左右|さゆう}{違|ちが}う{手袋|てぶくろ}をしています。'}])
# s.jämn.1 (från m.vispa-och-rora): utan klumpar och smeten
fix('s.jämn.1', defSv='Lika överallt, utan hårda bitar.', defJa='かたいかたまりがなく、どこも{同|おな}じ。',
    examples=[{'sv': 'Rör tills såsen är jämn.', 'ja': 'ソースがなめらかになるまで{混|ま}ぜてください。'}])
fix('s.bli-över.1', frame={'subject': 'Ett äpple'})
# s.gå-jämnt-upp.2: utan fattas
fix('s.gå-jämnt-upp.2', defSv='Om pengar: räcka precis, så att ingenting blir kvar och ingenting saknas.')
reading = ('Udda tal, jämna tal och skulder', [
 'Ett jämnt tal går att dela i två lika delar. Om sex personer ska gå två och två, blir det tre par, och ingen blir över. Man säger att sex delat med två går jämnt upp. Jämna tal slutar alltid på 0, 2, 4, 6 eller 8.',
 'Ett udda tal går inte att dela lika i två delar. Om sju personer går två och två, blir det tre par, och en person blir över. Udda tal slutar på 1, 3, 5, 7 eller 9. Varannat heltal är udda, och varannat är jämnt.',
 'Är noll ett jämnt tal? Ja. Noll delat med två är noll, och ingenting blir över. Även negativa tal kan vara udda eller jämna: −4 är jämnt och −3 är udda.',
 'Två vänner, Ali och Karin, ska dela lika på en nota på 90 kronor. Det går jämnt upp: de betalar 45 kronor var. Men Ali har bara 30 kronor på sitt konto. Om han betalar 45 kronor, blir kontot på minus. Då har han en skuld till banken på 15 kronor.',
 'Man har ett underskott när man betalar mer än man får in. Om Ali får 1 000 kronor en månad men betalar 1 200 kronor, har han ett underskott på 200 kronor. Om det händer varje månad, blir skulden större och större.'],
 [tf('q1', 'detail', 'När sju personer går två och två, blir två personer över.', False,
     'Om sju personer går två och två, blir det tre par, och en person blir över.', '7{人|にん}が{二人|ふたり}ずつ{並|なら}ぶと、3{組|くみ}できて、{余|あま}るのは1{人|にん}だけです。'),
  ch('q2', 'usage', 'Vilket ord passar? ”Talet 9 är ett … tal.”', ['udda', 'jämnt', 'negativt', 'motsatt'],
     'Udda tal slutar på 1, 3, 5, 7 eller 9.', '{一|いち}の{位|くらい}が9なので、9は{奇数|きすう}です。'),
  ch('q3', 'inference', 'Vilket tal går jämnt upp om man delar det med två?', ['14', '15', '21', '9'],
     'Ett jämnt tal går att dela i två lika delar.', '14は{偶数|ぐうすう}なので、2で{割|わ}り{切|き}れます。ほかの{数|かず}は{奇数|きすう}です。'),
  ch('q4', 'detail', 'Hur stor blir Alis skuld till banken?', ['15 kronor', '30 kronor', '45 kronor', '90 kronor'],
     'Då har han en skuld till banken på 15 kronor.', '30クローナしかないのに45クローナ{払|はら}うので、{銀行|ぎんこう}に15クローナの{借金|しゃっきん}ができます。'),
  tf('q5', 'inference', 'Om man har ett underskott varje månad, blir skulden mindre.', False,
     'Om det händer varje månad, blir skulden större och större.', '{毎月|まいつき}{赤字|あかじ}だと、{借金|しゃっきん}はどんどん{大|おお}きくなります。')])
conv = ('Ni pratar om att dela saker lika och om pengar som inte räcker.',
 ['När delar du lika med andra, till exempel på en restaurang?', 'Vad gör man när något inte går jämnt upp, till exempel en kaka för tre personer?',
  'Är det vanligt att man delar lika på notan i Japan?', 'Vad kan man göra om man har ett underskott varje månad?'])
gk(22, 'udda-tal-jamna-tal-och-skulder', 'Udda tal, jämna tal och skulder', '{奇数|きすう}、{偶数|ぐうすう}、{借金|しゃっきん}',
   'Lär dig förklara varför vissa tal går att dela lika i två delar och andra inte, och beskriva vad som händer när pengarna inte räcker.',
   'ある{数|かず}は2つに{同|おな}じだけ{分|わ}けられて、ほかの{数|かず}は{分|わ}けられない{理由|りゆう}を{説明|せつめい}し、お{金|かね}が{足|た}りないときに{何|なに}が{起|お}こるかを{話|はな}せるようになります。',
   'B1', reading, conv, tags=['matematik', 'tal', 'ekonomi'])
