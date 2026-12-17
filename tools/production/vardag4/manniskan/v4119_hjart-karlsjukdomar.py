import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v4 import *
reading = ('Pappas hjärta', [
 'Johans pappa Lars är sjuttiotvå år. I somras fick han plötsligt bröstsmärta när han klippte gräset. Mamma ringde 112, och ambulansen kom efter tio minuter.',
 'På sjukhuset fick Lars veta att han hade kärlkramp. Ett av blodkärlen till hjärtat var för trångt. Läkarna gjorde en ballongvidgning, och redan dagen efter fick han åka hem.',
 'Nu tar han blodförtunnande medicin varje morgon. Han har också förmaksflimmer, och ibland får han hjärtklappning på kvällen. – Det känns som om hjärtat springer, säger han.',
 'Läkaren har förklarat att hjärt-kärlsjukdomar är vanliga i Sverige, särskilt hos äldre. Hon har också sagt att Lars ska röra på sig och sluta äta så mycket salt. Annars kan han få hjärtsvikt med åren.',
 'Johan har lärt sig vad man ska göra om någon får stroke. Om en person plötsligt får en hängande mungipa eller inte kan lyfta ena armen, ska man ringa 112 direkt. Propplösande medicin hjälper bara om den ges snabbt.'],
 [ch('q1', 'detail', 'Vad hände med Lars i somras?', ['Han fick ont i bröstet.', 'Han fick stroke.', 'Han ramlade i trädgården.', 'Han fick hjärtsvikt.'],
     'I somras fick han plötsligt bröstsmärta när han klippte gräset.', '{夏|なつ}に、{芝生|しばふ}を{刈|か}っていたとき、{突然|とつぜん}{胸|むね}が{痛|いた}くなりました。'),
  tf('q2', 'detail', 'Lars fick stanna på sjukhuset i flera veckor.', False,
     'Läkarna gjorde en ballongvidgning, och redan dagen efter fick han åka hem.', 'バルーン{拡張術|かくちょうじゅつ}の{翌日|よくじつ}には、もう{家|いえ}に{帰|かえ}れました。'),
  ch('q3', 'usage', 'Hur beskriver Lars hjärtklappning?', ['Som om hjärtat springer.', 'Som om hjärtat står stilla.', 'Som om det gör ont i armen.', 'Som om han är mycket trött.'],
     '– Det känns som om hjärtat springer, säger han.', '{動悸|どうき}を「{心臓|しんぞう}が{走|はし}っているみたい」と{表|あらわ}しています。'),
  tf('q4', 'inference', 'Lars kan minska risken för hjärtsvikt själv.', True,
     'Hon har också sagt att Lars ska röra på sig och sluta äta så mycket salt.', '{体|からだ}を{動|うご}かし、{塩分|えんぶん}を{減|へ}らせば、{心不全|しんふぜん}のリスクを{下|さ}げられます。'),
  ch('q5', 'inference', 'Varför ska man ringa 112 direkt vid stroke?', ['Medicinen mot proppen hjälper bara om den ges snabbt.', 'Ambulansen kommer bara på dagen.', 'Det är dyrt att vänta.', 'Man måste få en ballongvidgning.'],
     'Propplösande medicin hjälper bara om den ges snabbt.', '{血栓|けっせん}を{溶|と}かす{薬|くすり}は、{早|はや}く{使|つか}わないと{効|き}かないからです。')])
conv = ('Ni pratar om hjärtat och om hur man kan ta hand om det.',
 ['Vad kan man göra för att må bra i hjärtat?', 'Vet du vad man ska göra om någon får ont i bröstet?',
  'Vilket nummer ringer man i Japan när man behöver en ambulans?', 'Hur ser man att någon kanske har fått stroke?'])
v4(119, 'hjart-karlsjukdomar', 'Hjärt-kärlsjukdomar', '{心臓|しんぞう}と{血管|けっかん}の{病気|びょうき}',
   'Lär dig förstå vad läkaren säger om vanliga sjukdomar i hjärtat och veta vad man ska göra om någon får stroke.',
   '{心臓|しんぞう}によくある{病気|びょうき}について{医者|いしゃ}の{説明|せつめい}を{理解|りかい}し、{誰|だれ}かが{脳卒中|のうそっちゅう}になったときにどうすればよいかが{分|わ}かるようになります。',
   'B2', reading, conv, tags=['vardag', 'hälsa', 'hjärtat'])
