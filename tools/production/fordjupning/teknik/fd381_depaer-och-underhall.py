import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
fix('s.depå.1', examples=[
 {'sv': 'Under kriget körde tågen varorna till en depå en bit bakom soldaterna.', 'ja': '{戦争中|せんそうちゅう}、{列車|れっしゃ}は{物資|ぶっし}を{兵士|へいし}たちの{少|すこ}し{後方|こうほう}にある{補給所|ほきゅうじょ}へ{運|はこ}びました。'},
 {'sv': 'Fienden försökte förstöra depåerna för att stoppa försörjningen.', 'ja': '{敵|てき}は{補給|ほきゅう}を{止|と}めるために{集積所|しゅうせきじょ}を{破壊|はかい}しようとしました。'}])
reading = ('Det man inte ser av tågtrafiken', [
 'För resenären börjar resan på stationen. En stor station är ofta en bytespunkt, där många byter mellan tåg, bussar och tunnelbana. Där ska det vara lätt för alla att hitta. Ledstråk, rader av plattor med streck eller prickar i marken, visar vägen för den som inte ser. Över perrongerna finns skärmtak, som skyddar mot regn och snö.',
 'Men det mesta av arbetet med tågen sker där resenärerna aldrig kommer. Efter den sista turen kör tågen till en depå, ett område med hallar och spår där de står på natten. Först kör de långsamt genom en tvätthall, där stora borstar och vatten gör dem rena. Sedan ser man över dem i verkstaden.',
 'En del som man ofta ser över är boggin. Det är delen under tåget med fyra hjul, som bär tåget och kan vrida sig när tåget kör i en böj. Hjulen och boggierna används mycket och måste kontrolleras regelbundet.',
 'Nära depån finns ofta en bangård, ett stort område med många spår och växlar bredvid varandra. Där rangerar man tågen, alltså flyttar delar av tåg mellan olika spår och sätter ihop dem på ett nytt sätt. På natten arbetar också banarbetarna, som bygger och ser över själva järnvägen, när det går färre tåg.',
 'Tunnelbanan fungerar lite annorlunda. Där finns oftast ingen kontaktledning ovanför tåget. I stället får tåget ström från en strömskena, en extra räls vid sidan av spåret. Den har ström hela tiden och är livsfarlig att röra. Därför får man aldrig gå ner på spåret, även om man har tappat något.'],
 [ch('q1', 'usage', 'Vad är en bytespunkt?', ['En plats där man byter mellan tåg, bussar och tunnelbana', 'En plats där man tvättar tåg', 'En del under tåget', 'Ett tak över perrongen'],
     'En stor station är ofta en bytespunkt, där många byter mellan tåg, bussar och tunnelbana.', '{乗|の}り{換|か}え{拠点|きょてん}とは、{列車|れっしゃ}、バス、{地下鉄|ちかてつ}の{間|あいだ}で{乗|の}り{換|か}える{場所|ばしょ}です。'),
  tf('q2', 'detail', 'Ledstråk är till för människor som inte ser.', True,
     'Ledstråk, rader av plattor med streck eller prickar i marken, visar vägen för den som inte ser.', '{点字|てんじ}ブロックは、{目|め}の{見|み}えない{人|ひと}に{道|みち}を{示|しめ}します。'),
  ch('q3', 'detail', 'Vad händer först med tåget när det kommer till depån?', ['Det tvättas', 'Det rangeras', 'Det får en ny boggi', 'Det säljs'],
     'Först kör de långsamt genom en tvätthall, där stora borstar och vatten gör dem rena.', '{車両基地|しゃりょうきち}に{着|つ}くと、まず{洗車場|せんしゃじょう}を{通|とお}ります。'),
  ch('q4', 'inference', 'Varför arbetar banarbetarna ofta på natten?', ['Då går det färre tåg', 'Då är det varmare', 'Då är depån stängd', 'Då har strömskenan ingen ström'],
     'På natten arbetar också banarbetarna, som bygger och ser över själva järnvägen, när det går färre tåg.', '{夜|よる}は{列車|れっしゃ}が{少|すく}ないので、{作業|さぎょう}がしやすいからです。'),
  tf('q5', 'inference', 'Man kan gå ner på tunnelbanans spår när tåget har gått.', False,
     'Den har ström hela tiden och är livsfarlig att röra.', '{第三軌条|だいさんきじょう}にはいつも{電気|でんき}が{流|なが}れているので、{線路|せんろ}に{降|お}りるのはとても{危険|きけん}です。')])
conv = ('Ni pratar om stationer och om arbetet bakom tågtrafiken.',
 ['Vilken station tycker du är lättast att hitta på? Varför?', 'Hur ser ledstråken ut på stationerna i Japan jämfört med i Sverige?',
  'Skulle du vilja jobba i en depå eller som banarbetare? Varför?', 'Vad tycker du är viktigast på en bra bytespunkt?'])
fd(381, 'depaer-och-underhall', 'Depåer och underhåll', '{車両基地|しゃりょうきち}と{整備|せいび}',
   'Lär dig förklara hur en station hjälper resenärerna och vad som händer med tågen i depån och på bangården när de inte kör.',
   '{駅|えき}が{利用者|りようしゃ}をどう{助|たす}けるか、そして{列車|れっしゃ}が{走|はし}っていないときに{車両基地|しゃりょうきち}や{操車場|そうしゃじょう}で{何|なに}が{行|おこな}われているかを{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['järnväg', 'underhåll'])
