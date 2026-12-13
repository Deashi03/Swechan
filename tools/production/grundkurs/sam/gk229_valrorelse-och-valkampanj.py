import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from gk import *
fix('s.valrörelse.1', explanation={
    'sv': 'Valrörelsen är hela tiden före ett val, när partierna syns överallt: på gatan, på tv och i sociala medier. Man säger att valrörelsen börjar. Ordet handlar om alla partier tillsammans, inte om ett enda parti.',
    'ja': '「valrörelse」は{選挙前|せんきょまえ}の{期間|きかん}{全体|ぜんたい}で、{街|まち}やテレビ、SNSのあちこちで{政党|せいとう}が{目|め}に{入|はい}る{時期|じき}です。「valrörelsen börjar（{選挙戦|せんきょせん}が{始|はじ}まる）」のように{使|つか}います。{一|ひと}つの{党|とう}ではなく、すべての{党|とう}の{活動|かつどう}をまとめて{指|さ}します。'})
fix('s.budskap.1', explanation={
    'sv': 'Ett budskap är det man vill att andra ska förstå och komma ihåg. Det kan vara en kort mening i reklam eller tanken bakom en bok. Ett bra budskap är enkelt och tydligt.',
    'ja': '{他|ほか}の{人|ひと}に{分|わ}かってほしい、{覚|おぼ}えてほしいことです。{広告|こうこく}の{短|みじか}い{一文|いちぶん}のこともあれば、{本|ほん}に{込|こ}められた{考|かんが}えのこともあります。よいメッセージは{簡単|かんたん}で{分|わ}かりやすいものです。'})

fix('s.flygblad.1', examples=[
 {'sv': 'En kandidat gav mig ett flygblad på torget.', 'ja': '{広場|ひろば}で{候補者|こうほしゃ}がビラをくれました。'}])
reading = ('Sara blir förstagångsväljare', [
 'Sara fyllde 18 år i våras. I september ska hon rösta för första gången, och hon är en av många förstagångsväljare. Nu i augusti har valrörelsen börjat på riktigt.',
 'På väg till skolan ser Sara valaffischer på varje gata. På torget står partierna vid små bord. Där delar de ut flygblad och pratar med väljare. Varje parti har ett kort budskap och flera vallöften.',
 'Sara bor granne med Johan. Han kandiderar för första gången och är en av kandidaterna på sitt partis lista. Varje kväll kampanjar han. Han går från dörr till dörr och frågar människor vad de tycker är viktigt.',
 'Johan säger att skolan och vården är de stora valfrågorna i år. – Men det är svårt att övertyga människor som redan har bestämt sig, säger han.',
 'På fredag ska Sara titta på en debatt på tv med sin pappa. Hon vill höra vad politikerna säger innan hon bestämmer sig. – En bra valkampanj handlar inte bara om fina ord, säger pappa. Den handlar också om att lyssna.'],
 [ch('q1', 'detail', 'Vad gör partierna på torget?', ['De delar ut flygblad och pratar med väljare', 'De räknar röster', 'De säljer kläder', 'De har lektioner för barn'],
     'Där delar de ut flygblad och pratar med väljare.', '{広場|ひろば}では、{政党|せいとう}がビラを{配|くば}り、{有権者|ゆうけんしゃ}と{話|はな}しています。'),
  ch('q2', 'usage', 'Hur kampanjar Johan varje kväll?', ['Han går från dörr till dörr och frågar människor', 'Han tittar på debatter på tv', 'Han sätter upp valaffischer', 'Han skriver vallöften'],
     'Han går från dörr till dörr och frågar människor vad de tycker är viktigt.', 'ヨハンは{一軒|いっけん}ずつ{家|いえ}を{回|まわ}って、{何|なに}が{大切|たいせつ}だと{思|おも}うか{人々|ひとびと}に{聞|き}いています。'),
  ch('q3', 'inference', 'Vad tycker Saras pappa är viktigt i en valkampanj?', ['Att lyssna på människor', 'Fina ord', 'Många valaffischer', 'Ett kort budskap'],
     'Den handlar också om att lyssna.', 'お{父|とう}さんは、よい{選挙運動|せんきょうんどう}とは{人|ひと}の{話|はなし}を{聞|き}くことでもあると{言|い}っています。'),
  tf('q4', 'detail', 'Sara har röstat i ett val tidigare.', False,
     'I september ska hon rösta för första gången, och hon är en av många förstagångsväljare.', 'サラは9{月|がつ}に{初|はじ}めて{投票|とうひょう}します。'),
  tf('q5', 'inference', 'Johan tycker att det är lätt att övertyga alla väljare.', False,
     '– Men det är svårt att övertyga människor som redan har bestämt sig, säger han.', 'ヨハンは、もう{決|き}めてしまった{人|ひと}を{説得|せっとく}するのは{難|むずか}しいと{言|い}っています。')])
conv = ('Ni pratar om valrörelser i Sverige och i Japan.',
 ['Hur kampanjar partierna i Japan? Är det likt Sverige?', 'Vilka valfrågor är viktigast för dig?',
  'Kommer du ihåg ett vallöfte som ett parti inte höll?', 'Vad skulle få dig att läsa ett flygblad från ett parti?'])
gk(229, 'valrorelse-och-valkampanj', 'Valrörelse och valkampanj', '{選挙戦|せんきょせん}と{選挙運動|せんきょうんどう}',
   'Lär dig berätta om hur partier och kandidater försöker vinna väljare före ett val, och hur man som ny väljare kan tänka.',
   '{選挙|せんきょ}の{前|まえ}に{政党|せいとう}や{候補者|こうほしゃ}がどのように{有権者|ゆうけんしゃ}の{支持|しじ}を{得|え}ようとするのか、そして{初|はじ}めて{投票|とうひょう}する{人|ひと}がどう{考|かんが}えればよいのかを{話|はな}せるようになります。',
   'B1', reading, conv, tags=['politik', 'val'],
   factSources=[('Rösträtt i riksdagsval har svenska medborgare som har fyllt 18 år senast på valdagen; ordinarie val hålls i september vart fjärde år.', 'Regeringsformen 3 kap. 3–4 §§ (riksdagen.se)', 'årligen')])
