# One episode. who: dog | cat | ham. show='sign' = the dog holds the Cantina board (final CTA lines).
# cap: caption pieces (words in CAPITALS turn yellow). mood: angry squint stare deadpan night silence. close=1: punch-in.
SLUG='09_another_dog'
HOOK=['Your pets know you pet','ANOTHER DOG']
TAGS={'dog':('DESMOND','has been betrayed'),'cat':('MISS PAULETTE','not jealous at all'),'ham':('LIL TREVOR','only here for snacks')}
LINES=[
dict(who='dog',gap=.15,mood='angry',say="She come home, and she smell like another dog!",cap=['She come HOME,','and she SMELL like','ANOTHER DOG!']),
dict(who='cat',mood='squint',say="She said she was at work. Nobody at work has fur.",cap=['She said she','was at WORK.','NOBODY at work','has FUR.']),
dict(who='dog',mood='squint',say="Me sniff one shoe. Golden retriever. Two years old. Named Cooper.",cap=['Me sniff ONE SHOE.','GOLDEN RETRIEVER.','Two years old.','Named COOPER.']),
dict(who='ham',close=1,say="Is he big? Is he hungry? Does he like hamsters?",cap=['Is he BIG?','Is he HUNGRY?','Does he like','HAMSTERS?!']),
dict(who='dog',mood='angry',say="She have forty pictures of him on her phone!",cap=['She have','FORTY PICTURES','of him on her PHONE!']),
dict(who='dog',gap=.35,close=1,mood='deadpan silence',speed=.93,say="My birthday got two. One is her finger.",cap=['My BIRTHDAY got TWO.','One is','her FINGER.']),
dict(who='cat',say="Me not jealous. Me just sit on her black pants, until they are orange.",cap=['Me NOT jealous.','Me just SIT on','her BLACK pants,','until they are ORANGE.']),
dict(who='ham',say="She smell like pizza too! Why is nobody talking about the pizza?",cap=['She smell like','PIZZA TOO!','Why is nobody talking','about di PIZZA?!']),
dict(who='cat',gap=.35,mood='squint',say="Desmond. Every morning, you kiss the mailman.",cap=['DESMOND.','Every morning,','you KISS di MAILMAN.']),
dict(who='dog',gap=.45,close=1,mood='deadpan silence',speed=.93,say="That is different. The mailman and me are just friends.",cap=['Dat is DIFFERENT.','Di MAILMAN and me','are JUST FRIENDS.']),
dict(who='dog',show='sign',gap=.45,say="You want your pet to talk like this? Download Cantina. Right now!",ph="ju wˈaːnt jɔr pˈɛt tə tˈaːk lˈIk dˈɪs? dˈWnlˌoːd kantˈina. rˈIt nˈW!",cap=['You want your pet','to talk like dis?','DOWNLOAD CANTINA!','RIGHT NOW!']),
dict(who='dog',show='sign',gap=.25,speed=.95,say="And Cooper, stay off my couch.",cap=['And COOPER,','stay off my COUCH.']),
]
CAPTION="""She pet one dog at the park. Now there is a full investigation. 😭🕵️🐾

Follow @petstalkback.in for more. ⭐

#madewithcantina #ad #TalkingPets #FunnyAnimals #DogMom"""
