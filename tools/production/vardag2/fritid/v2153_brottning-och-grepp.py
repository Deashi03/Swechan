import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v2 import *

fix('s.brottas.1', defSv='Ta tag i någon och försöka få ner honom, i en sport eller på lek.',
    defJa='スポーツや{遊|あそ}びで、{相手|あいて}をつかんで{倒|たお}そうとする。')
fix('s.nedtagning.1', examples=[
    {'sv': 'Hon vann matchen med en snabb nedtagning.', 'ja': '{彼女|かのじょ}は{素早|すばや}いテイクダウンで{試合|しあい}に{勝|か}ちました。'},
    {'sv': 'Han tränar nedtagningar varje vecka.', 'ja': '{彼|かれ}は{毎週|まいしゅう}テイクダウンを{練習|れんしゅう}しています。'}])

reading = ('Hiroshi provar brottning', [
 'Hiroshi studerar i Göteborg. När han var liten tittade han ofta på japansk brottning på tv med sin morfar. I Sverige vill han prova något liknande, och en kompis tar med honom till en klubb där man tränar brottning.',
 'Två brottare möts på en stor, mjuk matta och försöker få ner varandra. Man får inte slå eller sparka. – Det viktigaste är att ha låg tyngdpunkt, säger Per, som leder träningen.',
 'Först lär sig Hiroshi att brottas stående. Han övar en nedtagning: han går ner på ena knät, tar tag i motståndarens ben och för honom ner mot mattan. – Bra! Men släpp inte taget, säger Per.',
 'I klubben tränar man två stilar. I grekisk-romersk stil får man bara ta grepp i överkroppen och inte använda benen. I fristil får man också ta tag i benen. Hiroshi provar ett livtag: han håller armarna runt motståndarens överkropp och lyfter honom en bit från mattan.',
 'I slutet övar alla brygga, så att halsen blir stark och axlarna inte hamnar mot mattan. Hiroshi är trött men glad. – Det här var roligare än på tv, skrattar han.',
 ], [
  ch('q1', 'detail', 'Var såg Hiroshi brottning när han var liten?', ['På tv med sin morfar', 'I en klubb i Göteborg', 'På en tävling i skolan', 'På jobbet'],
     'När han var liten tittade han ofta på japansk brottning på tv med sin morfar.', '{子|こ}どものころ、{祖父|そふ}といっしょにテレビで{日本|にほん}のレスリング（{相撲|すもう}）をよく{見|み}ていました。'),
  ch('q2', 'detail', 'Vad säger Per är det viktigaste?', ['Att ha låg tyngdpunkt', 'Att vara lång', 'Att slå hårt', 'Att kunna simma'],
     '– Det viktigaste är att ha låg tyngdpunkt, säger Per, som leder träningen.', '{重心|じゅうしん}を{低|ひく}くすることがいちばん{大切|たいせつ}です。'),
  ch('q3', 'usage', 'Vad får man göra i fristil men inte i grekisk-romersk stil?', ['Ta tag i benen', 'Slå med handen', 'Ta grepp i överkroppen', 'Lyfta motståndaren'],
     'I fristil får man också ta tag i benen.', 'フリースタイルでは{足|あし}をつかんでもかまいません。'),
  tf('q4', 'detail', 'Hiroshi övar en nedtagning genom att ta tag i motståndarens ben.', True,
     'Han övar en nedtagning: han går ner på ena knät, tar tag i motståndarens ben och för honom ner mot mattan.', '{相手|あいて}の{足|あし}をつかんで、マットに{倒|たお}します。'),
  tf('q5', 'inference', 'Man övar brygga för att få starka armar.', False,
     'I slutet övar alla brygga, så att halsen blir stark och axlarna inte hamnar mot mattan.', 'ブリッジは{首|くび}を{強|つよ}くし、{肩|かた}がマットにつかないようにするための{練習|れんしゅう}です。'),
 ])
conv = ('Ni pratar om brottning, sumo och andra sporter där man tar grepp om varandra.',
 ['Har du provat brottning eller sumo? Vad tyckte du?', 'Vad är skillnaden mellan sumo och brottning, tycker du?', 'Varför tror du att låg tyngdpunkt är viktigt i brottning?', 'Brottades du med syskon eller vänner när du var liten?'])
v2(153, 'brottning-och-grepp', 'Brottning och grepp', 'レスリングと{組|く}み{技|わざ}',
   'Lär dig berätta hur en brottningsträning går till, hur man tar grepp och får ner en motståndare och vad som skiljer de två stilarna åt.',
   'レスリングの{練習|れんしゅう}の{流|なが}れ、{相手|あいて}のつかみ{方|かた}と{倒|たお}し{方|かた}、そして{二|ふた}つのスタイルの{違|ちが}いについて{話|はな}せるようになります。',
   'B1', reading, conv, tags=['fritid', 'sport', 'brottning'],
   factSources=[('I grekisk-romersk stil får brottarna bara ta grepp ovanför midjan och inte använda benen; i fristil får man också anfalla benen.', 'United World Wrestling (UWW), International Wrestling Rules (uww.org)', 'årligen')])
