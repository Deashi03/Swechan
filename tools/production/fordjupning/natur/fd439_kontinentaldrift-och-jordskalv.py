import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
reading = ('Kontinenter som flyttar sig', [
 'Om man tittar på en världskarta ser kusterna i Sydamerika och Afrika ut att passa ihop som två bitar i ett pussel. År 1912 föreslog forskaren Alfred Wegener från Tyskland att kontinenterna en gång hade suttit ihop och sedan långsamt drivit isär. Han kallade det kontinentaldrift.',
 'Enligt Wegener satt alla kontinenter för ungefär 300 miljoner år sedan ihop i en enda superkontinent, som han kallade Pangea. Som bevis visade han att samma sorters fossil och bergarter finns på båda sidor om Atlanten. Men han kunde inte förklara vad som fick kontinenterna att flytta sig, och därför trodde få forskare på honom.',
 'Svaret kom först omkring 1960. Då upptäckte man havsbottenspridning: vid de mittoceaniska ryggarna kommer het sten upp och blir ny havsbotten, så att havet blir bredare. Kontinenterna driver inte omkring som båtar som driver med vinden. De sitter fast på plattor som rör sig några centimeter om året.',
 'Där plattorna möts eller glider förbi varandra uppstår spänningar i berget. Till slut kan stenen plötsligt flytta sig längs en förkastning, en spricka där stenen på ena sidan har flyttat sig mot stenen på andra sidan. Då blir det ett skalv.',
 'Stället nere i jorden där skalvet börjar kallas hypocentrum, och stället på ytan rakt ovanför kallas epicentrum. Från hypocentrum går seismiska vågor åt alla håll. Nära epicentrum skakar det oftast mest. Genom att mäta de seismiska vågorna kan forskarna också se hur jordens inre ser ut.'],
 [ch('q1', 'detail', 'Vad kallade Wegener superkontinenten?', ['Pangea', 'Atlanten', 'Afrika', 'Hypocentrum'],
     'Enligt Wegener satt alla kontinenter för ungefär 300 miljoner år sedan ihop i en enda superkontinent, som han kallade Pangea.', 'ウェゲナーは{超大陸|ちょうたいりく}を「パンゲア」と{呼|よ}びました。'),
  tf('q2', 'inference', 'De flesta forskare trodde direkt på Wegener.', False,
     'Men han kunde inte förklara vad som fick kontinenterna att flytta sig, och därför trodde få forskare på honom.', '{大陸|たいりく}が{動|うご}く{理由|りゆう}を{説明|せつめい}できなかったので、{信|しん}じる{研究者|けんきゅうしゃ}は{少|すく}なかったのです。'),
  ch('q3', 'detail', 'Vad händer vid de mittoceaniska ryggarna?', ['Ny havsbotten blir till', 'Kontinenterna sjunker', 'Havet blir smalare', 'Skalven slutar'],
     'Då upptäckte man havsbottenspridning: vid de mittoceaniska ryggarna kommer het sten upp och blir ny havsbotten, så att havet blir bredare.', '{海嶺|かいれい}では{熱|あつ}い{岩|いわ}が{上|あ}がってきて、{新|あたら}しい{海底|かいてい}になります。'),
  ch('q4', 'usage', 'Vad kallas stället på ytan rakt ovanför där ett skalv börjar?', ['Epicentrum', 'Hypocentrum', 'Förkastning', 'Superkontinent'],
     'Stället nere i jorden där skalvet börjar kallas hypocentrum, och stället på ytan rakt ovanför kallas epicentrum.', '{震源|しんげん}の{真上|まうえ}の{地表|ちひょう}の{場所|ばしょ}は「epicentrum（{震央|しんおう}）」です。'),
  tf('q5', 'detail', 'Seismiska vågor kan hjälpa forskarna att förstå jordens inre.', True,
     'Genom att mäta de seismiska vågorna kan forskarna också se hur jordens inre ser ut.', '{地震波|じしんは}を{測|はか}ることで、{地球|ちきゅう}の{内部|ないぶ}の{様子|ようす}がわかります。')])
conv = ('Ni pratar om jordbävningar och om hur jorden förändras.',
 ['Har du varit med om ett skalv? Hur kändes det?', 'Hur förbereder man sig för jordbävningar i Japan?',
  'Varför tror du att det tog så lång tid innan forskarna trodde på Wegener?', 'Hur tror du att världskartan ser ut om hundra miljoner år?'])
F = [('Alfred Wegener lade fram hypotesen om kontinentaldrift 1912 och kallade superkontinenten Pangea, som fanns för omkring 300–200 miljoner år sedan.', 'Encyclopaedia Britannica, ”continental drift”, ”Pangea”', 'aldrig'),
     ('Havsbottenspridning beskrevs omkring 1960–1962 (bland andra Harry Hess) och gav en förklaring till kontinentaldriften.', 'Encyclopaedia Britannica, ”seafloor spreading”', 'aldrig')]
fd(439, 'kontinentaldrift-och-jordskalv', 'Kontinentaldrift och jordskalv', '{大陸移動|たいりくいどう}と{地震|じしん}',
   'Lär dig förklara hur forskarna förstod att kontinenterna flyttar sig och vad som händer i jorden när det blir ett skalv.',
   '{大陸|たいりく}が{動|うご}いていることを{研究者|けんきゅうしゃ}がどのように{理解|りかい}したか、そして{地震|じしん}のときに{地中|ちちゅう}で{何|なに}が{起|お}こるかを{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['geologi', 'jordbävningar'], factSources=F)
