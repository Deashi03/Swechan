import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from vd import *
fix('s.stå-vid-sitt-ord.1', explanation={
 'sv': 'Att stå vid sitt ord betyder att man gör det man har lovat, även om det blir svårt eller jobbigt. En person som står vid sitt ord är någon man kan lita på. Motsatsen är att bryta ett löfte. Uttrycket är lite högtidligt och används ofta när man säger något bra om någon.',
 'ja': '「stå vid sitt ord」は、{大変|たいへん}になったり{面倒|めんどう}になったりしても、{約束|やくそく}したことを{実行|じっこう}することです。そういう{人|ひと}は{信頼|しんらい}できる{人|ひと}です。{反対|はんたい}は「bryta ett löfte（{約束|やくそく}を{破|やぶ}る）」です。{少|すこ}しあらたまった{表現|ひょうげん}で、{人|ひと}をほめるときによく{使|つか}われます。'})
reading = ('Aikos hemlighet', [
 'Aiko hade en hemlighet: hon skulle börja på ett nytt jobb i Göteborg. Hon berättade det bara för Sara. – Kan du hålla tyst? frågade hon. – Självklart, det stannar mellan oss, svarade Sara.',
 'Men en vecka senare visste hela kontoret om det. Vem hade avslöjat det? Några kollegor pratade om Aiko bakom ryggen.',
 'Aiko frågade Sara direkt. Sara ljög inte. – Jag sa det till Johan, men jag trodde inte att han skulle berätta det. Det var ingen vit lögn, och Aiko tyckte om hennes ärlighet. – Förlåt, sa Sara.',
 'Johan hade brutit ett löfte. Men Sara står vid sitt ord, och Aiko litar fortfarande på henne. Hon vet att Sara inte ville göra henne illa.',
 'Aiko tänker att en bra vän är viktigare än ett misstag. Sara har funnits där för henne i många år.'],
 [ch('q1', 'detail', 'Vad var Aikos hemlighet?', ['Ett nytt jobb i Göteborg', 'En resa till Japan', 'Ett nytt hus', 'En ny bil'],
     'Aiko hade en hemlighet: hon skulle börja på ett nytt jobb i Göteborg.', 'ヨーテボリで{新|あたら}しい{仕事|しごと}を{始|はじ}めることです。'),
  ch('q2', 'detail', 'Vem berättade Sara det för?', ['Johan', 'Emma', 'Chefen', 'Aikos syster'],
     '– Jag sa det till Johan, men jag trodde inte att han skulle berätta det.', 'サラはヨハンに{話|はな}しました。'),
  tf('q3', 'detail', 'Sara ljög för Aiko.', False,
     'Sara ljög inte.', 'サラはうそをつきませんでした。'),
  ch('q4', 'usage', 'Vad säger Sara när hon lovar att inte berätta?', ['Det stannar mellan oss.', 'Det var en vit lögn.', 'Jag bröt ett löfte.', 'Vi pratar bakom ryggen.'],
     '– Självklart, det stannar mellan oss, svarade Sara.', '{秘密|ひみつ}を{守|まも}ると{約束|やくそく}するときは「det stannar mellan oss（ここだけの{話|はなし}）」と{言|い}います。'),
  tf('q5', 'inference', 'Aiko och Sara är fortfarande vänner.', True,
     'Men Sara står vid sitt ord, och Aiko litar fortfarande på henne.', 'アイコは{今|いま}もサラを{信頼|しんらい}しているので、ふたりは{今|いま}も{友達|ともだち}です。')])
conv = ('Ni pratar om hemligheter, lögner och löften.',
 ['Är det okej att säga en vit lögn ibland? När?', 'Vem berättar du en hemlighet för?', 'Vad gör du om en vän avslöjar en hemlighet?', 'Har någon brutit ett löfte till dig? Vad hände?'])
vd(2, 'hemligheter-och-lofte', 'Hemligheter, lögner och löften', '{秘密|ひみつ}、うそと{約束|やくそく}',
   'Lär dig prata om att hålla en hemlighet, att säga sanningen och att hålla det man lovar.',
   '{秘密|ひみつ}を{守|まも}ること、{本当|ほんとう}のことを{言|い}うこと、{約束|やくそく}を{守|まも}ることについて{話|はな}せるようになります。',
   'B1', reading, conv, tags=['relationer', 'förtroende'])
