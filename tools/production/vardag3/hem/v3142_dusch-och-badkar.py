import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v3 import *

reading = ('Yuki saknar sitt bad', [
 'Hemma i Japan badar Yuki varje kväll. I Sverige duschar de flesta i stället, och i Yukis lilla lägenhet finns inget badkar. Badrummet har bara en duschkabin.',
 'Duschen är inte heller bra. Vattentrycket är svagt, och det kommer nästan inget vatten ur duschmunstycket. En morgon tar varmvattnet slut mitt i duschen. – Vilken kalldusch! skriker Yuki.',
 'Hon skriver till sin hyresvärd. Två dagar senare kommer en man och byter duschmunstycket. Nu är vattentrycket mycket bättre.',
 'I helgen bjuder Karin hem Yuki. Karin bor i ett gammalt hus med ett stort badkar i badrummet. Det finns inget glas runt det, bara ett duschdraperi med blå fiskar. – Dra för duschdraperiet om du duschar, säger Karin, annars blir golvet blött.',
 'Men Yuki vill bada. Karin fyller badkaret med varmt vatten och lite tvål, så att det blir ett skumbad. Yuki ligger i vattnet länge och blundar. – Nu känns det som hemma, säger hon. – Kom hit och bada när du vill, säger Karin.'],
 [ch('q1', 'detail', 'Vad finns i Yukis badrum?', ['En duschkabin', 'Ett stort badkar', 'Ett duschdraperi med fiskar', 'En bastu'],
     'Badrummet har bara en duschkabin.', 'ユキのバスルームにはシャワーブースしかありません。'),
  ch('q2', 'usage', 'Varför säger Yuki ”Vilken kalldusch!”?', ['Varmvattnet tog slut, och vattnet blev kallt.', 'Hon tycker om kallt vatten.', 'Hon har varit i bastun.', 'Hyresvärden kom för tidigt.'],
     'En morgon tar varmvattnet slut mitt i duschen.', 'シャワーの{途中|とちゅう}でお{湯|ゆ}がなくなり、{冷|つめ}たい{水|みず}になったからです。'),
  tf('q3', 'detail', 'Mannen byter duschmunstycket i Yukis badrum.', True,
     'Två dagar senare kommer en man och byter duschmunstycket.', '2{日|ふつか}{後|ご}、{男|おとこ}の{人|ひと}が{来|き}てシャワーヘッドを{交換|こうかん}します。'),
  tf('q4', 'detail', 'Det finns glas runt Karins badkar.', False,
     'Det finns inget glas runt det, bara ett duschdraperi med blå fiskar.', 'カーリンのバスタブにはガラスの{囲|かこ}いがなく、シャワーカーテンだけです。'),
  ch('q5', 'inference', 'Hur mår Yuki i skumbadet?', ['Hon mår bra och känner sig som hemma.', 'Hon fryser.', 'Hon vill gå hem.', 'Hon tycker att vattnet är för varmt.'],
     '– Nu känns det som hemma, säger hon.', 'ユキは「{家|いえ}にいるみたい」と{言|い}っているので、くつろいでいます。')])
conv = ('Ni pratar om att duscha och bada.',
 ['Duschar eller badar du oftast? När på dagen?', 'Hur ser ett vanligt badrum ut i Japan och i Sverige?', 'Har du varit med om att varmvattnet tog slut? Vad gjorde du?', 'Har du badat i en japansk onsen eller i en svensk bastu?'])
v3(142, 'dusch-och-badkar', 'Dusch och badkar', 'シャワーとバスタブ',
   'Lär dig prata om att duscha och bada, beskriva vad som finns i ett badrum och berätta när något inte fungerar, till exempel varmvattnet.',
   'シャワーやお{風呂|ふろ}について{話|はな}し、バスルームにあるものを{説明|せつめい}して、お{湯|ゆ}が{出|で}ないなど{調子|ちょうし}が{悪|わる}いときに{伝|つた}えられるようになります。',
   'B1', reading, conv, tags=['vardag', 'hemmet', 'badrum'])
