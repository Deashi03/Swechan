import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v4 import *
fix('s.landskapsblomma.1',
    examples=[{'sv': 'Prästkragen är Skånes landskapsblomma.', 'ja': 'フランスギクはスコーネ{地方|ちほう}の{花|はな}です。'},
              {'sv': 'Vilken är din landskapsblomma?', 'ja': 'あなたの{地方|ちほう}の{花|はな}は{何|なん}ですか。'}])
fix('s.naturläkemedel.1',
    examples=[{'sv': 'Hon köpte ett naturläkemedel mot sin förkylning.', 'ja': '{彼女|かのじょ}は{風邪|かぜ}のために{自然|しぜん}{由来|ゆらい}の{医薬品|いやくひん}を{買|か}いました。'},
              {'sv': 'Läs alltid på förpackningen innan du tar ett naturläkemedel.', 'ja': '{自然|しぜん}{由来|ゆらい}の{医薬品|いやくひん}を{飲|の}む{前|まえ}に、かならず{箱|はこ}の{説明|せつめい}を{読|よ}んでください。'}])
fix('s.backsippa.1',
    defSv='En vårblomma med stora lila blommor och mjuka håriga blad. Den är sällsynt, och i hela Sverige är det förbjudet att plocka den.',
    defJa='{大|おお}きな{紫|むらさき}の{花|はな}と、やわらかい{毛|け}におおわれた{葉|は}をもつ{春|はる}の{花|はな}。めずらしく、スウェーデン{全土|ぜんど}で{摘|つ}むことが{禁止|きんし}されている。',
    examples=[{'sv': 'På den torra backen hittade vi en backsippa.', 'ja': '{乾|かわ}いた{斜面|しゃめん}で、セイヨウオキナグサを{見|み}つけました。'},
              {'sv': 'Backsipporna är skyddade, så man får inte plocka dem.', 'ja': 'セイヨウオキナグサは{保護|ほご}されているので、{摘|つ}んではいけません。'}],
    explanation={'sv': 'Backsippan växer på torra, soliga backar i södra Sverige. Hela växten är täckt av mjuka hår, som skyddar den mot kyla. Den har blivit ovanlig, och därför är den skyddad: man får inte plocka den eller gräva upp den.',
                 'ja': 'セイヨウオキナグサは、スウェーデン{南部|なんぶ}の{乾|かわ}いた{日当|ひあ}たりのよい{斜面|しゃめん}に{生|は}えます。{植物|しょくぶつ}{全体|ぜんたい}がやわらかい{毛|け}におおわれていて、{寒|さむ}さから{身|み}を{守|まも}ります。{数|かず}が{減|へ}ったため{保護|ほご}されていて、{摘|つ}んだり{掘|ほ}り{起|お}こしたりしてはいけません。'})
reading = ('Midsommar hos Annas familj', [
 'Kenta firade midsommar hos sin kollega Anna och hennes familj i Skåne. På förmiddagen gick de ut på ängen och plockade blommor. Sedan satt alla i gräset och band blomsterkransar.',
 '– Prästkragen är Skånes landskapsblomma, sa Annas mamma. Kenta berättade att varje prefektur i Japan också har en egen blomma. Annas mamma visade en bild från maj: en backsippa på en torr backe. – Den är sällsynt, så man får inte plocka den, sa hon.',
 'På kvällen plockade Annas dotter sju sorters blommor. Hon fick inte säga något medan hon plockade. Sedan skulle hon lägga dem under kudden, för då drömmer man om den man ska gifta sig med.',
 'Nästa morgon hade blommorna i kransarna börjat vissna. Kenta hade ont i halsen efter den kalla natten. Annas mamma kokade örtte på timjan och gav honom honung. – Det är en gammal huskur, sa hon. Om det inte hjälper kan du köpa ett naturläkemedel, men läs först på förpackningen.',
 'Innan Kenta åkte hem hjälpte han Annas pappa i skogen. De lade granris på stigen där marken var blöt. – I april tar jag sav från björkarna och dricker den, sa pappan. Den smakar nästan som vatten.'],
 [ch('q1', 'detail', 'Vilken blomma är Skånes landskapsblomma enligt Annas mamma?', ['Prästkragen', 'Backsippan', 'Timjan', 'Björken'],
     '– Prästkragen är Skånes landskapsblomma, sa Annas mamma.', 'アンナのお{母|かあ}さんによると、スコーネ{地方|ちほう}の{花|はな}はフランスギクです。'),
  ch('q2', 'usage', 'Varför får man inte plocka backsippan?', ['Den är sällsynt', 'Den är giftig', 'Den luktar illa', 'Den vissnar direkt'],
     '– Den är sällsynt, så man får inte plocka den, sa hon.', 'セイヨウオキナグサはめずらしいので、{摘|つ}んではいけません。'),
  ch('q3', 'detail', 'Vad skulle Annas dotter göra med de sju sorters blommorna?', ['Lägga dem under kudden', 'Koka örtte av dem', 'Sätta dem i en vas', 'Ge dem till Kenta'],
     'Sedan skulle hon lägga dem under kudden, för då drömmer man om den man ska gifta sig med.', '{枕|まくら}の{下|した}に{置|お}くと、{結婚|けっこん}する{相手|あいて}の{夢|ゆめ}を{見|み}るといわれています。'),
  tf('q4', 'inference', 'Annas mamma tycker att man ska vara försiktig när man tar naturläkemedel.', True,
     'Om det inte hjälper kan du köpa ett naturläkemedel, men läs först på förpackningen.', 'お{母|かあ}さんは、{自然|しぜん}{由来|ゆらい}の{医薬品|いやくひん}を{飲|の}む{前|まえ}に{箱|はこ}の{説明|せつめい}を{読|よ}むように{言|い}っています。{注意|ちゅうい}が{必要|ひつよう}だと{考|かんが}えているのです。'),
  tf('q5', 'detail', 'Blommorna i kransarna var fina i flera dagar.', False,
     'Nästa morgon hade blommorna i kransarna börjat vissna.', '{次|つぎ}の{朝|あさ}には、{花冠|はなかんむり}の{花|はな}はもうしおれ{始|はじ}めていました。')])
conv = ('Ni pratar om blommor, traditioner och gamla huskurer.',
 ['Har du firat midsommar i Sverige? Vad gjorde ni?', 'Vilken blomma är symbol för din prefektur eller stad?',
  'Vilka huskurer använder man i din familj när någon är förkyld?', 'Dricker du örtte? Vilket tycker du bäst om?'])
v4(114, 'midsommarblommor-och-huskurer', 'Midsommarblommor och huskurer', '{夏至祭|げしさい}の{花|はな}と{民間療法|みんかんりょうほう}',
   'Lär dig berätta om svenska traditioner med blommor på midsommar och om gamla och nya sätt att använda växter när man är sjuk.',
   'スウェーデンの{夏至祭|げしさい}の{花|はな}にまつわる{習慣|しゅうかん}や、{体調|たいちょう}が{悪|わる}いときに{植物|しょくぶつ}を{使|つか}う{昔|むかし}と{今|いま}の{方法|ほうほう}について{話|はな}せるようになります。',
   'B2', reading, conv, tags=['natur', 'blommor', 'midsommar', 'växter'],
   factSources=[('Prästkragen är Skånes landskapsblomma.', 'Nationalencyklopedin, ”landskapsblomma”', 'aldrig'),
                ('Backsippan är fridlyst i hela Sverige.', 'Naturvårdsverket, fridlysta arter', 'årligen'),
                ('Enligt en gammal midsommartradition plockar man under tystnad sju sorters blommor och lägger dem under kudden för att drömma om sin blivande make eller maka.', 'Nordiska museet, ”Midsommar”', 'aldrig')])
