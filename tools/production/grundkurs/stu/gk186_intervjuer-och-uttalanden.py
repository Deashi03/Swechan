import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from gk import *
fix('s.intervjuperson.1', explanation={
 'sv': 'Intervjupersonen är den som journalisten intervjuar, alltså den som svarar. Den som ställer frågorna är journalisten. En intervjuperson kan vara en expert, en politiker, någon som såg vad som hände eller en vanlig människa som har varit med om något.',
 'ja': '「intervjuperson」はインタビューされる{人|ひと}、つまり{答|こた}える{人|ひと}のことです。{質問|しつもん}をするのは{記者|きしゃ}です。{専門家|せんもんか}、{政治家|せいじか}、{出来事|できごと}を{見|み}た{人|ひと}、{何|なに}かを{経験|けいけん}したふつうの{人|ひと}などが{取材対象者|しゅざいたいしょうしゃ}になります。'})
reading = ('Fabriken stänger', [
 'En tisdag får redaktionen ett pressmeddelande från ett stort företag. Företaget skriver att det ska stänga sin fabrik i staden. Tvåhundra personer förlorar sina jobb.',
 'Reportern Anna ringer till företaget. Hon får prata med en presstalesperson, men han vill inte uttala sig om mer än det som står i pressmeddelandet. – Ingen kommentar, säger han när Anna frågar om chefen har vetat om det länge.',
 'Anna åker till fabriken. Där gör hon en intervju med en kvinna som har arbetat där i tjugo år. Intervjupersonen är arg och ledsen. – Vi fick veta det i dag, samtidigt som ni, säger hon.',
 'Senare på dagen kommer kommunen med ett uttalande. Kommunen lovar att hjälpa dem som förlorar sina jobb. Nu har Anna flera sidor av saken, och tidningen slår upp nyheten på förstasidan.',
 'Före publiceringen läser redaktören texten noga. Hon hittar ett faktafel: Anna har skrivit att trehundra personer förlorar jobbet, men i pressmeddelandet står det tvåhundra. Anna rättar texten.'],
 [ch('q1', 'detail', 'Hur får redaktionen veta att fabriken ska stänga?', ['Genom ett pressmeddelande', 'Genom en intervju', 'Genom ett nyhetstips', 'Genom en löpsedel'],
     'En tisdag får redaktionen ett pressmeddelande från ett stort företag.', '{会社|かいしゃ}からのプレスリリースで{知|し}ります。'),
  ch('q2', 'usage', 'Vad menar presstalespersonen när han säger ”Ingen kommentar”?', ['Att han inte vill svara på frågan', 'Att han inte förstår frågan', 'Att han håller med Anna', 'Att han ska ringa senare'],
     '– Ingen kommentar, säger han när Anna frågar om chefen har vetat om det länge.', '「ノーコメント」は、その{質問|しつもん}には{答|こた}えたくないという{意味|いみ}です。'),
  tf('q3', 'detail', 'Intervjupersonen fick veta om fabriken före journalisterna.', False,
     '– Vi fick veta det i dag, samtidigt som ni, säger hon.', '{彼女|かのじょ}たちも{記者|きしゃ}と{同|おな}じ{日|ひ}に{知|し}りました。'),
  tf('q4', 'inference', 'Tidningen tycker att nyheten är viktig.', True,
     'Nu har Anna flera sidor av saken, och tidningen slår upp nyheten på förstasidan.', '{新聞|しんぶん}はそのニュースを{一面|いちめん}で{大|おお}きく{取|と}り{上|あ}げるので、{大事|だいじ}だと{考|かんが}えています。'),
  ch('q5', 'usage', 'Vilket faktafel hittar redaktören?', ['Fel antal personer', 'Fel namn på företaget', 'Fel dag', 'Fel stad'],
     'Hon hittar ett faktafel: Anna har skrivit att trehundra personer förlorar jobbet, men i pressmeddelandet står det tvåhundra.', '{仕事|しごと}を{失|うしな}う{人|ひと}の{数|かず}が{間違|まちが}っていました。')])
conv = ('Ni pratar om intervjuer och om hur företag och myndigheter talar med medierna.',
 ['Har du någon gång blivit intervjuad? Hur kändes det?', 'Varför säger människor ”ingen kommentar” till journalister?',
  'Vad är skillnaden mellan ett pressmeddelande och en nyhetsartikel?', 'Vad ska en tidning göra när den har publicerat ett faktafel?'])
gk(186, 'intervjuer-och-uttalanden', 'Intervjuer och uttalanden', 'インタビューと{声明|せいめい}',
   'Lär dig hur journalister får information från människor, företag och myndigheter, och varför de inte bara kan lita på det som de får.',
   '{記者|きしゃ}が{人|ひと}や{会社|かいしゃ}、{役所|やくしょ}からどのように{情報|じょうほう}を{得|え}るのか、そしてなぜ{受|う}け{取|と}った{情報|じょうほう}をそのまま{信|しん}じてはいけないのかを{学|まな}びます。',
   'B2', reading, conv, tags=['medier', 'nyheter', 'journalistik'])
