import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
reading = ('Hinder och slag på 1600-talet', [
 'På 1600-talet var kavalleriet fortfarande ett farligt vapen. En grupp ryttare som red i full fart kunde krossa ett infanteri som inte var berett. Därför försökte fotsoldaterna stoppa hästarna innan de kom fram.',
 'Ett enkelt sätt var en spansk ryttare. Det var inte en person, utan en lång stock med pålar som pekade åt alla håll. Infanteriet kunde bära den med sig och ställa upp den framför sig. På marken strödde man fotanglar, små saker av järn med fyra spetsar, som skadade hästarnas fötter. Man kunde också gräva en vargrop, en djup grop som gömdes under grenar och gräs.',
 'En armé som hade en god ställning var svår att besegra. Ställningen låg gärna högt, och framför den låg hinder och öppen mark. När fienden sköt kunde soldaterna ta betäckning bakom en vall eller ett träd. Den som anföll måste däremot gå över öppen mark.',
 'Under trettioåriga kriget slogs den svenska armén i Tyskland. Gustav Adolf lät sitt infanteri slåss i brigader, med pikenerare i mitten och musketörer på sidorna. I september 1631 stod ett stort slag nära en stad i Tyskland. Fiendens general försökte överflygla svenskarna, alltså gå runt sidan på deras armé och anfalla från sidan. Men fältmarskalken Gustav Horn ledde sina trupper så att de mötte anfallet, och till slut vann svenskarna.',
 'I krutröken var det svårt att se vem som var vän och fiende, och de flesta soldater hade inga uniformer. Därför bestämde man ett fältrop före slaget. De svenska soldaterna ropade ”Gud med oss”. Efter det stora slaget fortsatte kriget i många år, med en lång rad mindre drabbningar mellan arméerna.'],
 [ch('q1', 'detail', 'Vad var en spansk ryttare?', ['En stock med pålar som pekade åt alla håll', 'En soldat från Spanien', 'En häst med pansar', 'En grop under gräs'],
     'Det var inte en person, utan en lång stock med pålar som pekade åt alla håll.', 'それは{人|ひと}ではなく、あらゆる{方向|ほうこう}に{杭|くい}が{突|つ}き{出|で}た{長|なが}い{丸太|まるた}でした。'),
  tf('q2', 'inference', 'Fotanglar var till för att skada hästarnas fötter.', True,
     'På marken strödde man fotanglar, små saker av järn med fyra spetsar, som skadade hästarnas fötter.', '{地面|じめん}にまいた{撒|ま}きびしは、{四|よっ}つのとげで{馬|うま}の{足|あし}を{傷|きず}つけました。'),
  ch('q3', 'usage', 'Vad gjorde soldaterna när de tog betäckning?', ['De gömde sig bakom något som skyddade', 'De sprang mot fienden', 'De lade ner sina vapen', 'De ropade ett fältrop'],
     'När fienden sköt kunde soldaterna ta betäckning bakom en vall eller ett träd.', '{敵|てき}が{撃|う}ってきたとき、{兵士|へいし}は{土塁|どるい}や{木|き}の{陰|かげ}に{隠|かく}れることができました。'),
  ch('q4', 'detail', 'Vad försökte fiendens general göra i slaget 1631?', ['Gå runt svenskarnas armé och anfalla från sidan', 'Gräva vargropar', 'Fly från slaget', 'Bygga en spansk ryttare'],
     'Fiendens general försökte överflygla svenskarna, alltså gå runt sidan på deras armé och anfalla från sidan.', '{敵|てき}の{将軍|しょうぐん}は1631{年|ねん}の{戦|たたか}いでスウェーデン{軍|ぐん}の{側面|そくめん}を{回|まわ}り{込|こ}み、{横|よこ}から{攻撃|こうげき}しようとしました。'),
  tf('q5', 'detail', 'Alla soldater hade uniformer, så det var lätt att se vem som var vän.', False,
     'I krutröken var det svårt att se vem som var vän och fiende, och de flesta soldater hade inga uniformer.', '{火薬|かやく}の{煙|けむり}の{中|なか}では{敵|てき}と{味方|みかた}を{見分|みわ}けにくく、ほとんどの{兵士|へいし}には{軍服|ぐんぷく}もありませんでした。')])
conv = ('Ni pratar om hur man slogs och skyddade sig i krig på 1600-talet.',
 ['Vilket hinder mot ryttare tycker du var smartast? Varför?', 'Varför tror du att ett fältrop kunde ge soldaterna mod?',
  'Vad visste du om trettioåriga kriget innan du läste texten?', 'Finns det kända slag i Japans historia som du kan berätta om?'])
fd(434, '1600-talets-faltslag', '1600-talets fältslag', '17{世紀|せいき}の{会戦|かいせん}',
   'Lär dig förklara hur fotsoldater på 1600-talet skyddade sig mot ryttare och varför en god plats på slagfältet var viktig. Du kan också berätta om ett stort slag under trettioåriga kriget.',
   '17{世紀|せいき}の{歩兵|ほへい}が{騎兵|きへい}からどのように{身|み}を{守|まも}ったか、{戦場|せんじょう}でよい{位置|いち}をとることがなぜ{大切|たいせつ}だったかを{説明|せつめい}できるようになります。また、{三十年戦争|さんじゅうねんせんそう}の{大|おお}きな{戦|たたか}いについて{話|はな}せるようになります。',
   'C1', reading, conv, tags=['historia', 'krig', '1600-talet'])
