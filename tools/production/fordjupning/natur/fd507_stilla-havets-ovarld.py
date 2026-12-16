import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
reading = ('Tusentals öar i det största havet', [
 'Stilla havet är det största havet på jorden. Det är större än alla kontinenter tillsammans. I havet ligger tusentals öar, och tillsammans med Australien och Nya Zeeland kallas området Oceanien. Öarna brukar delas in i tre grupper: Melanesien, Mikronesien och Polynesien.',
 'Melanesien ligger norr och öster om Australien. Det största landet där är Papua Nya Guinea, på den östra delen av den stora ön Nya Guinea. Landet har höga berg och tät regnskog, och där talar man över 800 olika språk, fler än i något annat land. Mikronesien ligger längre norrut, de flesta öarna norr om ekvatorn. Där finns tusentals små öar.',
 'Polynesien är en stor triangel mellan Hawaii, Nya Zeeland och Påskön. Människorna där var skickliga sjömän som hittade vägen mellan öarna med hjälp av stjärnorna, vågorna och fåglarna. Maorierna, Nya Zeelands urfolk, kom till öarna från Polynesien för omkring 700 år sedan.',
 'Många öar i Stilla havet är vulkaner, men andra är korallöar. En korallö har bildats av ett korallrev och är låg och platt, med vit sand. Ofta ligger korallrevet som en ring runt en grund lagun.',
 'För de låglänta öarna är havsnivåhöjningen ett stort hot. På vissa öar ligger nästan all mark bara ett par meter över havet. När havet stiger, kommer saltvatten in i brunnarna, och vid storm kan vågorna gå över hela ön. Öarna drabbas också av cykloner, som bildas över det varma havet och kan förstöra hus och odlingar på några timmar. Därför har några länder redan börjat planera för att en del av befolkningen kan behöva flytta.'],
 [ch('q1', 'detail', 'Vilka tre grupper brukar man dela in öarna i Stilla havet i?', ['Melanesien, Mikronesien och Polynesien', 'Australien, Nya Zeeland och Hawaii', 'Nordön, Sydön och Påskön', 'Asien, Amerika och Oceanien'],
     'Öarna brukar delas in i tre grupper: Melanesien, Mikronesien och Polynesien.', '{島|しま}じまはふつう、メラネシア、ミクロネシア、ポリネシアの3つに{分|わ}けられます。'),
  tf('q2', 'detail', 'I Papua Nya Guinea talar man över 800 språk.', True,
     'Landet har höga berg och tät regnskog, och där talar man över 800 olika språk, fler än i något annat land.', 'パプアニューギニアでは800{以上|いじょう}の{言語|げんご}が{話|はな}されています。'),
  ch('q3', 'usage', 'Hur hittade sjömännen i Polynesien vägen?', ['Med hjälp av stjärnorna, vågorna och fåglarna', 'Med kartor från Europa', 'Med hjälp av cykloner', 'De följde korallrev'],
     'Människorna där var skickliga sjömän som hittade vägen mellan öarna med hjälp av stjärnorna, vågorna och fåglarna.', 'ポリネシアの{人々|ひとびと}は、{星|ほし}や{波|なみ}や{鳥|とり}を{手|て}がかりに{島|しま}から{島|しま}へ{航海|こうかい}しました。'),
  ch('q4', 'inference', 'Varför är havsnivåhöjningen särskilt farlig för korallöar?', ['De är låga och platta', 'De är vulkaner', 'De ligger långt från ekvatorn', 'Det bor inga människor där'],
     'På vissa öar ligger nästan all mark bara ett par meter över havet.', 'サンゴ{島|しょう}は{低|ひく}くて{平|たい}らで、{土地|とち}のほとんどが{海面|かいめん}から{数|すう}メートルしかありません。'),
  tf('q5', 'detail', 'Cykloner bildas över kallt hav.', False,
     'Öarna drabbas också av cykloner, som bildas över det varma havet och kan förstöra hus och odlingar på några timmar.', 'サイクロンは{暖|あたた}かい{海|うみ}の{上|うえ}でできます。')])
conv = ('Ni pratar om öarna i Stilla havet.',
 ['Vilken ö i Stilla havet skulle du vilja besöka?', 'Vilka öar i Stilla havet har en historisk koppling till Japan?',
  'Vad borde rika länder göra för de låglänta öarna?', 'Hur tror du att det är att bo på en liten korallö?'])
fd(507, 'stilla-havets-ovarld', 'Stilla havets övärld', '{太平洋|たいへいよう}の{島|しま}じま',
   'Lär dig beskriva öarna i Stilla havet, deras folk och natur, och förklara varför havsnivåhöjningen hotar de låglänta öarna.',
   '{太平洋|たいへいよう}の{島|しま}じまとそこに{住|す}む{人々|ひとびと}や{自然|しぜん}を{説明|せつめい}し、なぜ{海面上昇|かいめんじょうしょう}が{低|ひく}い{島|しま}を{脅|おびや}かすのかを{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['geografi', 'Oceanien'])
