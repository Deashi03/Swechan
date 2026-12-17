import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v3 import *
fix('s.mättnadskänsla.1', usageNote={'sv': 'Mättnadskänsla är en skön känsla av att ha ätit nog. Uppblåst är något annat: magen känns stor och hård, ofta av luft.', 'ja': '「mättnadskänsla」は、{十分|じゅうぶん}{食|た}べたという{心地|ここち}よい{感覚|かんかく}です。「uppblåst」は{別|べつ}のもので、たいてい{空気|くうき}のせいでお{腹|なか}が{大|おお}きく{硬|かた}く{感|かん}じることです。'})
fix('s.uppblåst.1', defSv='Om magen: som känns stor och hård, ofta av luft i tarmen.')
reading = ('Matens resa', [
 'Leos klass lär sig om matsmältningen. Läraren berättar om en smörgås som man äter.',
 '– Först tuggar man, och saliven gör maten blöt. I saliven finns enzymer som börjar bryta ner maten. Sedan sväljer man.',
 '– I magsäcken finns magsaft. Där smälter maten i några timmar. Sedan går den till tarmen, som tar upp näringen. Det som blir kvar kommer ut som avföring. Barn säger bajs.',
 'Hela klassen skrattar. En pojke rapar högt, och en annan har släppt sig. – Det är också en del av matsmältningen, säger läraren och ler.',
 '– Vissa blir uppblåsta av bönor, och vissa får sura uppstötningar av kaffe. När man är sjuk ska man äta lättsmält mat.',
 '– Ät långsamt, så att mättnadskänslan hinner komma. Och rör på er, så blir ämnesomsättningen bra.'],
 [ch('q1', 'detail', 'Vad gör saliven?', ['Gör maten blöt och börjar bryta ner den', 'Tar upp näringen', 'Gör att man blir mätt', 'Gör maten sur'],
     'I saliven finns enzymer som börjar bryta ner maten.', '{唾液|だえき}は{食|た}べ{物|もの}を{湿|しめ}らせ、{中|なか}の{酵素|こうそ}が{食|た}べ{物|もの}を{分解|ぶんかい}し{始|はじ}めます。'),
 ch('q2', 'detail', 'Var tas näringen upp?', ['I tarmen', 'I munnen', 'I magsäcken', 'I saliven'],
     'Sedan går den till tarmen, som tar upp näringen.', '{栄養|えいよう}を{吸収|きゅうしゅう}するのは{腸|ちょう}です。'),
 tf('q3', 'detail', 'Läraren blir arg när pojken rapar.', False,
     '– Det är också en del av matsmältningen, säger läraren och ler.', '{先生|せんせい}は{怒|おこ}らずに、{笑|わら}っています。'),
 ch('q4', 'usage', 'Vilken mat är lättsmält?', ['Mat som magen lätt kan bryta ner', 'Mat som smälter i solen', 'Mat med mycket bönor', 'Mat som man äter kall'],
     'När man är sjuk ska man äta lättsmält mat.', '「lättsmält」は「{消化|しょうか}のよい」という{意味|いみ}で、お{腹|なか}が{楽|らく}に{分解|ぶんかい}できる{食|た}べ{物|もの}のことです。'),
 tf('q5', 'inference', 'Det är bra att äta snabbt.', False,
     '– Ät långsamt, så att mättnadskänslan hinner komma.', '{満腹感|まんぷくかん}が{来|く}るまで{時間|じかん}がかかるので、ゆっくり{食|た}べるのがよいです。')])
conv = ('Ni pratar om mat och magen.',
 ['Vilken mat är lättsmält för dig?', 'Blir du uppblåst av någon mat?', 'Äter du snabbt eller långsamt?', 'Är det oartigt att rapa i Japan?'])
v3(93, 'matsmaltning', 'Matsmältning', '{消化|しょうか}',
   'Lär dig följa maten från munnen genom magen och tarmen och förklara vad kroppen gör med den. Du lär dig också prata om vanliga magbesvär, både vardagligt och hos läkaren.',
   '{食|た}べ{物|もの}が{口|くち}から{胃|い}や{腸|ちょう}を{通|とお}る{流|なが}れをたどり、{体|からだ}がそれをどう{処理|しょり}するかを{説明|せつめい}できるようになります。よくあるお{腹|なか}の{不調|ふちょう}について、ふだんの{言葉|ことば}でも{病院|びょういん}での{言葉|ことば}でも{話|はな}せるようになります。',
   'B1', reading, conv, tags=['kropp', 'funktion', 'mage'])
