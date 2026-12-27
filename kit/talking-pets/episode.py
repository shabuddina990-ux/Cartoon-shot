# One episode. who: dog | cat | ham. show='sign' = the dog holds the Cantina board (final CTA lines).
# cap: caption pieces (words in CAPITALS turn yellow). mood: angry squint stare deadpan night silence. close=1: punch-in.
SLUG='07_the_bathroom'
HOOK=['Your pets explain','THE BATHROOM']
TAGS={'dog':('DESMOND','waiting outside the door'),'cat':('MISS PAULETTE','one paw under the door'),'ham':('LIL TREVOR','cleaner than both of them')}
LINES=[
dict(who='dog',gap=.15,mood='angry',say="She go to the bathroom, and she close the door!",cap=['She go to di BATHROOM,','and she CLOSE','di DOOR!']),
dict(who='dog',gap=.4,close=1,mood='silence deadpan',speed=.92,say="What is she hiding in there?",cap=['What is she HIDING','in there?']),
dict(who='cat',say="So me put one paw under the door, just to check on her.",cap=['So me put ONE PAW','under di door,','just to CHECK on her.']),
dict(who='cat',gap=.4,close=1,mood='stare silence',speed=.92,say="She scream. Good. She is alive.",cap=['She SCREAM.','Good.','She is ALIVE.']),
dict(who='dog',say="Then she ask, who wants a bath?",ph="dˈɛn ʃiː ˈask, hˌuː wˈɔnts a bˈæθ?",cap=['Then she ask,','who wants a BATH?']),
dict(who='dog',gap=.35,close=1,mood='deadpan',speed=.95,say="Nobody. Nobody wants a bath.",ph="nˈoːbɑːdi. nˈoːbɑːdi wˈɔnts a bˈæθ.",cap=['NOBODY.','NOBODY wants a bath.']),
dict(who='cat',mood='squint',say="Me wash myself every day, with my own tongue. No water bills.",cap=['Me wash MYSELF','every day, with my','own TONGUE.','No WATER BILLS.']),
dict(who='ham',say="Me take a bath in sand. Me still cleaner than the dog!",ph="mˌiː tˈeːk a bˈæθ ɪn sˈand. mˌiː stˈɪl klˈiːnər dan də dˈɑːɡ!",cap=['Me take a BATH','in SAND.','Me still CLEANER','than di dog!']),
dict(who='dog',mood='angry',say="Now me smell like lavender. The whole street is laughing!",cap=['Now me smell like','LAVENDER.','Di whole street','is LAUGHING!']),
dict(who='dog',say="But when me do my business, she stand there and watch. With a bag!",cap=['But when me do','my BUSINESS,','she STAND THERE','and WATCH.','With a BAG!']),
dict(who='dog',gap=.45,close=1,mood='deadpan silence',speed=.9,say="And me is the weird one?",cap=['And me is di','WEIRD ONE?']),
dict(who='dog',show='sign',gap=.45,say="You want your pet to talk like this? Download Cantina. Right now!",ph="ju wˈaːnt jɔr pˈɛt tə tˈaːk lˈIk dˈɪs? dˈWnlˌoːd kantˈina. rˈIt nˈW!",cap=['You want your pet','to talk like dis?','DOWNLOAD CANTINA!','RIGHT NOW!']),
dict(who='dog',show='sign',gap=.25,speed=.95,say="And leave the door open.",cap=['And leave di door','OPEN.']),
]
CAPTION="""She closes the bathroom door and expects no questions. 😭🛁🐾

Follow @petstalkback.in for more. ⭐

#madewithcantina #ad #TalkingPets #FunnyAnimals #BathTime"""
