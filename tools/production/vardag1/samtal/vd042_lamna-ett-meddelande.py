import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from vd import *
fix('s.prata-in.1', defSv='Säga något i en telefon eller en dator, så att det spelas in.',
    defJa='{録音|ろくおん}されるように、{電話|でんわ}やパソコンに{向|む}かって{話|はな}す。')
reading = ('Elin är sjuk', [
 'Elin vaknar en tisdag morgon och mår inte bra. Hon ringer sin chef Markus, men han svarar inte. Samtalet går till hans telefonsvarare. – Hej, det här är Markus. Lämna ett meddelande efter pipet, säger hans röst.',
 'Pip! Elin pratar in ett kort meddelande: – Hej Markus, det är Elin. Jag är sjuk i dag och kommer inte till jobbet. Ring mig om du har frågor.',
 'Sedan skriver hon också i jobbets grupp i chattappen. Där finns en tråd om veckans möten, och Elin svarar i tråden att hon inte kan komma i dag.',
 'Efter lunch ser hon att Markus har skickat ett röstmeddelande. Hon lyssnar på inspelningen: ”Tack för att du hörde av dig. Vila nu, så att du blir frisk!”',
 'På kvällen ringer Elin sin mamma, men mamma svarar inte. Elin lämnar inget meddelande, för mamma lyssnar aldrig på sin röstbrevlåda. I stället vill hon spela in ett röstmeddelande i chattappen. Hon håller inne knappen medan hon pratar. Fem minuter senare ringer mamma tillbaka.'],
 [ch('q1', 'detail', 'Vart går Elins första samtal?', ['Till Markus telefonsvarare', 'Till hennes mamma', 'Till jobbets grupp', 'Till en läkare'],
     'Samtalet går till hans telefonsvarare.', 'エリンの{電話|でんわ}はマルクスの{留守番電話|るすばんでんわ}につながります。'),
  tf('q2', 'usage', 'Elin börjar prata när hon har hört pipet.', True,
     'Pip! Elin pratar in ett kort meddelande: – Hej Markus, det är Elin.', 'ピーという{音|おと}のあとで、エリンは{短|みじか}いメッセージを{吹|ふ}き{込|こ}みます。'),
  ch('q3', 'detail', 'Var svarar Elin om veckans möten?', ['I en tråd i chattappen', 'På Markus telefonsvarare', 'I ett sms till mamma', 'I ett mejl'],
     'Där finns en tråd om veckans möten, och Elin svarar i tråden att hon inte kan komma i dag.', 'チャットアプリに{今週|こんしゅう}の{会議|かいぎ}についてのスレッドがあり、エリンはそのスレッドで{返信|へんしん}します。'),
  ch('q4', 'inference', 'Varför lämnar Elin inget meddelande till sin mamma?', ['Mamma lyssnar aldrig på sin röstbrevlåda', 'Mamma är på jobbet', 'Elin har ingen tid', 'Röstbrevlådan är trasig'],
     'Elin lämnar inget meddelande, för mamma lyssnar aldrig på sin röstbrevlåda.', 'お{母|かあ}さんは{留守電|るすでん}をまったく{聞|き}かないので、エリンはメッセージを{残|のこ}しません。'),
  tf('q5', 'usage', 'Elin släpper knappen innan hon börjar prata.', False,
     'Hon håller inne knappen medan hon pratar.', 'エリンは{話|はな}している{間|あいだ}、ボタンを{押|お}し{続|つづ}けます。')])
conv = ('Du måste lämna ett meddelande till någon som inte svarar, till exempel en chef, en läkare eller en vän.',
 ['Lyssnar du på din röstbrevlåda? Hur ofta?', 'Vad säger du när du pratar in ett meddelande på en telefonsvarare?',
  'Skickar du hellre röstmeddelanden eller skriver du?', 'Tycker du om att höra din egen röst på en inspelning?'])
vd(42, 'lamna-ett-meddelande', 'Lämna ett meddelande', 'メッセージを{残|のこ}す',
   'Lär dig lämna ett meddelande när någon inte svarar och prata om hur man spelar in och lyssnar på röstmeddelanden.',
   '{相手|あいて}が{電話|でんわ}に{出|で}ないときにメッセージを{残|のこ}し、ボイスメッセージの{録音|ろくおん}や{聞|き}き{方|かた}について{話|はな}せるようになります。',
   'B1', reading, conv, tags=['samtal', 'telefon', 'digitalt'])
