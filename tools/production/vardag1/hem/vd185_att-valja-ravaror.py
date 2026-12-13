import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from vd import *
reading = ('Hiroshi handlar till middagen', [
 'Hiroshi ska laga japansk mat till sina svenska kollegor på lördag. Han vet att bra mat börjar med bra råvaror, så han tar god tid på sig i affären.',
 'Först går han till fisken. Där finns lax från Norge. Märkningen visar att den är odlad. Det finns också vild lax, men den är mycket dyrare. Hiroshi jämför kilopriset och väljer den odlade laxen. Kvaliteten ser bra ut.',
 'Sedan behöver han grönsaker. Det är september, och det är säsong för svensk potatis och svamp. – Jag vill helst ha närproducerat, säger han till en kvinna som arbetar i affären. Hon visar honom svamp från en gård bara några mil bort.',
 'Gurkan är svår. Den svenska gurkan är slut, så det finns bara gurka som affären har importerat från Spanien. Hiroshi läser om ursprunget på etiketten och tar en ändå.',
 'Till sist köper han ekologiska ägg och ekologiskt ris. De kostar lite mer, men han vill ha det bästa till sina gäster. När han går hem är påsen tung, och han är nöjd.'],
 [ch('q1', 'detail', 'Varför väljer Hiroshi den odlade laxen?', ['Den vilda laxen är mycket dyrare.', 'Den vilda laxen är slut.', 'Den odlade laxen är svensk.', 'Hans kollegor vill ha den.'],
     'Det finns också vild lax, men den är mycket dyrare.', '{天然|てんねん}のサーモンはずっと{高|たか}いので、キロあたりの{値段|ねだん}を{比|くら}べて{養殖|ようしょく}のサーモンを{選|えら}びます。'),
  ch('q2', 'usage', 'Hiroshi vill ha närproducerade grönsaker. Vad betyder det?', ['Grönsaker från en plats nära affären', 'Grönsaker som är billiga', 'Grönsaker från Spanien', 'Grönsaker som är små'],
     'Hon visar honom svamp från en gård bara några mil bort.', '「närproducerad」は、{買|か}う{場所|ばしょ}の{近|ちか}くで{作|つく}られたという{意味|いみ}です。'),
  tf('q3', 'detail', 'Gurkan som Hiroshi köper kommer från Sverige.', False,
     'Den svenska gurkan är slut, så det finns bara gurka som affären har importerat från Spanien.', 'スウェーデン{産|さん}のきゅうりは{売|う}り{切|き}れで、スペインから{輸入|ゆにゅう}したものしかありません。'),
  tf('q4', 'detail', 'I september är det säsong för svensk svamp.', True,
     'Det är september, och det är säsong för svensk potatis och svamp.', '9{月|がつ}はスウェーデンのじゃがいもときのこの{旬|しゅん}です。'),
  ch('q5', 'inference', 'Vad tycker Hiroshi är viktigast när han handlar till gästerna?', ['Att maten är bra', 'Att maten är billig', 'Att det går fort', 'Att maten är japansk'],
     'De kostar lite mer, men han vill ha det bästa till sina gäster.', '{少|すこ}し{高|たか}くても、お{客|きゃく}さんにはいちばんいいものを{出|だ}したいと{思|おも}っています。')])
conv = ('Ni pratar om hur ni väljer mat i affären: pris, kvalitet, säsong och var maten kommer från.',
 ['Vad tittar du på när du väljer fisk eller kött?', 'Köper du ekologisk mat? Varför eller varför inte?',
  'Vilken mat har säsong i Japan nu? Och i Sverige?', 'Är det viktigt för dig att maten är närproducerad?'])
vd(185, 'att-valja-ravaror', 'Att välja råvaror', '{食材|しょくざい}を{選|えら}ぶ',
   'Lär dig jämföra varor i affären och säga varför du väljer en vara: efter pris, kvalitet, säsong eller var den kommer från.',
   'お{店|みせ}で{商品|しょうひん}を{比|くら}べ、{値段|ねだん}・{品質|ひんしつ}・{旬|しゅん}・{産地|さんち}などから、なぜそれを{選|えら}ぶのかを{言|い}えるようになります。',
   'B1', reading, conv, tags=['mat', 'handla', 'affär'])
