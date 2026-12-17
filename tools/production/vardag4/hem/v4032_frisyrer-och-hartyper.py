import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v4 import *
reading = ('Hos frisören', [
 'Saki har bott i Göteborg i ett halvår. Hennes hår har blivit långt, och hon har bokat en tid hos frisören nära jobbet. Hon vet inte riktigt vilken frisyr hon vill ha.',
 'Frisören heter Ingrid. Hon känner på Sakis hår. – Du har en fin hårtyp, säger hon. Håret är tjockt och rakt, men lite vågigt längst ner. Det är tovigt i nacken, så Ingrid börjar med att borsta det försiktigt.',
 '– Vill du ha lugg? frågar Ingrid. Saki tänker efter. Hon hade lugg som barn, men nu vill hon inte ha det. I stället vill hon flytta benan lite åt sidan.',
 'Ingrid visar bilder på olika frisyrer. På en bild har en kvinna en lång fläta, på en annan en hårknut högt upp på huvudet. – Med långt hår kan du göra båda, säger Ingrid. Och en hästsvans när du tränar.',
 'Till sist klipper Ingrid bara några centimeter. Bredvid sitter en flicka med lockigt hår som ska klippa sig kort. Saki ser i spegeln och ler. Hon tycker om sitt nya hår.'],
 [ch('q1', 'detail', 'Vad gör Ingrid först?', ['Hon borstar håret i nacken.', 'Hon klipper luggen.', 'Hon gör en fläta.', 'Hon tvättar håret.'],
     'Det är tovigt i nacken, så Ingrid börjar med att borsta det försiktigt.', 'えり{足|あし}の{髪|かみ}がもつれているので、まずそっととかします。'),
  tf('q2', 'detail', 'Saki vill ha lugg.', False,
     'Hon hade lugg som barn, men nu vill hon inte ha det.', '{子|こ}どものころは{前髪|まえがみ}がありましたが、{今|いま}はいりません。'),
  ch('q3', 'usage', 'Vad är en bena?', ['Linjen där håret delas åt två håll', 'Hår som hänger över pannan', 'Ett band runt håret', 'Hår i små ringar'],
     'I stället vill hon flytta benan lite åt sidan.', '「bena」は{髪|かみ}が{左右|さゆう}に{分|わ}かれる{線|せん}、つまり{分|わ}け{目|め}です。'),
  ch('q4', 'inference', 'Varför säger Ingrid att Saki kan göra både fläta och hårknut?', ['Hon har långt hår.', 'Hon har lockigt hår.', 'Hon har kort hår.', 'Hon har tunt hår.'],
     '– Med långt hår kan du göra båda, säger Ingrid.', '{髪|かみ}が{長|なが}いので、{三|み}つ{編|あ}みもおだんごもできます。'),
  tf('q5', 'inference', 'Saki är nöjd med frisören.', True,
     'Hon tycker om sitt nya hår.', '{新|あたら}しい{髪型|かみがた}が{気|き}に{入|い}っているので{満足|まんぞく}しています。')])
conv = ('Ni pratar om hår och frisyrer.',
 ['Vilken frisyr har du nu? Har du haft en annan förut?', 'Vilken hårtyp har du?',
  'Hur ofta går du till frisören?', 'Vilka frisyrer är vanliga i Japan och i Sverige?'])
v4(32, 'frisyrer-och-hartyper', 'Frisyrer och hårtyper', '{髪型|かみがた}と{髪質|かみしつ}',
   'Lär dig beskriva ditt hår och säga hos frisören hur du vill ha det.',
   '{自分|じぶん}の{髪|かみ}を{説明|せつめい}し、{美容院|びよういん}でどんな{髪型|かみがた}にしたいか{伝|つた}えられるようになります。',
   'B1', reading, conv, tags=['vardag', 'utseende', 'frisör'])
