import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from gk import *
fix('s.myndighet.1', examples=[{'sv': 'Man kan skriva till många myndigheter på nätet.', 'ja': '{多|おお}くの{行政機関|ぎょうせいきかん}には、インターネットでメッセージを{送|おく}ることができます。'}])
fix('s.primärkälla.1', explanation={
 'sv': 'En primärkälla är samma sak som en förstahandskälla. Det kan vara ett brev, en dagbok, ett foto, ett protokoll eller en intervju med någon som såg vad som hände. Ordet primärkälla är vanligt i skolan och i forskning, särskilt i historia.',
 'ja': '「primärkälla」は「förstahandskälla」と{同|おな}じ{意味|いみ}です。{手紙|てがみ}、{日記|にっき}、{写真|しゃしん}、{議事録|ぎじろく}、{出来事|できごと}を{見|み}た{人|ひと}へのインタビューなどがこれにあたります。{学校|がっこう}や{研究|けんきゅう}、{特|とく}に{歴史|れきし}の{分野|ぶんや}でよく{使|つか}われる{言葉|ことば}です。'})
reading = ('Vem står bakom texten?', [
 'Sara skriver en uppsats om en gammal fabrik i sin stad. Hon hittar en sida på nätet med mycket fakta. Men vem står bakom sidan? Hon letar efter kontaktuppgifter, men det finns inga namn, ingen adress och inget telefonnummer. Det gör henne osäker.',
 'En annan sida är gjord av ett företag som vill bygga bostäder där fabriken låg. Texten ser ut att bara ge fakta, men den har ett dolt syfte. Företaget har ett egenintresse av att folk tycker att fabriken var ful och farlig. Texten är alltså partisk.',
 'Sara går till stadens museum. Där finns primärkällor: brev, foton och protokoll från tiden då fabriken fanns. De är samtida med det som hände, och de har god tidsnärhet.',
 'Hon läser också en bok om stadens historia. Den är en sekundärkälla, eftersom författaren inte var med själv. Boken ger en bra bild av hela historien, men Sara kontrollerar vilka källor den bygger på.',
 'Till sist hittar hon en rapport från en myndighet om hur fabriken påverkade naturen. Myndigheten har inget att vinna på frågan, så Sara tycker att rapporten är en bra källa.'],
 [tf('q1', 'detail', 'Sidan på nätet hade både namn och telefonnummer.', False,
     'Hon letar efter kontaktuppgifter, men det finns inga namn, ingen adress och inget telefonnummer.', 'そのサイトには{名前|なまえ}も{住所|じゅうしょ}も{電話番号|でんわばんごう}もありませんでした。'),
  ch('q2', 'usage', 'Varför är företagets text partisk?', ['Företaget vinner själv på vad folk tycker', 'Den skrevs för länge sedan', 'Den har inga bilder', 'Den är för kort'],
     'Företaget har ett egenintresse av att folk tycker att fabriken var ful och farlig.', '{人々|ひとびと}が{工場|こうじょう}を{醜|みにく}くて{危険|きけん}だったと{思|おも}えば、{会社|かいしゃ}の{得|とく}になるからです。'),
  ch('q3', 'detail', 'Vilka primärkällor hittar Sara på museet?', ['Brev, foton och protokoll', 'Böcker om stadens historia', 'Sidor på nätet', 'Texter från företaget'],
     'Där finns primärkällor: brev, foton och protokoll från tiden då fabriken fanns.', '{工場|こうじょう}があった{時代|じだい}の{手紙|てがみ}、{写真|しゃしん}、{議事録|ぎじろく}があります。'),
  tf('q4', 'usage', 'Boken om stadens historia är en sekundärkälla.', True,
     'Den är en sekundärkälla, eftersom författaren inte var med själv.', '{著者|ちょしゃ}は{自分|じぶん}でその{場|ば}にいたわけではないので、{二次資料|にじしりょう}です。'),
  ch('q5', 'inference', 'Varför litar Sara på myndighetens rapport?', ['Myndigheten har inget att vinna på frågan', 'Rapporten är gammal', 'Rapporten är kort', 'Hon känner någon på myndigheten'],
     'Myndigheten har inget att vinna på frågan, så Sara tycker att rapporten är en bra källa.', 'その{行政機関|ぎょうせいきかん}はこの{問題|もんだい}で{得|とく}をすることがないので、サラはよい{情報源|じょうほうげん}だと{考|かんが}えます。')])
conv = ('Ni pratar om hur man bedömer en källa.',
 ['Hur tar du reda på vem som står bakom en sida på nätet?', 'Ge ett exempel på en text som kan ha ett dolt syfte.',
  'Varför är primärkällor viktiga i historia?', 'Kan en källa vara partisk och ändå vara användbar? Hur?'])
gk(217, 'kalla-och-avsandare', 'Källa och avsändare', '{情報源|じょうほうげん}と{発信者|はっしんしゃ}',
   'Lär dig fråga vem som står bakom en text och varför, och skilja mellan källor från tiden då något hände och källor som skrevs senare.',
   '{文章|ぶんしょう}を{作|つく}ったのは{誰|だれ}で、なぜ{作|つく}ったのかを{問|と}い、{出来事|できごと}の{当時|とうじ}の{資料|しりょう}と{後|あと}で{書|か}かれた{資料|しりょう}を{区別|くべつ}できるようになります。',
   'B2', reading, conv, tags=['medier', 'källkritik'])
