import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v4 import *

reading = ('Hiroshis bivänliga balkong', [
 'Hiroshi har odlat jordgubbar på sin balkong i Malmö, men förra sommaren blev det nästan inga bär. Han går till en kurs om pollinering i parken. – Utan pollinerare blir det ingen frukt, säger kursledaren Lena. Någon måste flytta pollenet från ståndarna till märket.',
 'Lena berättar att det inte bara är bin och humlor som pollinerar blommor. Blomflugor ser ut som bin, men de kan inte sticka. – I Amerika finns det till och med fåglar som pollinerar, kolibrier, säger hon.',
 'Hon visar en blomma med mörka streck på kronbladen. – Det är honungsmärken. De visar insekterna vägen till nektarn. Många växter behöver korspollinering, med pollen från en annan växt. Några klarar sig med självpollinering.',
 'Sedan jämför Lena två grupper av växter. De insektspollinerade växterna har ofta stora, färgglada blommor. Även rönnen i parken pollineras av insekter, och på hösten blir den full av röda rönnbär. De vindpollinerade, som björk och gräs, har små gröna blommor och massor av lätt pollen.',
 'Hiroshi går hem och gör balkongen mer bivänlig. Han planterar timjan, lavendel och blommor som blommar vid olika tider. Han sätter också upp ett litet insektshotell och en spaljé mot väggen, där bönor med röda blommor ska klättra upp. I juni surrar humlorna kring jordgubbarna, och i juli kan han äta sina första bär.',
 ],
 [
  ch('q1', 'cause', 'Varför blev det nästan inga jordgubbar förra året?', ['Blommorna blev inte pollinerade', 'Det var för kallt i Malmö', 'Hiroshi glömde att vattna', 'Fåglarna åt upp bären'],
     'Utan pollinerare blir det ingen frukt …', '{送粉者|そうふんしゃ}がいなかったので、{受粉|じゅふん}しなかったからです。'),
  ch('q2', 'detail', 'Vad är speciellt med blomflugor?', ['De ser ut som bin men kan inte sticka', 'De flyger bara på natten', 'De finns bara i Amerika', 'De gör honung'],
     'Blomflugor ser ut som bin, men de kan inte sticka.', 'ハチに{似|に}ていますが、{刺|さ}すことはできません。'),
  ch('q3', 'usage', 'Vad gör honungsmärkena?', ['De visar insekterna vägen till nektarn', 'De skyddar blomman mot kyla', 'De gör blomman giftig', 'De gör pollen'],
     'De visar insekterna vägen till nektarn.', '{虫|むし}に{蜜|みつ}への{道|みち}を{示|しめ}します。'),
  tf('q4', 'detail', 'Vindpollinerade växter har oftast stora, färgglada blommor.', False,
     'De vindpollinerade, som björk och gräs, har små gröna blommor …', '{風媒|ふうばい}の{植物|しょくぶつ}の{花|はな}は{小|ちい}さくて{緑色|みどりいろ}です。'),
  tf('q5', 'inference', 'Hiroshis förändringar på balkongen gav resultat.', True,
     'I juni surrar humlorna kring jordgubbarna, och i juli kan han äta sina första bär.', '7{月|がつ}には{最初|さいしょ}のイチゴを{食|た}べられました。'),
 ])
conv = ('Ni pratar om pollinering och om hur man kan hjälpa bin och andra pollinerare.',
 ['Har du sett någon blomfluga eller humla i dag?', 'Varför är pollinerare viktiga för vår mat?', 'Vad kan man göra för att en balkong eller trädgård ska bli mer bivänlig?', 'Har du allergi mot pollen från vindpollinerade växter?'])
fs = [{'text': 'Blomflugor är tvåvingar utan gadd som liknar bin och getingar.', 'source': 'Nationalencyklopedin, ”blomflugor”; SLU Artdatabanken', 'checked': '2026-12-02', 'recheck': 'aldrig'}, {'text': 'Kolibrier finns bara i Nord- och Sydamerika.', 'source': 'Nationalencyklopedin, ”kolibrier”', 'checked': '2026-12-02', 'recheck': 'aldrig'}, {'text': 'Många blommors honungsmärken syns i ultraviolett ljus, som bin kan se.', 'source': 'Nationalencyklopedin, ”honungsmärke”', 'checked': '2026-12-02', 'recheck': 'aldrig'}, {'text': 'Björk och gräs är vindpollinerade och vanliga orsaker till pollenallergi.', 'source': 'Naturhistoriska riksmuseet, Pollenrapporten; Astma- och Allergiförbundet', 'checked': '2026-12-02', 'recheck': 'aldrig'}]
v4(209, 'pollinering', 'Pollinering', '{受粉|じゅふん}',
   'Lär dig hur pollinering går till, vilka djur som pollinerar och hur man kan göra en balkong eller trädgård bättre för bin och andra insekter.',
   '{受粉|じゅふん}のしくみ、{受粉|じゅふん}を{助|たす}ける{動物|どうぶつ}、そしてハチなどの{虫|むし}のためにベランダや{庭|にわ}をよくする{方法|ほうほう}を{学|まな}びます。',
   'B2', reading, conv, tags=['natur', 'växter', 'blommor', 'insekter'], factSources=fs)
