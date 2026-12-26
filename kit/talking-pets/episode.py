# One episode. who: dog | cat | ham. show='sign' = the dog holds the Cantina board (final CTA lines).
# cap: caption pieces (words in CAPITALS turn yellow). mood: angry squint stare deadpan night silence. close=1: punch-in.
SLUG='02_when_you_leave'
HOOK=['What your pets do','when you LEAVE']
TAGS={'dog':('DESMOND','full-time good boy'),'cat':('MISS PAULETTE','owns the house'),'ham':('LIL TREVOR','professional runner')}
LINES=[
dict(who='dog',gap=.15,say="She say, me coming back in five minutes. Five minutes!",cap=['She say, "Me coming back','in five minutes."','FIVE MINUTES!']),
dict(who='dog',gap=.2,close=1,mood='angry',say="Me wait seven years!",cap=['Me wait SEVEN YEARS!']),
dict(who='cat',say="She gone? Good. Everybody on the kitchen counter.",cap=['She gone? Good.','Everybody on di','KITCHEN COUNTER.']),
dict(who='ham',say="Me open the cage door since Tuesday.",cap=['Me open di cage door','since TUESDAY.']),
dict(who='ham',gap=.6,close=1,mood='deadpan silence',speed=.92,say="Nobody notice.",cap=['Nobody notice.']),
dict(who='dog',gap=.35,mood='angry',say="Who eat the couch? It was like that when we get here!",cap=['Who eat di couch?','It was like dat','when we GET HERE!']),
dict(who='cat',mood='squint',say="She have a camera, you know. Me wave at it every day.",cap=['She have a CAMERA, you know.','Me wave at it every day.']),
dict(who='ham',gap=.45,close=1,mood='silence',speed=.92,say="Wait. The camera, have sound?",ph="wˈeːt! da kˈamrə hav sˈWnd?",cap=['Wait...','Di camera have SOUND?!']),
dict(who='dog',gap=.5,close=1,say="Act normal! Woof.",cap=['ACT NORMAL!','Woof.']),
dict(who='cat',gap=.2,close=1,mood='stare',speed=.9,say="Meow.",cap=['Meow.']),
dict(who='dog',show='sign',gap=.45,say="You want your pet to talk like this? Download Cantina. Right now!",ph="ju wˈaːnt jɔr pˈɛt tə tˈaːk lˈIk dˈɪs? dˈWnlˌoːd kantˈina. rˈIt nˈW!",cap=['You want your pet','to talk like dis?','DOWNLOAD CANTINA!','RIGHT NOW!']),
dict(who='dog',show='sign',gap=.25,speed=.95,say="And bring back snacks.",cap=['And bring back SNACKS.']),
]
CAPTION="""What your pets really do five minutes after you leave the house. 😭🐾

Follow @petstalkback.in for more. ⭐

#madewithcantina #ad #TalkingPets #FunnyAnimals #USA"""
