import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from vd import *
reading = ('Markus lördagsmorgon', [
 'Klockan sex på lördagen vaknar Markus. Alla andra i familjen sover fortfarande. Han tar på sig kläderna och tassar ut i hallen, så att ingen ska vakna.',
 'Ute är det kallt och lite mörkt. Först lunkar han bara långsamt längs vägen för att bli varm. Sedan börjar han jogga på riktigt, ner mot sjön. Han lyssnar på sina löpsteg på den våta vägen.',
 'Det har regnat i natt, och det finns vatten överallt. Markus kliver över det mesta, men en gång trampar han rakt i en stor vattenpöl. Nu är skorna blöta.',
 'Vid torget ser han något ovanligt. Ett band övar inför en fest och marscherar runt torget medan de spelar. Markus stannar och tittar en stund.',
 'Efter en timme traskar han hem med tunga steg. Han smyger in genom dörren, men det hjälper inte. Barnen är redan vakna och kutar emot honom i hallen. – Pappa, varför är du så blöt? frågar de.'],
 [ch('q1', 'usage', 'Markus ”tassar” ut i hallen. Hur går han?', ['Tyst och med lätta steg', 'Med tunga steg', 'Mycket fort', 'I takt med andra'],
     'Han tar på sig kläderna och tassar ut i hallen, så att ingen ska vakna.', '「tassa」は、{小|ちい}さく{軽|かる}い{静|しず}かな{足|あし}どりで{歩|ある}くことです。{誰|だれ}も{起|お}こさないようにそっと{歩|ある}きます。'),
  tf('q2', 'detail', 'Markus börjar med att springa fort.', False,
     'Först lunkar han bara långsamt längs vägen för att bli varm.', '{最初|さいしょ}は{体|からだ}を{温|あたた}めるために、ゆっくり{走|はし}ります。'),
  ch('q3', 'detail', 'Varför blir Markus skor blöta?', ['Han trampar i en vattenpöl', 'Han springer ner i sjön', 'Det börjar snöa', 'Barnen kastar vatten på honom'],
     'Markus kliver över det mesta, men en gång trampar han rakt i en stor vattenpöl.', 'ほとんどの{水|みず}たまりはまたぎますが、{一度|いちど}{大|おお}きな{水|みず}たまりに{足|あし}を{踏|ふ}み{入|い}れてしまいます。'),
  ch('q4', 'detail', 'Vad gör bandet vid torget?', ['Marscherar runt torget och spelar', 'Säljer biljetter', 'Joggar runt sjön', 'Sitter och äter frukost'],
     'Ett band övar inför en fest och marscherar runt torget medan de spelar.', 'バンドはお{祭|まつ}りに{向|む}けて{練習|れんしゅう}し、{演奏|えんそう}しながら{広場|ひろば}を{行進|こうしん}しています。'),
  tf('q5', 'inference', 'Barnen sover när Markus kommer hem.', False,
     'Barnen är redan vakna och kutar emot honom i hallen.', '{子|こ}どもたちはもう{起|お}きていて、{玄関|げんかん}でマルクスのほうへ{走|はし}ってきます。')])
conv = ('Ni pratar om att gå, springa och röra sig.',
 ['Brukar du jogga eller gå långa promenader? När och var?', 'När måste man smyga eller tassa hemma?',
  'Har du sett ett band marschera? Var var det?', 'Vilka japanska ord finns för olika sätt att gå?'])
vd(155, 'olika-satt-att-ga-och-springa', 'Olika sätt att gå och springa', 'いろいろな{歩|ある}き{方|かた}と{走|はし}り{方|かた}',
   'Lär dig beskriva hur någon rör sig: fort eller långsamt, tyst eller med tunga steg, ensam eller i takt med andra.',
   '{速|はや}く、ゆっくり、{静|しず}かに、{重|おも}い{足|あし}どりで、ほかの{人|ひと}と{足並|あしな}みをそろえて、など、{人|ひと}の{動|うご}き{方|かた}を{説明|せつめい}できるようになります。',
   'B1', reading, conv, tags=['rörelse', 'gå', 'springa'])
