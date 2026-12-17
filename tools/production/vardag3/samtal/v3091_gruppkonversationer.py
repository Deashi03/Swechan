import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v3 import *
fix('s.genomskåda.1', explanation={'sv': 'Att genomskåda någon betyder att man ser igenom det personen låtsas, nästan som om hen var gjord av glas. Man kan genomskåda ett falskt leende, en lögn eller en plan. Ordet är lite formellt.',
 'ja': '「genomskåda」は、{相手|あいて}がまるでガラスでできているかのように、その{人|ひと}が{装|よそお}っていることを{見通|みとお}すことです。{作|つく}り{笑|わら}い・うそ・{計画|けいかく}などを{見破|みやぶ}ることができます。{少|すこ}しかたい{言葉|ことば}です。'})
fix('s.lyssna-av.2', defSv='Om en läkare: lyssna på hjärtat eller andningen.', defJa='{医者|いしゃ}について：{心臓|しんぞう}や{呼吸|こきゅう}の{音|おと}を{聞|き}く。')
reading = ('Klassens gruppchatt', [
 'Aiko går på en kvällskurs i svenska. Läraren Lisa skapade en gruppchatt för klassen och lade till alla elever. Lisa är administratör, så hon kan också ta bort folk.',
 'I början var det trevligt. Folk taggade varandra och reagerade med hjärtan på varandras meddelanden. Men sedan började en man i klassen spamma gruppen med reklam. Lisa kastade ut honom.',
 'Gruppen blev ändå rörig. Det kom hundra meddelanden om dagen, och Aiko fick scrolla länge för att hitta det viktiga. En kväll lät mobilen hela tiden på bion, och någon hyssjade på henne. Då tystade Aiko gruppen.',
 'Innan kursen tog slut ville klassen ha en fest. Lisa gjorde en omröstning, och alla fick rösta om dagen. Sedan hade de ett gruppsamtal för att planera maten. Aiko kunde inte vara med, men Lisa lämnade ett meddelande i hennes röstbrevlåda. Aiko lyssnade av det på bussen hem.',
 'Aikos klasskamrat Nils skrev nästan aldrig i gruppen. Han sa att det inte gjorde något, men Aiko genomskådade honom. En dag skickade han ett privatmeddelande till Aiko. Han skrev att alla andra skrev så snabbt, och att han ofta kände sig utanför. Aiko svarade att hon också kunde känna sig utanför ibland.'],
 [ch('q1', 'detail', 'Vem är administratör för klassens gruppchatt?', ['Läraren Lisa', 'Aiko', 'Nils', 'En man i klassen'],
     'Lisa är administratör, så hon kan också ta bort folk.', '{先生|せんせい}のリサが{管理者|かんりしゃ}です。'),
  ch('q2', 'detail', 'Varför kastade Lisa ut en man ur gruppen?', ['Han spammade gruppen med reklam.', 'Han skrev på finska.', 'Han kom aldrig till kursen.', 'Han tystade gruppen.'],
     'Men sedan började en man i klassen spamma gruppen med reklam.', 'その{男性|だんせい}がグループに{広告|こうこく}を{大量|たいりょう}に{送|おく}りつけたからです。'),
  ch('q3', 'usage', 'Vad betyder det att Aiko tystade gruppen?', ['Hon gjorde så att gruppen inte lät i mobilen.', 'Hon bad alla att vara tysta.', 'Hon tog bort gruppen.', 'Hon slutade gå på kursen.'],
     'Då tystade Aiko gruppen.', 'ここでは、グループチャットの{通知|つうち}をミュートにして{音|おと}が{鳴|な}らないようにしたという{意味|いみ}です。'),
  tf('q4', 'detail', 'Aiko var med i gruppsamtalet om maten.', False,
     'Aiko kunde inte vara med, men Lisa lämnade ett meddelande i hennes röstbrevlåda.', 'アイコは{参加|さんか}できなかったので、リサが{留守電|るすでん}にメッセージを{残|のこ}しました。'),
  tf('q5', 'inference', 'Nils skrev sällan i gruppen för att de andra skrev för snabbt.', True,
     'Han skrev att alla andra skrev så snabbt, och att han ofta kände sig utanför.', 'みんなが{書|か}くのが{速|はや}すぎて、{仲間|なかま}に{入|はい}れないと{感|かん}じていたからです。')])
conv = ('Ni pratar om gruppchattar och gruppsamtal.',
 ['Hur många gruppchattar är du med i?', 'Vad är irriterande i en gruppchatt?',
  'Har du någon gång tystat en grupp eller gått ur en grupp?', 'Hur gör man så att alla kan komma till tals i ett gruppsamtal?'])
v3(91, 'gruppkonversationer', 'Gruppkonversationer', 'グループでの{会話|かいわ}',
   'Lär dig prata om hur en gruppchatt fungerar, vad som stör i den och hur man skriver till bara en person när det behövs.',
   'グループチャットのしくみや、{何|なに}が{迷惑|めいわく}になるか、{必要|ひつよう}なときに{一人|ひとり}だけに{連絡|れんらく}する{方法|ほうほう}について{話|はな}せるようになります。',
   'B1', reading, conv, tags=['vardag', 'kommunikation', 'chatt'])
