# One episode. who: dog | cat | ham. show='sign' = the dog holds the Cantina board (final CTA lines).
# cap: caption pieces (words in CAPITALS turn yellow). mood: angry squint stare deadpan night silence. close=1: punch-in.
SLUG='14_pet_sitter'
HOOK=['Your pets review','THE PET SITTER']
TAGS={'dog':('DESMOND','has not eaten in 9 minutes'),'cat':('MISS PAULETTE','does not exist'),'ham':('LIL TREVOR','jogs at 2 a.m.')}
LINES=[
dict(who='dog',gap=.15,mood='angry',say="She went on vacation, and left us with a teenager!",cap=['She went on','VACATION,','and left us with','a TEENAGER!']),
dict(who='cat',mood='squint',say="She left him four pages of instructions. He read one.",cap=['She left him','FOUR PAGES of','instructions.','He read ONE.']),
dict(who='dog',say="Me told him nobody feed me. Now me get dinner three times!",cap=['Me told him','NOBODY feed me.','Now me get dinner','THREE TIMES!']),
dict(who='ham',close=1,say="He gave me fish food. We do not have a fish!",cap=['He gave me','FISH FOOD.','We do not','HAVE A FISH!']),
dict(who='cat',gap=.4,mood='deadpan silence',speed=.95,say="Me hide for three days. He think she made up the cat.",cap=['Me hide for','THREE DAYS.','He think she','MADE UP di cat.']),
dict(who='dog',say="She call us on video. Me lick the phone, and hang up on her!",cap=['She call us','on VIDEO.','Me LICK di phone,','and HANG UP on her!']),
dict(who='ham',close=1,say="He check on me at two in the morning. Me was jogging!",cap=['He check on me at','TWO in di MORNING.','Me was JOGGING!']),
dict(who='cat',mood='squint',say="He sit in my chair. Me puke in his shoe.",cap=['He sit in','MY CHAIR.','Me PUKE','in his SHOE.']),
dict(who='ham',close=1,say="She is home! Quick! Everybody look hungry!",cap=['She is HOME!','QUICK!','Everybody','LOOK HUNGRY!']),
dict(who='dog',gap=.4,close=1,mood='deadpan silence',speed=.95,say="Me ran right past her, and jump on the teenager!",cap=['Me ran','RIGHT PAST her,','and JUMP on','di TEENAGER.']),
dict(who='cat',close=1,mood='squint',say="Look at her face. Best souvenir ever.",cap=['Look at HER FACE.','BEST SOUVENIR','EVER.']),
dict(who='dog',show='sign',gap=.45,say="You want your pet to talk like this? Download Cantina. Right now!",ph="ju wˈaːnt jɔr pˈɛt tə tˈaːk lˈIk dˈɪs? dˈWnlˌoːd kantˈina. rˈIt nˈW!",cap=['You want your pet','to talk like dis?','DOWNLOAD CANTINA!','RIGHT NOW!']),
dict(who='dog',show='sign',gap=.25,speed=.95,say="She can go back on vacation now.",cap=['She can GO BACK','on VACATION now.']),
]
CAPTION="""She left four pages of instructions. The pet sitter read one. 😭🧳🐾

Follow @petstalkback.in for more. ⭐

#madewithcantina #ad #TalkingPets #FunnyAnimals #PetSitter"""
