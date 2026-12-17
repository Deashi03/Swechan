import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v3 import *

reading = ('Japansk middag hos Naoko', [
 'Naoko har bjudit sina kollegor Per och Lisa på japansk middag i sin lägenhet i Malmö. På bordet står små skålar, och bredvid varje tallrik ligger ett par ätpinnar.',
 'Först blir det misosoppa. – Vad är det bruna? frågar Per. – Det är miso, en pasta av sojabönor, svarar Naoko. I Japan äter många misosoppa till frukost.',
 'Sedan kommer sashimi, tunna skivor av rå lax, och en tallrik med dumplingar som Naoko har stekt i pannan. Lisa försöker med ätpinnarna men tappar en dumpling. – Kan jag få en gaffel? skrattar hon.',
 'Till sist får alla en skål udon i varm buljong. Per säger att han bara har ätit nudelsoppa förut, och då var det ramen. – Udon är mycket tjockare, säger han.',
 'När de är mätta tittar Lisa på bordet. – Enligt tallriksmodellen skulle vi ha haft mer grönsaker, säger hon. Naoko lovar att göra risbollar och sallad nästa gång.',
 ], [
  ch('q1', 'detail', 'Vad ligger bredvid tallrikarna?', ['Ätpinnar', 'Gafflar', 'Skedar', 'Knivar'],
     'På bordet står små skålar, och bredvid varje tallrik ligger ett par ätpinnar.', '{皿|さら}の{横|よこ}に{箸|はし}が{置|お}いてあります。'),
  ch('q2', 'usage', 'Vad är miso enligt Naoko?', ['En pasta av sojabönor', 'En sorts fisk', 'En japansk nudel', 'En grönsak'],
     '– Det är miso, en pasta av sojabönor, svarar Naoko.', 'ナオコは、{味噌|みそ}は{大豆|だいず}のペーストだと{説明|せつめい}します。'),
  tf('q3', 'detail', 'Lisa äter hela middagen med ätpinnar.', False,
     '– Kan jag få en gaffel? skrattar hon.', 'リサは{餃子|ぎょうざ}を{落|お}としてしまい、フォークを{頼|たの}みます。'),
  ch('q4', 'detail', 'Vilken nudelsoppa har Per ätit förut?', ['Ramen', 'Udon', 'Misosoppa', 'Ingen'],
     'Per säger att han bara har ätit nudelsoppa förut, och då var det ramen.', 'ペールが{前|まえ}に{食|た}べたことがある{汁麺|しるめん}はラーメンだけです。'),
  tf('q5', 'inference', 'Lisa tycker att middagen hade för lite grönsaker.', True,
     '– Enligt tallriksmodellen skulle vi ha haft mer grönsaker, säger hon.', 'リサは、{皿|さら}モデルによればもっと{野菜|やさい}が{必要|ひつよう}だったと{言|い}っています。'),
 ])
conv = ('Ni pratar om japansk mat och om att äta i Sverige.',
 ['Vilken japansk mat tycker du mest om?', 'Är det svårt att äta med ätpinnar? Hur lärde du dig?', 'Vad äter man till frukost i Japan och i Sverige?', 'Följer du tallriksmodellen när du lagar mat?'])
v3(194, 'japansk-mat-pa-svenska', 'Japansk mat på svenska', '{日本|にほん}{料理|りょうり}をスウェーデン{語|ご}で',
   'Lär dig berätta om japanska rätter på svenska och förklara hur man äter dem.',
   '{日本|にほん}の{料理|りょうり}についてスウェーデン{語|ご}で{話|はな}し、どのように{食|た}べるかを{説明|せつめい}できるようになります。',
   'B1', reading, conv, tags=['vardag', 'mat', 'japan'])
