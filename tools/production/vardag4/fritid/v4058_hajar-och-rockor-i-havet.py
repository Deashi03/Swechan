import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v4 import *
fix('s.haj.1',
    defSv='En stor fisk med vassa tänder och en stark kropp. Många hajar jagar och äter andra fiskar.',
    defJa='{鋭|するど}い{歯|は}と{力強|ちからづよ}い{体|からだ}をもつ{大|おお}きな{魚|さかな}。{多|おお}くはほかの{魚|さかな}を{捕|つか}まえて{食|た}べる。')
reading = ('Hajar – farliga eller i fara?', [
 'Hajar och rockor är broskfiskar. Det betyder att deras skelett inte är av ben, som hos de flesta fiskar, utan av brosk. Det finns över 500 sorters hajar i världen, och ännu fler sorters rockor.',
 'Många hajar jagar fisk eller andra djur. De känner lukten av ett byte på långt håll. En haj har flera tandrader. När en tand går sönder eller faller ut, kommer en ny tand fram bakifrån. Vithajen kan bli sex meter lång. Hammarhajen har ett brett huvud med ögonen längst ut på sidorna.',
 'De största hajarna är inte farliga alls. Valhajen är världens största fisk och kan bli mer än tolv meter lång, men den äter bara plankton. Det gör också brugden, som ibland syns vid västkusten. Där lever också den lilla pigghajen. Förr fiskade man mycket pigghaj, och i dag finns det mycket få kvar i svenska vatten.',
 'Rockorna är platta och simmar som om de flög. Stingrockan har en giftig gadd på stjärten, men den använder den bara när den blir rädd. Den största rockan kan bli sju meter bred. I Västerhavet lever knaggrockan, som har vassa taggar på ryggen.',
 'Hajar angriper ibland människor, men det är mycket ovanligt. I hela världen dödar hajar bara några få människor varje år. Människor dödar däremot omkring hundra miljoner hajar varje år. Mer än en tredjedel av alla sorters hajar och rockor är i dag hotade.'],
 [ch('q1', 'detail', 'Vad är skelettet hos hajar och rockor gjort av?', ['Brosk', 'Ben', 'Sten', 'Skal'],
     '… deras skelett inte är av ben, som hos de flesta fiskar, utan av brosk.', 'サメやエイの{骨格|こっかく}は{軟骨|なんこつ}でできています。'),
  ch('q2', 'usage', 'Vad betyder det att en haj har flera tandrader?', ['Den har många rader med tänder bakom varandra.', 'Den har bara en tand.', 'Den har tänder på ryggen.', 'Den tappar aldrig några tänder.'],
     'En haj har flera tandrader.', '「tandrad」は{横|よこ}に{並|なら}んだ{歯|は}の{列|れつ}です。サメには{歯|は}の{列|れつ}が{何列|なんれつ}もあります。'),
  tf('q3', 'detail', 'Valhajen är farlig för människor eftersom den är så stor.', False,
     'Valhajen är världens största fisk … men den äter bara plankton.', 'ジンベエザメはプランクトンしか{食|た}べないので、{危険|きけん}ではありません。'),
  ch('q4', 'detail', 'När använder stingrockan sin gadd?', ['När den blir rädd', 'När den jagar', 'När den simmar fort', 'När den äter plankton'],
     '… men den använder den bara när den blir rädd.', '{怖|こわ}がったときだけ{使|つか}います。'),
  tf('q5', 'inference', 'Människor är farligare för hajar än hajar är för människor.', True,
     'I hela världen dödar hajar bara några få människor varje år. Människor dödar däremot omkring hundra miljoner hajar varje år.', '{人間|にんげん}のほうがずっと{多|おお}くのサメを{殺|ころ}しています。')])
conv = ('Ni pratar om hajar och rockor och om hur människor ser på dem.',
 ['Är du rädd för hajar? Varför eller varför inte?', 'Har du sett en haj eller en rocka i ett akvarium eller i havet?', 'Varför tror du att många människor är rädda för hajar?', 'Vad kan man göra för att skydda hajar och rockor?'])
v4(58, 'hajar-och-rockor-i-havet', 'Hajar och rockor', 'サメとエイ',
   'Lär dig beskriva hajar och rockor, hur de jagar och äter, och diskutera om det är vi eller hajarna som är farliga.',
   'サメやエイの{特徴|とくちょう}や、{狩|か}りや{食|た}べ{方|かた}を{説明|せつめい}できるようになり、{危険|きけん}なのは{人間|にんげん}なのかサメなのかを{話|はな}し{合|あ}います。',
   'B1', reading, conv, tags=['vardag', 'fritid', 'natur'],
   factSources=[('Hajar och rockor är broskfiskar (Chondrichthyes) med ett skelett av brosk; det finns drygt 500 beskrivna hajarter och fler än 600 arter rockor.', 'Encyclopaedia Britannica, ”chondrichthyan”; Nationalencyklopedin, ”hajar”', 'aldrig'), ('Hajarnas tänder sitter i flera rader och ersätts löpande bakifrån. Vithajen kan bli omkring sex meter lång, och hammarhajarna har ögonen ytterst på det breda huvudet.', 'Encyclopaedia Britannica, ”shark”, ”white shark”, ”hammerhead shark”', 'aldrig'), ('Valhajen är världens största fisk; den kan bli mer än 12 meter lång och lever av plankton. Brugden är också planktonätare och ses ibland i Skagerrak och Kattegatt.', 'Encyclopaedia Britannica, ”whale shark”; SLU Artdatabanken, ”brugd”', 'aldrig'), ('Pigghajen fiskades hårt i Nordostatlanten och har blivit mycket sällsynt i svenska vatten; den bedömdes som akut hotad (CR) i Sveriges rödlista 2020.', 'SLU Artdatabanken, ”Rödlistade arter i Sverige 2020”; Havs- och vattenmyndigheten', 'årligen'), ('Stingrockor har en giftig tagg på stjärten som främst används i försvar. Jättemantan (Mobula birostris) kan få ett vingspann på omkring sju meter. Knaggrockan har taggar på ryggen och lever på botten i Västerhavet.', 'Encyclopaedia Britannica, ”stingray”, ”manta ray”; SLU Artdatabanken, ”knaggrocka”', 'aldrig'), ('Oprovocerade hajattacker dödar i genomsnitt några få (omkring 5–10) människor per år i världen, medan människor beräknas döda omkring 100 miljoner hajar per år.', 'International Shark Attack File, Florida Museum of Natural History; Worm m.fl., Marine Policy 2013', 'årligen'), ('Omkring 37 procent av världens hajar och rockor bedöms vara hotade enligt IUCN:s kriterier.', 'Dulvy m.fl., Current Biology 2021; IUCN', 'årligen')])
