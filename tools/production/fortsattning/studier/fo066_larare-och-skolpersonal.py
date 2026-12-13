import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fo import *
fix('s.förstelärare.1', explanation={
    'sv': 'Förstelärare är en tjänst för erfarna lärare som infördes 2013. En förstelärare har lektioner som vanligt men har också ansvar för att utveckla undervisningen, till exempel genom att hjälpa kollegor. För att bli förstelärare måste man ha lärarlegitimation och visa att man är en mycket bra lärare. Tjänsten ger högre lön.',
    'ja': '「förstelärare」は、2013{年|ねん}に{導入|どうにゅう}された、{経験|けいけん}のある{教員|きょういん}のための{職|しょく}です。ふだんどおり{授業|じゅぎょう}をしながら、{同僚|どうりょう}を{支|ささ}えるなどして{学校|がっこう}の{授業|じゅぎょう}をよくする{責任|せきにん}も{持|も}ちます。なるには{教員免許|きょういんめんきょ}があり、とても{優|すぐ}れた{教員|きょういん}であることを{示|しめ}す{必要|ひつよう}があります。{給料|きゅうりょう}も{上|あ}がります。'})
reading = ('Vem arbetar på en skola?', [
 'På en svensk skola arbetar många vuxna. De flesta är lärare. För att få arbeta som lärare och sätta betyg behöver man i regel en lärarlegitimation från staten. I den står det vilka ämnen och årskurser man får undervisa i.',
 'På lågstadiet har barnen oftast en klasslärare, som har nästan alla lektioner med klassen. På högstadiet och gymnasiet har eleverna i stället en ämneslärare i varje ämne, till exempel i matematik, engelska eller hemkunskap, där de lär sig laga mat och ta hand om ett hem. Varje klass har dessutom en mentor, en lärare som har kontakt med eleverna och deras föräldrar.',
 'En del erfarna lärare är förstelärare. De har lektioner som vanligt, men de har också i uppdrag att utveckla undervisningen och hjälpa kollegor. Om en lärare är sjuk, tar en vikarie hand om lektionerna.',
 'Skolan leds av en rektor. På stora skolor finns det också en eller flera biträdande rektorer, som har ansvar för en del av skolan, till exempel lågstadiet. Tillsammans bildar de skolledningen, som bestämmer hur pengarna ska användas och vilka regler som gäller.',
 'Alla lärare på en skola kallas med ett gemensamt ord för kollegiet. Kollegiet träffas ofta efter skoltid för att planera tillsammans. I Japan byter lärare på kommunala skolor ofta skola efter några år. I Sverige söker lärare själva en ny tjänst när de vill byta.'],
 [ch('q1', 'detail', 'Vad behöver man i regel för att få sätta betyg?', ['En lärarlegitimation', 'En mentor', 'En vikarie', 'Ett eget kollegium'],
     'För att få arbeta som lärare och sätta betyg behöver man i regel en lärarlegitimation från staten.', '{教員|きょういん}として{働|はたら}き、{成績|せいせき}をつけるには、ふつう{国|くに}の{教員免許|きょういんめんきょ}が{必要|ひつよう}です。'),
  tf('q2', 'detail', 'På lågstadiet har barnen en ämneslärare i varje ämne.', False,
     'På lågstadiet har barnen oftast en klasslärare, som har nästan alla lektioner med klassen.', '{低学年|ていがくねん}では、たいてい{学級担任|がっきゅうたんにん}がほとんどの{授業|じゅぎょう}をします。'),
  ch('q3', 'usage', 'Vilket ord passar? Den som har lektionerna när den vanliga läraren är sjuk är en …', ['vikarie', 'mentor', 'förstelärare', 'rektor'],
     'Om en lärare är sjuk, tar en vikarie hand om lektionerna.', '{先生|せんせい}が{病気|びょうき}のときに{授業|じゅぎょう}をするのは「vikarie（{代用教員|だいようきょういん}）」です。'),
  tf('q4', 'inference', 'På alla skolor leder rektorn skolan helt ensam.', False,
     'På stora skolor finns det också en eller flera biträdande rektorer, som har ansvar för en del av skolan, till exempel lågstadiet.', '{大|おお}きな{学校|がっこう}には{副校長|ふくこうちょう}もいて、{学校|がっこう}の{一部|いちぶ}に{責任|せきにん}を{持|も}っています。'),
  ch('q5', 'inference', 'Vem har troligen kontakt med föräldrarna om en elev har problem?', ['Elevens mentor', 'En vikarie', 'En lärare på en annan skola', 'Läraren i hemkunskap'],
     'Varje klass har dessutom en mentor, en lärare som har kontakt med eleverna och deras föräldrar.', '{各|かく}クラスには、{生徒|せいと}やその{親|おや}と{連絡|れんらく}をとる{担任|たんにん}の{先生|せんせい}がいます。')])
conv = ('Ni pratar om lärare och andra vuxna i skolan.',
 ['Vilken lärare minns du bäst från din skoltid? Varför?', 'Vad är bäst för små barn, en klasslärare eller flera ämneslärare?',
  'Vad tycker du om att lärare i Japan byter skola efter några år?', 'Skulle du vilja arbeta som lärare? Varför eller varför inte?'])
fo(66, 'larare-och-skolpersonal', 'Lärare och skolpersonal', '{教員|きょういん}と{学校|がっこう}の{職員|しょくいん}',
   'Lär dig berätta om de vuxna som arbetar på en svensk skola, vad var och en har för uppgift och hur skolan leds.',
   'スウェーデンの{学校|がっこう}で{働|はたら}く{大人|おとな}たちと、それぞれの{役割|やくわり}、そして{学校|がっこう}がどのように{運営|うんえい}されているかについて{話|はな}せるようになります。',
   'B2', reading, conv, tags=['skola', 'utbildning', 'arbete'])
