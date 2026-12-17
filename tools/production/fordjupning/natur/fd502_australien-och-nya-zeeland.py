import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
reading = ('Djur och landskap långt i söder', [
 'Australien och Nya Zeeland ligger nära varandra på kartan, men deras natur är mycket olika. Båda har varit skilda från de andra kontinenterna i miljontals år. Därför har det utvecklats djur och växter där som inte finns någon annanstans.',
 'Många däggdjur i Australien föder mycket små ungar, som sedan växer upp i en ficka på moderns mage. Kängurun är det mest kända av dem. Den hoppar på sina starka bakben och kan hoppa över tre meter långt. Koalan lever i träden och äter nästan bara blad från eukalyptus. Bladen ger lite energi, så koalan sover upp till tjugo timmar om dygnet.',
 'Utanför Australiens kust i nordost ligger Stora barriärrevet, världens största korallrev. Det är över 2 000 kilometer långt och kan ses från rymden. Men när havet blir för varmt, dör korallerna och blir vita. Det har hänt flera gånger de senaste åren.',
 'Nya Zeeland består av två stora öar, Nordön och Sydön, och många små. På Nordön finns aktiva vulkaner och heta källor. Genom Sydön går Sydalperna, en bergskedja med höga toppar och stora glaciärer. I de fuktiga skogarna växer trädormbunkar, som kan bli tio meter höga.',
 'På Nya Zeeland fanns inga däggdjur på land, förutom fladdermöss, innan människorna kom. Därför blev många fåglar stora och slutade flyga. Kiwin är ett exempel. Den kan inte flyga, letar efter mat på natten och har sina näsborrar längst ut på näbben. Kiwin är så viktig för landet att människorna där ofta kallas kiwis.'],
 [ch('q1', 'detail', 'Vad äter koalan?', ['Nästan bara blad från eukalyptus', 'Gräs och rötter', 'Insekter', 'Fisk'],
     'Koalan lever i träden och äter nästan bara blad från eukalyptus.', 'コアラは{木|き}の{上|うえ}で{暮|く}らし、ほとんどユーカリの{葉|は}だけを{食|た}べます。'),
  ch('q2', 'inference', 'Varför sover koalan så mycket?', ['Bladen ger lite energi', 'Det är varmt i Australien', 'Den är rädd för andra djur', 'Den är för stor'],
     'Bladen ger lite energi, så koalan sover upp till tjugo timmar om dygnet.', 'ユーカリの{葉|は}からはあまりエネルギーがとれないので、コアラは1{日|にち}に{最大|さいだい}20{時間|じかん}も{眠|ねむ}ります。'),
  tf('q3', 'detail', 'Korallerna på Stora barriärrevet kan dö när havet blir för varmt.', True,
     'Men när havet blir för varmt, dör korallerna och blir vita.', '{海|うみ}が{暖|あたた}かくなりすぎると、サンゴは{死|し}んで{白|しろ}くなります。'),
  ch('q4', 'usage', 'Var ligger Sydalperna?', ['På Sydön', 'På Nordön', 'I Australien', 'Vid Stora barriärrevet'],
     'Genom Sydön går Sydalperna, en bergskedja med höga toppar och stora glaciärer.', 'サザンアルプスは{南島|なんとう}を{通|とお}る{山脈|さんみゃく}です。'),
  tf('q5', 'detail', 'Kiwin flyger långt varje natt.', False,
     'Den kan inte flyga, letar efter mat på natten och har sina näsborrar längst ut på näbben.', 'キーウィは{飛|と}ぶことができません。')])
conv = ('Ni pratar om Australien och Nya Zeeland.',
 ['Vilket av djuren i texten skulle du helst vilja se i verkligheten?', 'Skulle du vilja dyka vid Stora barriärrevet?',
  'Varför tror du att så många fåglar på Nya Zeeland slutade flyga?', 'Vad vet du om Nya Zeeland eller Australien från filmer och böcker?'])
fd(502, 'australien-och-nya-zeeland', 'Australien och Nya Zeeland', 'オーストラリアとニュージーランド',
   'Lär dig beskriva naturen och djuren i Australien och Nya Zeeland och förklara varför de skiljer sig från resten av världen.',
   'オーストラリアとニュージーランドの{自然|しぜん}や{動物|どうぶつ}を{説明|せつめい}し、なぜほかの{地域|ちいき}とちがうのかを{説明|せつめい}できるようになります。',
   'B1', reading, conv, tags=['geografi', 'djur'])
