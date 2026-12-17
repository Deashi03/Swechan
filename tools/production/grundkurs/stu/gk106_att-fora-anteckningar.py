import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from gk import *
fix('s.bocka-av.1', frame={'subject': 'Hon', 'complement': 'uppgiften'})
reading = ('Planera, anteckna och bocka av', [
 'I slutet av en kurs kan arbetsbördan bli stor. Då är det viktigt med en realistisk plan, alltså en plan som man verkligen kan följa. En lista med uppgifter hjälper många. När en uppgift är klar kan man bocka av den, och det känns skönt.',
 'På föreläsningar och seminarier brukar de flesta studenter föra anteckningar. Man antecknar inte allt som läraren säger, utan bara det viktigaste. Många skriver i ett anteckningsblock, andra i datorn eller mobilen.',
 'Det går fortare att anteckna med stödord än med hela meningar. Ett stödord är ett kort ord som hjälper en att komma ihåg vad läraren sa. Förkortningar gör också att det går snabbare, eftersom man bara skriver början av ordet.',
 'När man läser en bok kan man skriva frågor och egna tankar i marginalen, om boken är ens egen. Då är det lättare att hitta det viktiga när man läser igen.',
 'Efter lektionen är det bra att läsa sina anteckningar samma dag. Då minns man fortfarande vad stödorden betydde.'],
 [ch('q1', 'detail', 'Vad är en realistisk plan, enligt texten?', ['En plan som man verkligen kan följa', 'En plan utan pauser', 'En plan för hela året', 'En plan som läraren gör'],
     'Då är det viktigt med en realistisk plan, alltså en plan som man verkligen kan följa.', '{現実的|げんじつてき}な{計画|けいかく}とは、{本当|ほんとう}に{守|まも}れる{計画|けいかく}です。'),
  tf('q2', 'detail', 'Man ska anteckna allt som läraren säger.', False,
     'Man antecknar inte allt som läraren säger, utan bara det viktigaste.', '{全部|ぜんぶ}ではなく、{大切|たいせつ}なことだけを{書|か}きます。'),
  ch('q3', 'usage', 'Vad gör man när en uppgift på listan är klar?', ['Man bockar av den', 'Man skriver den i marginalen', 'Man gör en förkortning', 'Man för anteckningar'],
     'När en uppgift är klar kan man bocka av den, och det känns skönt.', '{終|お}わったことには「bocka av（チェックを{入|い}れる）」します。'),
  tf('q4', 'inference', 'Om man väntar länge med att läsa sina anteckningar kan stödorden bli svåra att förstå.', True,
     'Då minns man fortfarande vad stödorden betydde.', '{同|おな}じ{日|ひ}に{読|よ}めばキーワードの{意味|いみ}を{覚|おぼ}えていますが、{時間|じかん}がたつと{忘|わす}れてしまうかもしれません。'),
  ch('q5', 'usage', 'Var kan man skriva egna tankar när man läser en bok?', ['I marginalen', 'I ett stödord', 'I arbetsbördan', 'I en förkortning'],
     'När man läser en bok kan man skriva frågor och egna tankar i marginalen, om boken är ens egen.', '{本|ほん}の{余白|よはく}（marginal）に{書|か}くことができます。')])
conv = ('Ni pratar om hur ni antecknar och planerar.',
 ['Antecknar du på papper eller i datorn? Varför?', 'Vilka förkortningar använder du när du antecknar?',
  'Brukar du göra listor och bocka av? Hjälper det?', 'Hur gör du när arbetsbördan blir för stor?'])
gk(106, 'att-fora-anteckningar', 'Att föra anteckningar', 'ノートの{取|と}り{方|かた}',
   'Lär dig hur man kan anteckna snabbt och smart på föreläsningar och när man läser, och hur en realistisk plan hjälper när det finns mycket att göra.',
   '{講義|こうぎ}や{読書|どくしょ}のときに{速|はや}く{上手|じょうず}にメモを{取|と}る{方法|ほうほう}と、やることが{多|おお}いときに{現実的|げんじつてき}な{計画|けいかく}がどう{役立|やくだ}つかを{学|まな}びます。',
   'B1', reading, conv, tags=['utbildning', 'studieteknik'])
