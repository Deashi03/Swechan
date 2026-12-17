import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v3 import *

reading = ('Jonas rensar kylskåpet', [
 'Jonas har börjat med en ny diet. Läkaren har sagt att han ska äta mer grönsaker och frukt och mindre socker. På söndagen öppnar han kylskåpet för att se vad som finns.',
 'Det ser inte bra ut. Salladen har blivit slokig, och persiljan är vissen och brun. Längst in står en mjölk som är skämd. Den luktar illa. I fruktskålen ligger ett ruttet äpple. Jonas slänger allt i soporna.',
 'Men det finns också bananer som är övermogna. – De kastar jag inte, säger han till sin syster Sara på telefonen. – Gör bananbröd, säger Sara. Det är jättegott, men det passar kanske inte i din diet.',
 'Sedan går Jonas till torget. Han köper fräsch sallad och dagsfärsk fisk. Tomaterna är fortfarande lite gröna. – Låt dem ligga i solen på fönstret, säger mannen i ståndet. Då mognar de på några dagar.',
 'På vägen hem går Jonas förbi ett bageri. Det luktar nybakat bröd. Han stannar en stund vid dörren, men går sedan hem. – Bara i dag, tänker han och ler.'],
 [ch('q1', 'detail', 'Vad har läkaren sagt till Jonas?', ['Han ska äta mer grönsaker och frukt och mindre socker.', 'Han ska äta mer bröd.', 'Han ska sluta äta fisk.', 'Han ska dricka mer mjölk.'],
     'Läkaren har sagt att han ska äta mer grönsaker och frukt och mindre socker.', '{医者|いしゃ}は、{野菜|やさい}や{果物|くだもの}をもっと{食|た}べて、{砂糖|さとう}を{減|へ}らすように{言|い}いました。'),
  ch('q2', 'usage', 'Hur vet Jonas att mjölken är skämd?', ['Den luktar illa.', 'Den är grön.', 'Den är för kall.', 'Den är dagsfärsk.'],
     'Den luktar illa.', '{悪|わる}いにおいがするので、{牛乳|ぎゅうにゅう}が{傷|いた}んでいると{分|わ}かります。'),
  tf('q3', 'detail', 'Jonas slänger de övermogna bananerna.', False,
     '– De kastar jag inte, säger han till sin syster Sara på telefonen.', 'ヨナスは{熟|じゅく}しすぎたバナナを{捨|す}てないと{言|い}っています。'),
  ch('q4', 'inference', 'Varför ska Jonas lägga tomaterna i solen?', ['De är inte mogna än.', 'De är ruttna.', 'De är för kalla.', 'De ska bli torra.'],
     'Tomaterna är fortfarande lite gröna.', 'トマトはまだ{少|すこ}し{青|あお}いので、{日|ひ}に{当|あ}てて{熟|じゅく}させます。'),
  tf('q5', 'inference', 'Jonas köper bröd på bageriet.', False,
     'Han stannar en stund vid dörren, men går sedan hem.', 'ヨナスはパン{屋|や}の{前|まえ}で{少|すこ}し{止|と}まりますが、{何|なに}も{買|か}わずに{帰|かえ}ります。')])
conv = ('Ni pratar om färsk mat och om mat som har blivit gammal.',
 ['Vad gör du med frukt som har blivit övermogen?', 'Var köper du fräsch frukt och grönsaker?', 'Är det vanligt att köpa dagsfärsk fisk i Japan?', 'Hur ofta går du igenom ditt kylskåp?'])
v3(113, 'farskhet-och-mognad', 'Färskhet och mognad', '{新鮮|しんせん}さと{熟|じゅく}し{具合|ぐあい}',
   'Lär dig säga om mat är färsk, mogen eller har blivit dålig, och berätta vad du gör med mat som inte går att äta längre.',
   '{食|た}べ{物|もの}が{新鮮|しんせん}か、{熟|じゅく}しているか、{悪|わる}くなったかを{言|い}い、もう{食|た}べられない{食|た}べ{物|もの}をどうするかを{話|はな}せるようになります。',
   'B1', reading, conv, tags=['vardag', 'mat', 'kylskåp'])
