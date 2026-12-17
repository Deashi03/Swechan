import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from vd import *
fix('s.flerfamiljshus.1', usageNote={'sv': 'Man kan hyra eller köpa en lägenhet i ett flerfamiljshus. Ordet hyreshus används när alla lägenheterna hyrs ut.',
    'ja': 'flerfamiljshus の{住戸|じゅうこ}は、{借|か}りることも{買|か}うこともできます。すべての{住戸|じゅうこ}が{賃貸|ちんたい}に{出|だ}されている{建物|たてもの}は hyreshus と{言|い}います。'})
fix('s.lummig.1', explanation={'sv': 'Lummig beskriver en plats med många stora, gröna träd som ger skugga. Man talar om en lummig park, en lummig trädgård eller ett lummigt villaområde. Ordet låter positivt och används gärna när någon säljer ett hus.',
    'ja': '「lummig」は、{日陰|ひかげ}を{作|つく}る{大|おお}きな{緑|みどり}の{木|き}がたくさんある{場所|ばしょ}を{表|あらわ}します。「lummig な{公園|こうえん}、{庭|にわ}、{住宅地|じゅうたくち}」のように{使|つか}います。よい{印象|いんしょう}の{言葉|ことば}で、{家|いえ}を{売|う}るときの{宣伝|せんでん}でもよく{使|つか}われます。'})
fix('s.lummig.2', defSv='Lite trött i huvudet, så att man inte tänker riktigt klart, till exempel efter ett glas vin.')
reading = ('Två kvarter, två liv', [
 'Karin och Johan är syskon, men de bor på olika sätt. Karin bor i ett bostadsområde med flerfamiljshus från 1950-talet. Husen är hyreshus med tre eller fyra våningar, och mellan dem finns en stor gård med träd och bänkar.',
 'Karins lägenhet ligger på tredje våningen. När hon kommer hem öppnar hon porten med en kod och går upp genom trapphuset. Från balkongen ser hon barnen som leker på gården. Hennes granne, en äldre man, sitter ofta där och läser tidningen.',
 'Längre bort i kvarteret står två höghus med tolv våningar. Där finns också en närbutik som har öppet till elva på kvällen. Karin har ingen bil, så det är praktiskt att allt finns i grannskapet.',
 'Johan bor i ett villaområde utanför stan. Där finns villor och radhus med små trädgårdar, och gatorna är lummiga. Mitt i området finns en bilfri gata där barnen kan cykla. Varje familj har en egen parkeringsplats, och de flesta har två bilar.',
 '– Hos dig är det så tyst, säger Karin när hon hälsar på. – Och hos dig händer det alltid något, svarar Johan. De är överens om en sak: det viktigaste är att man trivs med sina grannar.'],
 [ch('q1', 'detail', 'Vilken sorts hus bor Karin i?', ['Ett hyreshus med tre eller fyra våningar', 'En villa med trädgård', 'Ett radhus', 'Ett höghus med tolv våningar'],
     'Husen är hyreshus med tre eller fyra våningar, och mellan dem finns en stor gård med träd och bänkar.', 'カリンは3～4{階建|かいだ}ての{賃貸|ちんたい}アパートに{住|す}んでいます。'),
  ch('q2', 'detail', 'Hur kommer Karin in i huset?', ['Hon öppnar porten med en kod.', 'Hon går genom garaget.', 'Hon ringer på hos grannen.', 'Hon går in genom balkongen.'],
     'När hon kommer hem öppnar hon porten med en kod och går upp genom trapphuset.', '{暗証番号|あんしょうばんごう}で{建物|たてもの}の{入|い}り{口|ぐち}の{扉|とびら}を{開|あ}けます。'),
  ch('q3', 'inference', 'Varför är det praktiskt för Karin att det finns en närbutik i grannskapet?', ['Hon har ingen bil.', 'Hon arbetar i butiken.', 'Hon tycker inte om att laga mat.', 'Butiken är billig.'],
     'Karin har ingen bil, så det är praktiskt att allt finns i grannskapet.', '{車|くるま}を{持|も}っていないので、{近所|きんじょ}に{何|なん}でもあると{便利|べんり}です。'),
  tf('q4', 'usage', 'I Johans område finns en gata där bilar inte får köra.', True,
     'Mitt i området finns en bilfri gata där barnen kan cykla.', '「bilfri」は{車|くるま}が{入|はい}れないという{意味|いみ}です。{子|こ}どもが{自転車|じてんしゃ}に{乗|の}れる{通|とお}りがあります。'),
  tf('q5', 'inference', 'Johan tycker att det är tyst och lugnt hos Karin.', False,
     '– Och hos dig händer det alltid något, svarar Johan.', 'ヨハンは、カリンのところではいつも{何|なに}か{起|お}きていると{言|い}っています。')])
conv = ('Ni berättar om kvarteret där ni bor och om era grannar.',
 ['Bor du i ett flerfamiljshus, ett radhus eller en villa?', 'Vad finns det i ditt kvarter?',
  'Känner du dina grannar? Hur ofta pratar ni?', 'Skulle du hellre bo i ett villaområde eller nära centrum? Varför?'])
vd(128, 'bostadskvarter', 'Bostadskvarter', '{住宅|じゅうたく}{街区|がいく}',
   'Lär dig beskriva hur människor bor i staden, både i hyreshus med gård och trapphus och i villa eller radhus, och berätta vad som finns i närheten av bostaden.',
   '{町|まち}の{人|ひと}たちの{住|す}まい{方|かた}を{説明|せつめい}できるようになります。{中庭|なかにわ}や{階段室|かいだんしつ}のある{賃貸|ちんたい}アパートの{暮|く}らしも、{一戸建|いっこだ}てやテラスハウスの{暮|く}らしも{話|はな}せます。{家|いえ}の{近|ちか}くに{何|なに}があるかも{伝|つた}えられます。',
   'B1', reading, conv, tags=['samhälle', 'stad', 'boende'])
