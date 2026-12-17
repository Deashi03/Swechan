import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v3 import *
reading = ('Pappas hjärta', [
 'En söndag i mars fick Simons pappa Lars ont i bröstet. Smärtan gick ut i vänster arm. – Jag tror att jag har en hjärtattack, sa han. Simon ringde 112 direkt.',
 'På sjukhuset förklarade läkaren att det var en hjärtinfarkt. En blodpropp hade stoppat blodet i ett av hjärtats blodkärl. – Det var bra att ni ringde så snabbt, sa hon. Då blir skadan på hjärtat mindre.',
 'Läkaren berättade också att Lars hade åderförkalkning. Hans blodkärl hade blivit trånga och hårda efter många år med cigaretter och mycket fet mat. Dessutom slog hjärtat ibland för långsamt, så han fick en pacemaker.',
 'Simon satt länge vid pappans säng. Han tittade på de blå ådrorna på pappans händer och tänkte på sin moster Eva. Hon har njursvikt och väntar på en ny njure. Simon har funderat på att donera en njure till henne.',
 'Nu är Lars hemma igen. Han har slutat röka och går en promenad varje dag. Sjuksköterskan har sagt att han ska dricka lagom mycket, så att vätskebalansen blir bra. – Jag har fått en ny chans, säger han.',
 ], [
  ch('q1', 'detail', 'Vad gjorde Simon när pappan fick ont i bröstet?', ['Han ringde 112 direkt.', 'Han körde pappan till vårdcentralen.', 'Han gav pappan vatten.', 'Han väntade till nästa dag.'],
     'Simon ringde 112 direkt.', 'シモンはすぐに112{番|ばん}に{電話|でんわ}しました。'),
  ch('q2', 'usage', 'Vad hade hänt i pappans hjärta?', ['En blodpropp hade stoppat blodet i ett blodkärl.', 'Hjärtat hade blivit större.', 'Pappan hade fått en ny njure.', 'Ett blodkärl hade blivit längre.'],
     'En blodpropp hade stoppat blodet i ett av hjärtats blodkärl.', '{血栓|けっせん}が{心臓|しんぞう}の{血管|けっかん}の{一|ひと}つで{血|ち}の{流|なが}れを{止|と}めていました。'),
  tf('q3', 'detail', 'Lars fick en pacemaker eftersom hjärtat ibland slog för långsamt.', True,
     'Dessutom slog hjärtat ibland för långsamt, så han fick en pacemaker.', '{心臓|しんぞう}がときどき{遅|おそ}く{打|う}つので、ペースメーカーを{入|い}れました。'),
  tf('q4', 'inference', 'Simons moster har redan fått en ny njure.', False,
     'Hon har njursvikt och väntar på en ny njure.', 'エヴァはまだ{新|あたら}しい{腎臓|じんぞう}を{待|ま}っています。'),
  ch('q5', 'detail', 'Vad har Lars ändrat efter sin hjärtinfarkt?', ['Han har slutat röka och promenerar varje dag.', 'Han har bytt jobb.', 'Han har flyttat till Simon.', 'Han äter bara fet mat.'],
     'Han har slutat röka och går en promenad varje dag.', 'たばこをやめ、{毎日散歩|まいにちさんぽ}をしています。'),
 ])
conv = ('Ni pratar om hjärtat och om att ta hand om sin hälsa.',
 ['Vad gör du för att ha ett friskt hjärta?', 'Vet du vad man ska göra om någon får en hjärtattack?', 'Skulle du kunna tänka dig att donera blod eller ett organ?', 'Hur anmäler man att man vill donera organ i Japan?'])
v3(235, 'hjarta-och-blodkarl', 'Hjärta och blodkärl', '{心臓|しんぞう}と{血管|けっかん}',
   'Lär dig prata om hjärtat och blodkärlen, förstå vad läkaren säger om vanliga sjukdomar i hjärtat och njurarna och berätta om att donera.',
   '{心臓|しんぞう}と{血管|けっかん}について{話|はな}し、{心臓|しんぞう}や{腎臓|じんぞう}のよくある{病気|びょうき}について{医師|いし}の{説明|せつめい}を{理解|りかい}し、{臓器提供|ぞうきていきょう}について{話|はな}せるようになります。',
   'B2', reading, conv, tags=['hälsa', 'kroppen', 'vård'])
