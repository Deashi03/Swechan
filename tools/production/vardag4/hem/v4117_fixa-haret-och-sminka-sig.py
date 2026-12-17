import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v4 import *
fix('s.sminka-sig.1', defSv='Måla sitt ansikte med färg, till exempel runt ögonen och på munnen, för att se finare ut.',
    defJa='{目|め}のまわりや{口|くち}などに{色|いろ}をつけて、{自分|じぶん}の{顔|かお}をきれいに{見|み}せる。')
fix('s.osminkad.1', defSv='Som inte har sminkat sig.', defJa='{化粧|けしょう}をしていない。',
    explanation={'sv': 'Osminkad betyder att man inte har sminkat sig. Man kan säga att någon går osminkad till jobbet. I Sverige är det vanligt och helt normalt att gå osminkad.',
                 'ja': '「osminkad」は{化粧|けしょう}をしていないという{意味|いみ}です。「{化粧|けしょう}をしないで{仕事|しごと}に{行|い}く」と{言|い}えます。スウェーデンではそれがよくあることで、まったく{普通|ふつう}です。'})
fix('s.kosmetika.1', defSv='Saker som man sminkar sig med och andra produkter för hud och hår.',
    defJa='{化粧|けしょう}に{使|つか}うものや、{肌|はだ}・{髪|かみ}のための{製品|せいひん}。',
    explanation={'sv': 'Kosmetika är ett gemensamt ord för det man sminkar sig med och andra produkter för hud, hår och naglar, till exempel krämer. Ordet är lite formellt; i vardagen säger man oftare vad saken heter.',
                 'ja': '「kosmetika」は、{化粧|けしょう}に{使|つか}うものや、クリームなど{肌|はだ}・{髪|かみ}・{爪|つめ}のための{製品|せいひん}をまとめた{言葉|ことば}です。{少|すこ}し{改|あらた}まった{言葉|ことば}で、ふだんはそれぞれの{製品|せいひん}の{名前|なまえ}で{言|い}うことが{多|おお}いです。'})
reading = ('Framför spegeln', [
 'Sara vaknar för sent. Hon har ingen tid att tvätta håret, så hon sprayar lite torrschampo i det i stället. Sedan borstar hon håret, och det ser renare ut.',
 'Hon tittar i spegeln och ser lite mjäll på den svarta tröjan. – Jag måste köpa ett nytt schampo, tänker hon. Hon tar på sig en ljus tröja i stället.',
 'Sara delar lägenhet med Ida, som redan står i badrummet med hårtorken. Ida har klippt sig kort och formar luggen med lite hårvax. Till sist sprayar hon hårspray över alltihop.',
 'Sara har nya ljusa slingor i det bruna håret. Hon tycker att de är fina, så hon låter håret hänga fritt.',
 'Nu borde hon sminka sig. Men det tar för lång tid, så i dag går hon osminkad. – Det är helt okej, säger Ida. Det gör många på jobbet.',
 'På kvällen ska de på fest. Då har Sara mer tid. Hon tar fram sin låda med kosmetika och sätter sig framför spegeln i lugn och ro.'],
 [ch('q1', 'detail', 'Varför använder Sara torrschampo?', ['Hon har inte tid att tvätta håret.', 'Hon har mjäll.', 'Hon vill forma luggen.', 'Hennes hår är för torrt.'],
     'Hon har ingen tid att tvätta håret, så hon sprayar lite torrschampo i det i stället.', '{髪|かみ}を{洗|あら}う{時間|じかん}がないので、{代|か}わりにドライシャンプーをスプレーします。'),
  tf('q2', 'inference', 'Sara vill byta schampo.', True,
     '– Jag måste köpa ett nytt schampo, tänker hon.', '{黒|くろ}いセーターにふけが{見|み}えたので、{新|あたら}しいシャンプーを{買|か}おうと{思|おも}っています。'),
  ch('q3', 'usage', 'Vad betyder det att Sara har slingor i håret?', ['Delar av håret har en annan färg.', 'Håret är mycket lockigt.', 'Håret är uppsatt.', 'Håret är mycket kort.'],
     'Sara har nya ljusa slingor i det bruna håret.', '「slingor」は、{髪|かみ}の{一部|いちぶ}を{違|ちが}う{色|いろ}に{染|そ}めたメッシュのことです。サラの{茶色|ちゃいろ}の{髪|かみ}には{明|あか}るいメッシュがあります。'),
  tf('q4', 'detail', 'Sara sminkar sig på morgonen.', False,
     'Men det tar för lång tid, så i dag går hon osminkad.', '{化粧|けしょう}をすると{時間|じかん}がかかりすぎるので、{今日|きょう}はすっぴんで{出|で}かけます。'),
  ch('q5', 'detail', 'Vad gör Ida sist?', ['Hon sprayar hårspray över håret.', 'Hon sminkar sig.', 'Hon tvättar håret.', 'Hon formar luggen med hårvax.'],
     'Till sist sprayar hon hårspray över alltihop.', 'イーダは{最後|さいご}に、{髪全体|かみぜんたい}にヘアスプレーをかけます。')])
conv = ('Ni pratar om vad ni gör med håret och ansiktet på morgonen och före en fest.',
 ['Hur lång tid behöver du i badrummet på morgonen?', 'Använder du hårvax, hårspray eller torrschampo?',
  'Är det vanligt att gå osminkad till jobbet eller skolan i Japan?', 'Vilken kosmetika från Japan är populär i andra länder?'])
v4(117, 'fixa-haret-och-sminka-sig', 'Fixa håret och sminka sig', '{髪|かみ}を{整|ととの}えて{化粧|けしょう}をする',
   'Lär dig berätta hur du gör i ordning håret och ansiktet på morgonen, vilka produkter du använder och varför.',
   '{朝|あさ}に{髪|かみ}や{顔|かお}をどう{整|ととの}えるか、どんな{製品|せいひん}を{使|つか}うか、そしてその{理由|りゆう}を{話|はな}せるようになります。',
   'B2', reading, conv, tags=['hygien', 'vardag'])
