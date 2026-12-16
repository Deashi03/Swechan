import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fo import *

fix('s.på-goda-grunder.1', examples=[{'sv': 'Polisen tror på goda grunder att någon tände eld på huset.', 'ja': '{警察|けいさつ}は{十分|じゅうぶん}な{根拠|こんきょ}をもって、{誰|だれ}かが{家|いえ}に{火|ひ}をつけたと{考|かんが}えています。'},
    {'sv': 'Hon antog på goda grunder att tåget skulle vara försenat.', 'ja': '{彼女|かのじょ}は{十分|じゅうぶん}な{根拠|こんきょ}があって、{電車|でんしゃ}が{遅|おく}れるだろうと{考|かんが}えました。'}])

reading = ('Vad vet vi, och hur ser vi på det?', [
 'Förr var det många människor i Europa som höll för sant att jorden låg stilla i mitten och att solen gick runt den. De trodde det på goda grunder, eftersom det var precis så det såg ut. Ändå var tron fel. Det visar att man kan ha skäl för en tro som ändå inte stämmer.',
 'I kunskapsteorin skiljer man mellan att tro och att veta. Den som gör ett kunskapsanspråk säger att hon vet något, inte bara att hon tror det. Då måste hon kunna ge ett rättfärdigande, alltså visa vilka skäl hon har.',
 'Ett påstående utan skäl är ogrundat. Det kan ändå vara sant, men den som säger det har inget belägg. En åsikt kan däremot vara försvarbar även om andra inte håller med, om den bygger på goda skäl.',
 'Hur vi förstår något beror också på vår referensram, alltså det vi redan vet och har varit med om. Två betraktare som tittar på samma tavla kan se helt olika saker. En person från Japan och en person från Sverige kan också förstå samma händelse på olika sätt.',
 'Olika synsätt finns också i politiken. Ett synsätt säger att den enskilda människan är viktigast. Ett annat säger att kollektivet, till exempel folket eller samhället, är viktigare än en enda person. Båda synsätten kan vara försvarbara, men de ger olika svar på många frågor.',
 ], [
 ch('q1', 'detail', 'Vad var det som många i Europa förr höll för sant?', ['Att jorden låg stilla i mitten', 'Att jorden går runt solen', 'Att solen inte rör sig', 'Att stjärnorna inte finns'],
    'Förr var det många människor i Europa som höll för sant att jorden låg stilla i mitten och att solen gick runt den.',
    '{昔|むかし}のヨーロッパでは、{地球|ちきゅう}が{中心|ちゅうしん}に{止|と}まっていて{太陽|たいよう}がそのまわりを{回|まわ}っていると{考|かんが}えられていました。'),
 ch('q2', 'usage', 'Vad betyder det att ett påstående är ogrundat?', ['Det saknar skäl', 'Det är alltid fel', 'Det är mycket gammalt', 'Det kommer från forskning'],
    'Ett påstående utan skäl är ogrundat.',
    '「ogrundad」は、{理由|りゆう}や{根拠|こんきょ}がないという{意味|いみ}です。'),
 tf('q3', 'detail', 'Den som gör ett kunskapsanspråk säger att hon bara tror något.', False,
    'Den som gör ett kunskapsanspråk säger att hon vet något, inte bara att hon tror det.',
    '{知識|ちしき}の{主張|しゅちょう}とは、ただ{思|おも}っているのではなく「{知|し}っている」と{言|い}うことです。'),
 ch('q4', 'inference', 'Varför kan två betraktare se olika saker i samma tavla?', ['De har olika referensramar', 'Tavlan förändras', 'De står för långt bort', 'De är lättlurade'],
    'Två betraktare som tittar på samma tavla kan se helt olika saker.',
    '{人|ひと}はそれぞれ{知識|ちしき}や{経験|けいけん}が{違|ちが}うので、{同|おな}じ{絵|え}でも{違|ちが}うように{見|み}えます。'),
 tf('q5', 'inference', 'En tro kan bygga på goda skäl och ändå vara fel.', True,
    'Det visar att man kan ha skäl för en tro som ändå inte stämmer.',
    '{天動説|てんどうせつ}のように、{十分|じゅうぶん}な{理由|りゆう}があっても{間違|まちが}っている{考|かんが}えもあります。'),
 ])
conv = ('Ni pratar om kunskap, skäl och olika sätt att se på saker.',
 ['Vad höll du för sant som barn som du i dag vet är fel?', 'Hur påverkar din referensram hur du förstår Sverige?',
  'Är det viktigare att tänka på individen eller kollektivet? Varför?', 'Ge ett exempel på en åsikt som du tycker är försvarbar fast du inte håller med.'])
fo(196, 'goda-skal-och-olika-synsatt', 'Goda skäl och olika synsätt', '{十分|じゅうぶん}な{根拠|こんきょ}とさまざまな{見方|みかた}',
   'Lär dig resonera om skillnaden mellan att tro och att veta, vad som gör en åsikt försvarbar och hur vår bakgrund påverkar hur vi förstår saker.',
   '{信|しん}じることと{知|し}ることの{違|ちが}い、{意見|いけん}を{正当|せいとう}なものにするもの、そして{自分|じぶん}の{背景|はいけい}が{物事|ものごと}の{理解|りかい}にどう{影響|えいきょう}するかについて{論|ろん}じられるようになります。',
   'C1', reading, conv, tags=['historia', 'filosofi', 'kunskapsteori'])
