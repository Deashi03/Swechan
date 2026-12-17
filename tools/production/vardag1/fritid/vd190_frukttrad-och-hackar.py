import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from vd import *
fix('s.julgran.1', defSv='Ett litet grönt träd som man har inne i huset och sätter ljus och kulor på till jul.')
fix('s.häck.1', defSv='En rad av låga träd eller andra växter som står tätt och fungerar som ett staket.',
    defJa='{低|ひく}い{木|き}などをすき{間|ま}なく{並|なら}べて{植|う}えた{列|れつ}で、{柵|さく}の{代|か}わりになるもの。')
fix('s.häck.3', defSv='Vardagligt ord för den del av kroppen som man sitter på.')
reading = ('Mormors trädgård', [
 'I april åker Naoko och hennes sambo Lars till Stockholm. I Kungsträdgården blommar körsbärsträden, och många människor sitter under träden och tar bilder. – Det är nästan som hemma i Japan, säger Naoko.',
 'I augusti hälsar de på Lars mormor Ingrid i Skåne. Bakom hennes hus finns en stor fruktträdgård med äppelträd, päronträd och två plommonträd. Vissa träd är över femtio år gamla, men de bär frukt varje år.',
 'Plommonen är redan mogna, men äpplena är fortfarande små och gröna. – Ät inte de gröna äpplena, då får du ont i magen, skrattar Ingrid. Naoko ställer en stege mot ett plommonträd och plockar en hel korg.',
 'Runt trädgården växer en hög häck, och vid huset står några buskar med röda bär. – Häcken klipper jag två gånger om sommaren, säger Ingrid. I ett hörn står ett högt grönt träd. – Det var vår julgran för många år sedan, berättar hon. Efter jul satte vi den i jorden, och nu är den högre än huset.',
 'På kvällen bakar de en kaka med äpplen från förra året. – Nästa år vill jag ha ett eget fruktträd, säger Naoko. – På balkongen? skrattar Lars.'],
 [ch('q1', 'detail', 'Var blommar körsbärsträden i april?', ['I Kungsträdgården i Stockholm', 'I Ingrids fruktträdgård', 'I en park i Skåne', 'Bara i Japan'],
     'I Kungsträdgården blommar körsbärsträden, och många människor sitter under träden och tar bilder.', 'ストックホルムのクングストレードゴーデンで{咲|さ}きます。'),
  ch('q2', 'detail', 'Vilken frukt kan Naoko plocka i augusti?', ['Plommon', 'Äpplen', 'Päron', 'Körsbär'],
     'Plommonen är redan mogna, men äpplena är fortfarande små och gröna.', 'プラムはもう{熟|じゅく}していますが、リンゴはまだ{小|ちい}さくて{青|あお}いです。'),
  tf('q3', 'usage', 'Att ett träd bär frukt betyder att det ger frukt.', True,
     'Vissa träd är över femtio år gamla, men de bär frukt varje år.', '「bära frukt」は、{木|き}に{実|み}がなるという{意味|いみ}です。'),
  ch('q4', 'inference', 'Vad är det höga gröna trädet i hörnet?', ['En gammal julgran', 'Ett ungt äppelträd', 'En del av häcken', 'Ett päronträd'],
     '– Det var vår julgran för många år sedan, berättar hon.', '{昔|むかし}のクリスマスツリーを、クリスマスの{後|あと}に{庭|にわ}に{植|う}えたものです。'),
  tf('q5', 'detail', 'Ingrid klipper häcken en gång om året.', False,
     '– Häcken klipper jag två gånger om sommaren, säger Ingrid.', 'イングリッドは{夏|なつ}に{二回|にかい}、{生|い}け{垣|がき}を{刈|か}ります。')])
conv = ('Ni pratar om träd, frukt och trädgårdar.',
 ['Har du plockat frukt direkt från ett träd?', 'Vilken frukt tycker du bäst om?',
  'Firar man när körsbärsträden blommar i ditt land? Hur?', 'Vad gör man med julgranen efter jul där du bor?'])
vd(190, 'frukttrad-och-hackar', 'Fruktträd, häckar och buskar', '{果樹|かじゅ}、{生|い}け{垣|がき}、{低木|ていぼく}',
   'Lär dig att berätta om träden och växterna i en trädgård: vilka träd som ger frukt, när de blommar och hur man sköter dem.',
   '{庭|にわ}の{木|き}や{植物|しょくぶつ}について、どの{木|き}に{実|み}がなるか、いつ{花|はな}が{咲|さ}くか、どう{手入|てい}れするかを{話|はな}せるようになります。',
   'B1', reading, conv, tags=['natur', 'trädgård', 'träd'],
   factSources=[('De japanska körsbärsträden i Kungsträdgården i Stockholm blommar vanligen i april.', 'Stockholms stad, ”Körsbärsblomningen i Kungsträdgården”', 'aldrig')])
