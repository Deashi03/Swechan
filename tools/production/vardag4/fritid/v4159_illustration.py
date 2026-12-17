import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v4 import *

reading = ('En räv till kaféet', [
 'Johan är illustratör och arbetar på en liten designbyrå i Göteborg. Han har ritat omslag till många barnböcker, men nu har byrån fått en ny kund: ett kafé som heter Räven.',
 'Kaféet vill ha en tydlig varumärkesidentitet. Ägaren, Karin, vill att allt ska kännas varmt och lekfullt: namnet, färgerna och logotypen. Johan föreslår en seriefigur, en liten räv med stor svans. Han ritar räven i vektorgrafik, så att den kan bli lika skarp på en stor skylt som på en liten kopp.',
 'För att se hur en räv springer tittar Johan på foton på nätet. På många bilder har räven fått rörelseoskärpa, så benen syns inte tydligt. Till sist gör han räven enkel i stället för detaljrik.',
 'När logotypen är klar gör byrån en grafisk manual. Där står vilka färger och typsnitt kaféet ska använda och hur stor räven får vara. Byrån gör också visitkort åt Karin, med räven i ena hörnet.',
 'När Johan var liten ville han bli serietecknare. – Nu har jag ändå fått göra en seriefigur, säger han och skrattar.',
 ],
 [
  ch('q1', 'detail', 'Vem är byråns nya kund?', ['Ett kafé', 'En bokhandel', 'En tidning', 'En skola'],
     'Han har ritat omslag till många barnböcker, men nu har byrån fått en ny kund: ett kafé som heter Räven.', '{新|あたら}しいお{客|きゃく}さんは「{狐|きつね}」という{名前|なまえ}のカフェです。'),
  ch('q2', 'usage', 'Varför ritar Johan räven i vektorgrafik?', ['Så att den blir skarp både stor och liten', 'Så att den blir billigare', 'Så att den får fler färger', 'Så att den ser ut som ett foto'],
     'Han ritar räven i vektorgrafik, så att den kan bli lika skarp på en stor skylt som på en liten kopp.', 'ベクターグラフィックなら、{大|おお}きな{看板|かんばん}でも{小|ちい}さなカップでも、ぼやけずにくっきり{見|み}えるからです。'),
  tf('q3', 'inference', 'Fotona på nätet visar tydligt hur räven rör benen.', False,
     'På många bilder har räven fått rörelseoskärpa, så benen syns inte tydligt.', '{多|おお}くの{写真|しゃしん}ではキツネがぶれて{写|うつ}っていて、{脚|あし}がはっきり{見|み}えません。'),
  ch('q4', 'detail', 'Vad står det i den grafiska manualen?', ['Vilka färger och typsnitt kaféet ska använda', 'Vad kaféet säljer', 'Karins telefonnummer', 'Hur man gör gott kaffe'],
     'Där står vilka färger och typsnitt kaféet ska använda och hur stor räven får vara.', 'カフェが{使|つか}う{色|いろ}と{書体|しょたい}、そしてキツネの{大|おお}きさの{決|き}まりが{書|か}いてあります。'),
  tf('q5', 'inference', 'Johan tycker om uppdraget.', True,
     '– Nu har jag ändå fått göra en seriefigur, säger han och skrattar.', '{子|こ}どものころの{夢|ゆめ}だった{漫画|まんが}のキャラクターを{作|つく}れたので、ヨハンは{笑|わら}っています。'),
 ])
conv = ('Ni pratar om logotyper, seriefigurer och bilder som företag använder.',
 ['Vilket kafé eller företag har en logotyp som du tycker om?', 'Finns det en seriefigur som du minns från när du var liten?', 'Använder du visitkort? Hur ger man visitkort i Japan?', 'Skulle du vilja arbeta på en designbyrå? Varför?'])
v4(159, 'en-logotyp-till-kafeet', 'En logotyp till kaféet', 'カフェのロゴ',
   'Lär dig berätta hur en illustratör och en designbyrå tar fram bilder och en logotyp åt ett företag, och prata om vad som gör en bild skarp, suddig, enkel eller detaljrik.',
   'イラストレーターとデザイン{事務所|じむしょ}が{会社|かいしゃ}のために{絵|え}やロゴを{作|つく}る{流|なが}れを{話|はな}し、{絵|え}がくっきりしているか、ぼやけているか、シンプルか{細|こま}かいかについて{話|はな}せるようになります。',
   'B2', reading, conv, tags=['design', 'konst', 'kultur'])
