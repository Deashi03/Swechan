import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v4 import *
reading = ('Vad finns inne i en blomma?', [
 'Naoko läser biologi på komvux. I dag har läraren Anders tagit med sig blommor till klassen. Alla får en stor blomma och en liten kniv. – Nu ska vi titta på blommans delar, säger Anders.',
 'Först tittar de på utsidan. Längst ned sitter fem små gröna foderblad. – De skyddade blomman när den var en knopp, förklarar Anders. Ovanför dem sitter de stora, röda kronbladen. Kronbladen lockar insekter med sin färg.',
 'Sedan tar Naoko försiktigt bort kronbladen. I mitten står många ståndare, och högst upp på varje ståndare finns en ståndarknapp med gult pollen. Ett pollenkorn är så litet att man inte kan se det. Mitt bland ståndarna står pistillen. Högst upp på pistillen sitter märket, som är klibbigt.',
 'Anders visar hur man skär genom fruktämnet längst ned i pistillen. Där inne ligger små vita fröämnen. – Efter pollineringen blir varje fröämne ett frö, och fruktämnet blir en frukt, säger han. Längst in vid kronbladen hittar Naoko också lite söt nektar.',
 'Till sist tittar de på en prästkrage. Naoko trodde att den var en enda blomma, men Anders förklarar att den består av hundratals små blommor som sitter tätt ihop. – Jag kommer aldrig att se på en blomma på samma sätt igen, säger Naoko.'],
 [ch('q1', 'detail', 'Vad gjorde foderbladen när blomman var en knopp?', ['De skyddade blomman', 'De gjorde pollen', 'De lockade insekter', 'De gjorde nektar'],
     '– De skyddade blomman när den var en knopp, förklarar Anders.', 'つぼみのとき、{花|はな}を{守|まも}っていました。'),
  ch('q2', 'detail', 'Var finns pollenet?', ['I ståndarknapparna', 'I fruktämnet', 'I foderbladen', 'I kronbladen'],
     '… högst upp på varje ståndare finns en ståndarknapp med gult pollen.', 'おしべの{先|さき}の{葯|やく}の{中|なか}にあります。'),
  ch('q3', 'usage', 'Vad blir fruktämnet efter pollineringen?', ['En frukt', 'Ett kronblad', 'En knopp', 'En ståndare'],
     '… och fruktämnet blir en frukt, säger han.', '{子房|しぼう}は{実|み}になります。'),
  tf('q4', 'detail', 'Märket är den klibbiga delen högst upp på pistillen.', True,
     'Högst upp på pistillen sitter märket, som är klibbigt.', 'めしべのいちばん{上|うえ}にある、ねばねばした{部分|ぶぶん}です。'),
  tf('q5', 'inference', 'Naoko visste redan att en prästkrage består av många små blommor.', False,
     'Naoko trodde att den var en enda blomma …', 'ナオコは{一|ひと}つの{花|はな}だと{思|おも}っていました。')])
conv = ('Ni pratar om blommans delar och om vad de gör.',
 ['Vilken del av blomman tycker du är mest intressant? Varför?', 'Har du någon gång tittat på en blomma i ett mikroskop eller med lupp?', 'Varför tror du att blommor har så många olika färger och former?', 'Vilka blommor i Japan ser ut som en enda blomma men består av många små?'])
v4(118, 'blommans-delar', 'Blommans delar', '{花|はな}のつくり',
   'Lär dig vad blommans delar heter, vad varje del gör och hur en blomma blir till frukt och frön.',
   '{花|はな}の{各部分|かくぶぶん}の{名前|なまえ}とそれぞれの{働|はたら}き、そして{花|はな}がどのように{実|み}や{種|たね}になるのかを{学|まな}びます。',
   'B2', reading, conv, tags=['natur', 'växter', 'blommor'],
   factSources=[('En blomma har foderblad, kronblad, ståndare och pistill. Pistillen består av märke, stift och fruktämne.', 'Nationalencyklopedin, ”blomma”', 'aldrig'), ('Efter pollinering och befruktning blir fröämnena frön och fruktämnet en frukt.', 'Nationalencyklopedin, ”frukt”', 'aldrig'), ('Prästkragen och andra korgblommiga växter har blomkorgar med många små blommor.', 'Nationalencyklopedin, ”korgblommiga växter”', 'aldrig')])
