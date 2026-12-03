
# 2026 v

## (Dec 3)

22: was a picture of paper. trace it digitally. 
28: increase contrast in preview so background is actually white. must have been a picture of the screen.
17: re-screenshot from pdf so not blurry

made a version of the gallery in reverse chronological order. this is going to quite the combinatorial explosion if i think of anything else. 
at this point might as well have the button to show second slide art be a link and then not need any js. 

## (Dec 2)

interestingly if you ask for a specific python version that isn't the default, 
cloudflare pages rebuilds it from source (i see make -j 4 in the log), which makes sense i guess. 
i'd still rather pin it to something so i can have more faith it will keep working 
if i take another 4 year break but asking for 3.13.3 (the default) speeds it up a lot: 2m -> 12s. 
shocking to me that so few people pin a version that it's not worth just downloading a binary. maybe all the kids use js these days. 

## (Dec 1)

i wanted pretty unicode arrows instead of the words NEXT/PREV, but... it sure looks odd now. 
fascinatingly (without meta charset tag) browser shows junk without a magic header
that -m http.server doesn't send. works when deployed (or file://) regardless. 

what could we possibly be defaulting to if not utf8? firefox and safari agree on the random characters so it would seem that's the rules. 
server is sending the right bytes (i see arrow in response in network tab). 
the junk for → (if i copy paste it) becomes (as utf8) c3 a2 e2 80 a0 e2 80 99. 

# 2022

rest of the owl
