"""Every word the town knows. {a} {b} {c} are people, {p} is a place, {x} is a thing. The rest are lists below."""

THINGS = ["a ladder", "a traffic cone", "a leaf blower", "a very large spoon", "a haunted lamp", "a kazoo", "a rubber chicken", "a canoe", "a single roller skate", "a bag of gravel", "a cape", "a megaphone", "a framed photo of soup", "a bowling ball", "a garden gnome", "an inflatable dolphin", "a typewriter", "a suspicious briefcase", "a unicycle", "a jar of buttons", "a cowboy hat", "a trophy that says 2nd", "a fog machine", "a wooden duck", "an accordion", "a telescope", "a cursed teapot", "a pool noodle", "a lawn chair", "a disco ball", "a fake moustache", "a metal detector", "a tuba", "a lava lamp", "a birdcage with no bird", "a pogo stick", "a sword from a gift shop", "a waffle iron", "a map of a different town", "a beanbag", "a whistle", "a snow globe", "an anvil", "a door", "a parking meter", "a jet ski", "a cardboard robot", "a box labeled DO NOT", "a skateboard", "a grandfather clock"]
FOODS = ["soup", "a corn dog", "cold pizza", "a pickle", "seven pancakes", "a mystery sandwich", "chili", "a whole onion", "nachos", "toast", "a melted sundae", "spaghetti", "a hot dog with no bun", "a bun with no hot dog", "leftover cake", "a baked potato", "one single grape", "egg salad", "a burrito the size of a boot", "gas station sushi", "waffles", "a plain bagel", "cereal with orange juice", "ice cream in the rain", "fried rice", "a cheese wheel"]
ANIMALS = ["goose", "raccoon", "cat", "squirrel", "pigeon", "duck", "goat", "possum", "crow", "turtle", "frog", "chicken", "stray dog", "seagull"]
EXCUSES = """"it was already like that"|"the wind did it"|"I'm on a diet"|"my cousin said it was fine"|"it's for science"|"I'm wearing a hat"|"it's a long story"|"I panicked"|"nobody told me not to"|"it's Tuesday somewhere"|"I thought it was mine"|"that's how they do it in Europe"|"I was asleep"|"it looked lonely" """.strip().split("|")
SAYINGS = """"a wet sock teaches twice"|"never trust a quiet goose"|"soup is just hot weather"|"every door is a maybe"|"you can't un-toast bread"|"the moon owes me money"|"a chair is a bed for sitting"|"if it squeaks, it's working"|"rain is free"|"bees have meetings"|"the best time was 3:15"|"all ladders go down too"|"you only drop it once" """.strip().split("|")
RUMORS = ["the pond is deeper than it looks", "the mayor is two kids in a coat", "the library has a basement", "the bank is out of pens", "the bakery uses store-bought bread", "the town was built on a different town", "the pigeons work for somebody", "there are only 11 real trees", "the clock tower runs on soup", "Earl is actually three people", "the gym teacher can't swim", "the laundromat never closes because it can't", "the geese are organized", "the park bench is worth millions", "somebody is hiding a pony"]
HOBBIES = ["juggling", "yoga", "birdwatching", "knitting", "magic tricks", "competitive napping", "karate", "whittling", "beatboxing", "tap dancing", "bird calls", "pottery", "parkour", "puppetry", "chess", "lifting medium weights", "bagpipes", "stand-up comedy", "bonsai", "falconry without the falcon"]
FEELINGS = ["proud", "betrayed", "hungry", "unstoppable", "suspicious", "calm", "dizzy", "brave", "confused", "important", "sleepy", "nostalgic", "electric", "unwell", "hopeful", "damp"]
DREAM_WHO = ["a horse in a suit", "their third grade teacher", "a talking sandwich", "the moon", "forty identical dogs", "a polite shark", "their own elbow", "a librarian made of fog", "a king with no kingdom", "a very tall baby", "an owl named Greg", "the inventor of stairs"]
DREAM_WHAT = ["asked for directions", "sold them a bridge", "won an argument", "was driving the bus", "knew their password", "ate the roof", "taught them to fly, badly", "was the mayor", "wouldn't stop clapping", "owed them nine dollars", "had their face", "gave them a parade"]
SOUNDS = ["a honk", "a thud", 'somebody whispering "no"', "one clap", "distant accordion music", "a door that isn't there closing", "a long, slow creak", "a microwave finishing", "marbles", "a very small bell", "laughing, then coughing", "a splash"]
SHOPS = ["{n}'s Pancakes|food", "{n}'s Used Hats|shop", "The Soup Station|food", "Just Ladders|shop", "{n}'s Karate|fun", "The Museum of Spoons|fun", "Mini Golf|fun", "{n}'s Records|shop", "The Aquarium|water", "Tiny Cinema|fun", "Noodle Hut|food", "The Goose Office|work", "{n}'s Pet Shop|shop", "The Other Bank|work", "Roller Rink|fun", "{n}'s Smoothies|food", "Observatory|fun", "Candle Barn|shop", "The Taco Boat|water", "Bowling Alley|fun", "Rose Garden|park", "Weather Office|work", "Bagel Tower|food", "{n}'s Costumes|shop", "The Maze|park", "Swimming Pool|water", "Radio Station|work", "Escape Room|fun", "{n}'s Pickles|food", "Skate Park|park", "The Tiny Zoo|park", "Train Station|work"]
HOUSES = ["Oak House", "Aspen House", "Walnut House", "Spruce House", "Hazel House", "Juniper House", "Poplar House", "Magnolia House"]
NEWCOMERS = ["Nadia|runs a podcast|narrates everything", "Uncle Rob|is nobody's uncle|insists on it", "Tilly|dog walker|gets walked by the dogs", "Captain Frank|retired captain|never says of what", "Yuki|makes tiny chairs|sits in none of them", "Bartholomew|accountant|goes by Bart, hates it", "Rosa|bus driver|has no bus", "Zed|DJ|only owns one song", "Gwen|detective|suspects herself", "Milo|inventor|has invented stairs again", "Aunt Peg|quilter|quilts under pressure", "Felix|magician|can't find the rabbit", "Odette|ballet teacher|teaches in boots", "Big Tony|barber|only does one haircut", "Sam|weather reporter|always surprised by weather", "Ingrid|carpenter|builds everything slightly tall", "Cosmo|astronomer|afraid of the dark", "Pearl|jeweler|only sells one earring at a time", "Rufus|security guard|guards a bench", "Winnie|beekeeper|on good terms with nine bees", 'Desmond|poet|rhymes everything with "orange"', "Hattie|pilot|gets carsick", "Ludo|is a chess champion|only plays checkers", "Mabel|runs a museum|it's all Mabel's own stuff", "Oscar|plumber|cries easily", "Vera|chef|puts raisins in it", "Gus|bricklayer|proud of one brick", "Ivy|photographer|always has a thumb in it", "Norm|is average|remarkably so", "Zelda Finch|bird expert|birds disagree", "Percy|is a butler|works for nobody", "Trixie|stunt driver|parks beautifully"]

# --- Small moments: (who's needed, where, text). Where: any, or kinds of place, or home ---
SMALL = """
1|any|{a} tripped over nothing and blamed {b}.
1|any|{a} waved at a mannequin at {p} and waited for an answer.
1|any|{a} said "you too" when nobody had said anything.
1|any|{a} walked into {p}, forgot why, and left.
1|any|{a} is telling people that {rumor}.
1|any|{a} started learning {hobby}. It is not going well.
1|any|{a} practiced {hobby} at {p} until somebody asked them to stop.
1|any|{a} looked at {p} for a while and felt {feeling}.
1|any|{a} told a stranger {saying} and walked off.
1|any|{a} ate {food} standing up.
1|any|{a} got into a staring contest with a {animal}. The {animal} won.
1|any|A {animal} followed {a} all the way to {p}.
1|any|{a} named a {animal} {name2}. The {animal} did not agree to this.
1|any|{a} found a dollar outside {p} and bragged about it. +1
1|any|{a} dropped their keys, picked them up, and dropped them again.
1|any|{a} held the door at {p} for eleven people and is now stuck there.
1|any|{a} sneezed so loud that {p} went quiet.
1|any|{a} tried to high five a street sign.
1|any|{a} read a whole sign at {p} out loud, slowly.
1|any|{a} parked across three spaces. {a} does not have a car.
1|any|{a} lost a race against a paper bag.
1|any|{a} did one push-up and told everybody at {p}.
1|any|{a} took a picture of {p}. It's mostly thumb.
1|any|{a} feels {feeling} and won't say why.
1|any|{a} is wearing their shirt backwards. It's been hours.
1|any|{a} got a splinter from a handshake.
1|any|{a} counted the windows at {p} twice and got two answers.
1|any|{a} asked a {animal} for advice and seems happy with it.
1|any|{a} whistled the same four notes for half an hour.
1|any|{a} pushed a door that says pull. Then again.
1|any|{a} sat on a bench and told the bench everything.
1|any|{a} is trying to return {food} without a receipt.
1|any|{a} bet {b} five bucks that a {animal} could read. {b} is five bucks richer. $b5
1|any|{a} stared into {p}'s window, then realized people were inside.
1|any|{a} has decided to only walk in straight lines today.
2|any|{a} and {b} argued about whether {food} counts as a meal. -2
2|any|{a} told {b} a joke. {b} laughed before the ending. +2
2|any|{a} borrowed ten bucks from {b} and said the word "tomorrow". $a10 -1
2|any|{a} and {b} did the thing where you both step the same way. Six times. +1
2|any|{a} taught {b} a secret handshake. It takes four minutes. +4
2|any|{a} waved at {b}. {b} was waving at somebody else. -1
2|any|{a} and {b} split {food} and it got awkward. -1
2|any|{a} gave {b} a nickname. {b} hates it. -3
2|any|{a} gave {b} a compliment by accident. +3
2|any|{b} asked {a} for help. {a} said {excuse}. -2
2|any|{a} and {b} agreed on something, then checked if they were sick. +2
2|any|{a} beat {b} at rock paper scissors, nine to nothing. -1
2|any|{a} told {b} that {rumor}. {b} already knew. +1
2|any|{a} tried to impress {b} with {hobby}. {b} left halfway through. -1
2|any|{a} and {b} sat at {p} and said nothing. It was nice. +4
2|any|{a} saved {b} a seat at {p}. +3
2|any|{a} bought {b} {food}. {b} cried a little. +5
2|any|{a} spelled {b}'s name wrong on purpose. -2
2|any|{a} and {b} both think they invented {food}. -2
2|any|{a} asked {b} "do I look {feeling} to you?" and {b} said yes. +1
f|food|{a} ordered {food} at {p} and sent it back for being "too loud".
f|food|{a} asked {p} for a menu and read it like a novel.
f|food|{a} put way too much salt on {food} and ate it out of pride.
f|food|{a} tipped {p} in buttons.
f|food|{a} is on a third plate of something at {p}. Nobody knows what it is.
f|food|{a} asked for {food} "but make it sad". {p} knew exactly what that meant.
s|shop|{a} spent an hour at {p} and bought one screw.
s|shop|{a} tried to haggle at {p} and somehow paid more. $a-4
s|shop|{a} asked {p} if they had this in blue. It was a wall.
u|fun|{a} got lost inside {p}. It is one room.
u|fun|{a} got banned from {p}, apologized, and got un-banned.
u|fun|{a} set a record at {p}. Nobody was keeping records.
w|work|{a} stood in the wrong line at {p} for forty minutes.
w|work|{a} filled out a form at {p} about losing a form.
w|work|{a} asked to speak to whoever is in charge at {p}. It was them.
k|park|{a} fell asleep at {p} and woke up with a {animal} on them.
k|park|{a} flew a kite at {p}. The kite had other plans.
k|park|{a} raced a squirrel up a tree at {p} and is still up there.
r|water|{a} skipped a rock at {p}. It skipped back.
r|water|{a} fell in at {p} and said it was on purpose.
r|water|{a} fed the ducks at {p}. The ducks want more. The ducks want everything.
j|any|{a} {job}, but not today, apparently.
j|any|{b} described {a} as "{trait}". {a} is thinking about it.
j|any|{a} gave a long speech about being somebody who {job}.
o|any|{a} showed {b} {x}. {b} was not ready.
o|any|{a} brought {x} to {p} and won't explain.
o|any|{a} polished {thex} again. It's the third time today.
o|any|{a} asked {b} to hold {thex} for "one second". It's been an hour.
o|any|{a} left {thex} at {p}, ran back, and hugged it.
o|any|{b} offered {a} forty bucks for {thex}. {a} was offended.
g|shop,food,fun|{a} bought {x} at {p}. There was no plan. $a-8 @get
g|any|{a} found {x} in a bush near {p} and kept it. @get
l|any|{a} lost {thex} somewhere near {p}. @lose
l|any|{a} gave {thex} to {b}. {b} said "oh" for a long time. +4 @give
l|any|{a} traded {thex} for {food}. Worth it. @lose
l|any|{b} borrowed {thex} from {a}. {a} will never see it again. -3 @give
h|any|{a} is still talking about the time {past}
h|any|{a} told {b} the story of how {past} {b} was there.
h|any|A tourist asked {a} if it's true that {past} {a} charged them two bucks. $a2
R|any|{a} forgot an umbrella and is using {food}.
R|any|{a} jumped in a puddle. The puddle was deeper than expected.
R|any|{a} and {b} are sharing one umbrella and both are wet. +3
R|any|{a} yelled at the rain. It rained harder.
S|any|{a} built a snowman that looks a lot like {b}. {b} saw it. -1
S|any|{a} slipped on the ice outside {p} and turned it into a dance.
S|any|{a} hit {b} with a snowball and hid behind {p}. -1
S|any|{a} is trying to sell snow. $a1
1|any|{a} has been walking behind {b} for ten minutes and it's too late to say anything.
1|any|{a} tried on glasses that aren't theirs and saw everything.
1|any|{a} said "watch this" at {p}. Nobody was watching.
1|any|{a} keeps saying "long story short" and then telling all of it.
1|any|{a} did a cartwheel at {p}. Most of one.
1|any|{a} got a phone call and just listened. For an hour.
1|any|{a} is whispering to a parking meter.
1|any|{a} ate {food} and said it tasted like a Wednesday.
1|any|{a} applauded a {animal} for crossing the road.
1|any|{a} fixed a wobbly table at {p} with {food}.
1|any|{a} asked {p} for the wifi password and got a life story.
1|any|{a} is carrying one shoe. It isn't theirs.
1|any|{a} pressed every button at {p}.
1|any|{a} said {saying} to a full room at {p}. Silence.
1|any|{a} wrote a strongly worded letter to a {animal}.
1|any|{a} gave directions to {p}. They were for a different town.
1|any|{a} laughed at something from last week.
1|any|{a} did a very slow lap around {p}.
1|any|{a} is allergic to {p} now, apparently.
1|any|{a} got stuck in a chair at {p} and acted like it was on purpose.
1|any|{a} made a sandcastle at {p}. There's no sand there.
1|any|{a} opened an umbrella indoors at {p}. Everybody left.
1|any|{a} has a new theory: {rumor}.
1|any|{a} bought {food} for a {animal}. It wanted the receipt. $a-3
1|any|{a} came to {p} dressed for a different event.
1|any|{a} took the long way to {p} and is proud of it.
1|any|{a} found a note that says {saying}. It's in their own handwriting.
1|any|{a} tried to pet a {animal} that turned out to be a hat.
1|any|{a} is grading everybody at {p}. Highest so far: C plus.
1|any|{a} moved a chair at {p} one inch. Much better.
2|any|{a} and {b} are having a contest to see who cares less. Both are losing.
2|any|{a} started a slow clap for {b}. It stayed slow. +1
2|any|{a} asked {b} to describe {p} in one word. {b} used nine. +1
2|any|{a} told {b} "we need to talk", then forgot about what. -1
2|any|{a} and {b} carried a couch past {p}. Neither of them owns a couch. +3
2|any|{a} drew a picture of {b}. {b} asked why there's a tail. -1
2|any|{a} and {b} started a club. The only rule is {saying}. +4
2|any|{a} thanked {b} for something somebody else did. {b} took it. +1
2|any|{a} guessed {b}'s age and had to leave {p}. -3
2|any|{a} is teaching {b} {hobby}. {b} is already better at it. +2
2|any|{b} caught {a} talking to a {animal} about them. -2
2|any|{a} and {b} raced to {p}. A {animal} beat both. +2
2|any|{a} made {b} promise not to tell. {b} told {p}. -4
2|any|{a} sold {b} a map of {p}. It's a drawing of a door. $a5 $b-5
f|food|{a} asked what's good at {p}. Everybody looked at the floor.
f|food|{a} proposed a toast at {p}, to toast.
f|food|{a} sent {food} to {b}'s table at {p}. With a note. The note says "eat it". +1
s|shop|{a} returned something to {p} that was never from {p}.
s|shop|{a} works at {p} now, because they stood there too long.
u|fun|{a} asked {p} for a refund on a good time.
w|work|{a} rang the little bell at {p} and ran.
w|work|{a} borrowed a pen from {p} three years ago and brought it back today.
k|park|{a} had a picnic alone at {p}. A {animal} made it two.
k|park|{a} is burying something at {p} and humming.
r|water|{a} caught a boot at {p}. It fits.
r|water|{a} asked {p} how it was doing. It rippled.
j|any|{a} got recognized as "the one who {job}" and signed a napkin.
o|any|{a} entered {thex} in a contest at {p}. It came in third.
o|any|{a} named {thex} {name2}.
F|any|{a} and {b} finished each other's sentences, both wrong. +2
F|any|{a} and {b} have matching hats now. It's a whole thing. +4
E|any|{a} crossed the street to avoid {b}. {b} also crossed the street. -1
E|any|{a} wrote "{b} stinks" in the dust at {p}. -3
E|any|{a} and {b} are having a loud conversation through {name2}. -1
E|any|{a} and {b} made eye contact at {p}. A {animal} left the area. -1
1|any|{a} is walking {food} on a leash. Nobody has said anything yet.
1|any|{a} started a slow clap at {p}. It never got faster.
1|any|{a} got lost in {p}, which has one room.
1|any|{a} wrote a strong letter to a {animal}.
1|any|{a} held a tiny funeral for {food}.
1|any|{a} tried to pay at {p} with a really good story.
1|any|{a} bowed after sitting down at {p}.
1|any|{a} asked {p} if it does birthdays. It does not matter what {p} is.
1|any|{a} lost a thumb war against themselves.
1|any|{a} is walking backwards so the day lasts longer.
1|any|{a} told a {animal} to act natural.
1|any|{a} found a map, followed it, and ended up at {p} again.
1|any|{a} put a sign outside {p} that just says "soon".
1|any|{a} practiced their signature on a napkin and then autographed {p}.
1|any|{a} yelled "I'm fine" from very far away.
1|any|{a} is wearing two hats in case one gets tired.
2|any|{a} challenged {b} to a walk-off. Neither of them knows what that is. +2
2|any|{a} and {b} high fived and missed. They are both pretending it was planned. +2
2|any|{a} told {b} a secret. {b} already told {a} that one. -1
2|any|{a} and {b} agreed to meet at {p} and waited on opposite sides of it. -1
2|any|{a} drew {b} as a {animal}. {b} wants a copy. +4
2|any|{a} finished {b}'s sentence. It was the wrong sentence. -2
"""

# Things that happen at one exact time every year, in the town's own time: month-day hour:minute.
# {a} and {b} are two different people, {p} is a place that's open.
CALENDAR = {
    "12-31 18:00": "It's New Year's Eve. {a} is already wearing the hat.",
    "12-31 20:00": "{a} wrote ten resolutions and lost the list by the time they stood up.",
    "12-31 21:30": "Everybody is walking to Town Hall for the countdown. {b} brought the wrong kind of chips.",
    "12-31 23:00": "{a} started the countdown an hour early and refuses to stop.",
    "12-31 23:50": "{a} climbed up to fix the big clock at Town Hall. It was right before.",
    "12-31 23:59": "The whole town is counting at Town Hall. Nobody agrees on the number.",
    "01-01 00:00": "HAPPY NEW YEAR! The whole town cheered at Town Hall. The geese cheered later, on their own time.",
    "01-01 00:15": "{a} hugged {b} for the new year and it went on a little too long.",
    "01-01 08:00": "It's a new year. {a} went for a run, which nobody has ever seen before.",
    "01-01 12:00": "{a} gave up on the running at noon. It was a good year for it.",
    "02-02 07:30": "{a} asked a groundhog about the weather. It asked for a lawyer.",
    "02-14 09:00": "{a} got a card that just says \"you know who this is.\" {a} does not.",
    "03-14 15:14": "Free pie at {p} for exactly one minute. {a} got eleven slices.",
    "04-01 08:00": "Every sign in town was swapped overnight. {a} has been shopping at the wrong place for an hour.",
    "07-04 21:00": "The fireworks went off over {p}. {a} clapped for every single one.",
    "10-31 18:30": "{a} is dressed as {b} for Halloween. {b} doesn't think it looks like them. It does.",
    "11-01 08:00": "{a} is buying all the leftover candy at {p} and making no eye contact.",
    "12-24 20:00": "It got very quiet and very cozy at {p}. {a} fell asleep in a chair with a hat on.",
    "12-25 09:00": "{a} got a ladder from {b}. {b} got a ladder from {a}. Best morning of the year.",
}

NIGHT = """
{a} dreamed that {dwho} {dwhat}.
{a} talked in their sleep. It was mostly the word "soup".
{a} woke up, checked the fridge, and went back to bed disappointed.
{a} is awake thinking about something they said in 2009.
{a} ate {food} in the dark at 100 percent speed.
{a} heard {sound} outside and decided it was none of their business.
{a} rolled over and is now fully off the bed.
A {animal} walked down the middle of the road like it owns {p}.
A {animal} got into the trash behind {p}. It has a system.
Two {animals} had a meeting outside {p}.
The light at {p} flickered twice. Nobody was there to see it.
{sound2} came from {p}. Then nothing.
Earl walked past {p}, nodded at nothing, and kept going.
Earl is at {p}. {p} is closed.
Earl wrote something down, looked at {p}, and crossed it out.
Earl shook hands with a {animal}. It looked official.
Every light near {p} went off for one second. Then they came back.
A shopping cart rolled past {p} on its own.
{a} is snoring. {b} can hear it from across town.
{a} got up for water and stepped on something. The town heard about it.
{a} fell asleep with the TV on. The TV is watching {a} now.
The wind moved a chair outside {p}. It looks better there.
{a} set nine alarms and turned off all of them in advance.
{a} is sleepwalking near {p}. Very polite about it.
Fog rolled in around {p}, stayed a bit, and left without buying anything.
Somebody left the door at {p} open. The {animal} is inside.
{a} had the same dream again: {dwho} {dwhat}.
{a} and {b} are both awake and don't know it.
{a} dreamed about {b}. In the dream, {b} {dwhat}.
{a} is having a dream where {dwho} runs {p}.
{a} dreamed they were {feeling}. Woke up {feeling2}.
{a} dreamed about {food}. It dreamed back.
{a} woke up at the best part: {dwho} finally {dwhat}.
{a} wrote down a dream. In the morning it'll just say "{food}".
{a} dreamed that {rumor}.
{a} just remembered they left {food} at {p}.
{a} sat up, said {saying}, and went back to sleep.
{a} is practicing {hobby} in the dark. The neighbors know.
{a} is winning an argument with {b} in the shower.
{a} can't sleep and has sorted every sock by how {feeling} it looks.
{a} checked if the door was locked. It was. It still is. Checking again.
{a} is looking out the window at a {animal}. The {animal} is looking in.
{a} texted {b} "you up?" by mistake. {b} was up.
{a} called {b} about {food}. It couldn't wait.
{a} tried counting sheep and got a {animal}.
{a} is asleep with one eye open. The other one is the problem.
{a} turned the pillow over to the cold side. Best moment of the week.
{a} and {b} had the same dream and will never find out.
Somebody is playing {hobby2} music far away. Nobody knows what that means.
The vending machine near {p} hummed a song.
A {animal} is asleep on the steps of {p}.
A {animal} looked at the moon for a long time.
{sound2} came from under {p}.
The sign at {p} buzzed, said "PEN", and went dark.
A leaf blew all the way from {p} to somewhere better.
A {animal} tried the door at {p}. Then the window. Then it knocked.
The clock at {p} struck thirteen. Everyone let it.
Earl paid a {animal} in cash.
Earl opened a door at {p} that nobody has seen before. Closed it.
Earl waved up at the roof of {p}. Something waved back.
Earl is carrying a ladder away from {p}. They arrived without one.
Earl ate {food} on a bench and checked the time every ten seconds.
Earl said "not yet" to {p} and left.
Quiet. Even the {animals} are asleep.
A car drove up to {p} slowly, changed its mind, and drove back.
The moon came out over {p} for exactly one minute.
{a} dreamed about a second town. It had the same people but better parking.
{a} dreamed that {b} was a {animal}. Nothing else was different.
{a} dreamed {p} was underwater and everybody was fine with it.
{a} laughed out loud in their sleep. {b} would like to know why.
{a} woke up, said "{p}" very clearly, and has no memory of it.
{a} opened the curtains, saw a {animal}, and closed the curtains.
{a} is eating {food} over the sink so it doesn't count.
{a} started one chapter four chapters ago.
{a} has been "about to go to bed" since nine.
{a} bought something online called "{hobby} for beginners." It's arriving in six weeks.
{a} is reading old messages from {b} and getting {feeling} all over again.
{a} tried sleeping on the other side of the bed. It's a different country over there.
{a} heard {sound} from the kitchen and blamed the kitchen.
{a} lost the blanket at some point tonight. The investigation is open.
{a} remembered {b}'s birthday. It was in the spring.
{a} woke up sure that today is Saturday. It isn't. It's barely today.
{a} found {food} in a coat pocket at a very bad time to find it.
{a} is lying completely still and being {feeling} about it.
{a} rehearsed a phone call to {p}. It went badly even in rehearsal.
{a} put on one sock, thought about it, and went back to bed like that.
{a} whispered {saying} to the ceiling. The ceiling has heard it before.
{a} dreamed of winning the lottery and spending it all on {food}.
{a} had a nightmare about {hobby}. There was a judge.
{a} keeps hearing {sound}. It's the pipes. It's probably the pipes.
{a} looked up "can a {animal} hold a grudge" and is reading page nine.
{a} and {b} waved at each other from their windows and will never bring it up.
A {animal} sat outside {p} until the light went off, then left like its shift was over.
A {animal} is on the roof of {p}. It got there somehow.
A {animal} and Earl looked at each other for a while. Earl went first.
Two {animals} ran past {p}. One of them had a sandwich.
{sound2} came from the roof of {p}, then a pause, then an apology.
The front window of {p} fogged up from the inside.
Somebody left a chair facing the wall outside {p}.
The phone at {p} rang eleven times. On the twelfth, it stopped itself.
The awning at {p} let go of all its water at once.
A paper bag did a full lap around {p}.
The mannequin in the window of {p} is facing the other way now.
The cooler at {p} turned itself on and is very proud of it.
A balloon came down behind {p}. It's from a party nobody remembers.
All the birds on the roof of {p} moved over by one.
Somebody mopped the sidewalk in front of {p} and didn't leave a name.
The streetlight by {p} went pink for a second, then acted normal.
A bus nobody has a schedule for stopped at {p}. No one got off.
Earl counted the windows on {p} and got a different number than last night.
Earl left {food} on the steps of {p} with a note that says "for later."
Earl is standing very still next to {p}. A {animal} is copying him.
Earl returned a library book through the mail slot at {p}. It isn't the library.
Earl tapped twice on the wall of {p}. The wall tapped back once.
Earl swept the path to {p} and then walked on the grass.
Earl set his watch to the clock at {p}, then set the clock to his watch.
It's so quiet at {p} that you can hear the signs.
The stars came out over {p}. One of them left early.
"""

# --- Stories: they play out over hours or days. Each step: shortest wait, longest wait (minutes), text, what changes ---
# Changes: +N/-N friendship a-b, $aN money, fx=NAME, big, st=burned/open/closed, get/lose, marry, split, mayor, new, build, leave, mood words
STORIES = {
"lookalike": ["town",
  "0|0|Somebody put a statue outside {p} overnight. It looks a little like {a}.|big",
  "60|300|{a} says it's a coincidence and has started standing like that.|",
  "60|400|{b} looked closer. The statue is made of {food}.|",
  "100|600|A {animal} ate the statue's arm. {a} is taking it personally.|",
  "100|600|The statue is gone. {a} still stands outside {p} sometimes, holding the pose.|big"],
"hole": ["town",
  "0|0|There's a hole outside {p}. It wasn't there yesterday.|",
  "30|200|{a} dropped a coin in the hole and is still waiting for the sound.|",
  "60|400|{b} yelled hello into the hole. The hole said it was busy.|big",
  "100|600|{a} put a very small fence around the hole. The hole seems happy.|",
  "100|700|The hole closed up. {b} left flowers.|big"],
"recordtry": ["pair",
  "0|0|{a} and {b} are trying to break the world record for standing at {p}.|+3",
  "60|300|{b} sat down for a second. {a} is pretending not to have seen it.|",
  "60|300|A {animal} has been standing at {p} longer than both of them.|",
  "60|400|The {animal} broke the record. {a} and {b} carried it around on their shoulders.|+10 big fx=party"],
"law": ["mayor",
  "0|0|Mayor {a} passed a new law: no {hobby} before noon.|at=Town Hall big",
  "30|200|{b} was caught {hobby} at 11:58.|",
  "30|200|Mayor {a} gave {b} a ticket and then a high five.|+6",
  "200|900|Mayor {a} forgot about the law and broke it in front of everybody.|big",
  "20|120|Mayor {a} paid the fine to Mayor {a}. There was a small ceremony.|at=Town Hall"],
"speech": ["mayor",
  "0|0|Mayor {a} is giving a speech at {p}. It opens with {saying}.|",
  "5|30|Mayor {a}'s speech is just jokes now. {b} is crying laughing.|+5",
  "5|30|{c} asked Mayor {a} about the roads. Mayor {a} did an impression of a road.|",
  "5|30|The speech is over. Nothing got fixed and everybody feels great.|big fx=party"],
"challenge": ["mayor",
  "0|0|{b} is running against Mayor {a}. The slogan is \"Why Not\".|big",
  "100|600|{b} debated Mayor {a}. Mayor {a} answered every question with \"your mom\".|at=Town Hall",
  "100|600|{b} is voting for Mayor {a}.|+10",
  "60|300|Mayor {a} won again, with 112 percent of the vote.|at=Town Hall big fx=party"],
"ribbon": ["mayor",
  "0|0|Mayor {a} got giant scissors and is cutting every ribbon in town.|",
  "20|120|Mayor {a} ran out of ribbons and cut {b}'s shoelaces. Everyone clapped.|-3",
  "20|120|Mayor {a} officially opened a door at {p}. It was already open.|big fx=party",
  "60|400|Somebody hid the giant scissors. Mayor {a} is using a very small pair.|"],
"holiday": ["mayor",
  "0|0|Mayor {a} declared today {b} Day. {b} found out from a banner.|big fx=party",
  "30|120|{b} has to wear {x} until {b} Day is over. It's the law.|",
  "60|300|{c} is jealous and wants a Day too.|",
  "60|300|Mayor {a} gave {c} an Afternoon.|+3 big"],
"leave": ["leaver",
  "0|0|{a} has been looking at a suitcase all day.|",
  "300|1500|{a} is selling everything on the lawn. It's one lamp. Everybody wants it.|",
  "600|2000|{a} left town to see what's past the hill. {b} waved until it got weird.|leave big"],
"closing": ["closer",
  "0|0|{p} is having a closing sale. It's been closing for years, but this time there's a sign.|",
  "600|2000|{a} bought the last thing at {p}. It was the doorknob.|",
  "300|1500|{p} closed for good and got folded up and carried away. The grass is already back.|gone big"],
"clock": ["town",
  "0|0|The clock on Town Hall is running backwards. {a} has decided to be younger.|at=Town Hall",
  "60|400|{a} asked to be paid by the Town Hall clock and now owes the town money.|$a-20 at=Town Hall",
  "100|600|{b} climbed up to fix the clock and found a {animal} running it.|big at=Town Hall",
  "60|400|They gave the {animal} a small coat. The clock has been perfect ever since.|big at=Town Hall"],
"bench": ["pair",
  "0|0|{a} and {b} both say the bench outside {p} is theirs.|-6",
  "60|300|{a} painted a line down the middle of the bench. {b} painted a better line.|-4",
  "100|600|The bench outside {p} is now two countries. You need a passport.|big",
  "200|900|{c} sat across the border by accident. There will be talks.|",
  "100|600|{a} and {b} signed a peace treaty on a napkin. The bench is one bench again.|+25 big fx=party"],
"box": ["town",
  "0|0|A box got delivered to {p}. It's humming.|",
  "60|400|{a} put an ear on the box and said \"oh, okay\" and won't say more.|",
  "100|700|Everybody has a guess about the box at {p}. {b} thinks it's {food}.|",
  "200|900|They opened the box at {p}. It was a smaller box. Also humming.|big",
  "600|2000|Somebody mailed the box back. A thank-you card came the next minute.|big"],
"dinner": ["town3",
  "0|0|{a} invited {b} and {c} over for {food}.|+3",
  "100|400|{b} brought {x} to {a}'s dinner. {c} brought nothing and pointed at it.|",
  "20|90|{a}'s dinner is on the floor. A {animal} says thank you.|",
  "10|60|{a}, {b} and {c} are eating cereal at {p} and it's the best night in weeks.|+12 big fx=heart"],
"record": ["town",
  "0|0|{a} is going for the world record for {hobby}.|",
  "200|900|{a} is still going. {b} is counting and has lost count.|",
  "200|900|{a} broke the world record. The record office says that isn't a record.|big",
  "60|400|{b} framed the letter from the record office. It's the nicest letter anyone in town ever got.|+10"],
"swap": ["pair",
  "0|0|{a} and {b} are swapping jobs for a day.|+2",
  "60|300|{a} is great at {b}'s job. {b} has seen this and is sitting down.|-3",
  "60|300|{b} broke something at {a}'s job that nobody knew could break.|big fx=smoke",
  "60|300|{a} and {b} swapped back and hugged for a long time.|+12"],
"fire": ["town", "p:food,shop,fun",
  "0|0|Smoke is coming out of {p}. {a} says {excuse}. |fx=smoke",
  "2|6|{p} is on fire. {a} is standing outside holding {food}.|big fx=fire",
  "3|8|Big Steve showed up at {p} with the hose. It's the wrong hose.|fx=fire",
  "4|15|The fire at {p} is out. So is {p}.|big st=burned fx=smoke",
  "30|120|{a} is suing the fire.|",
  "200|600|The fire did not show up to court. {a} won by default and got $40. |$a40 big",
  "600|1500|{a} started fixing {p} with tape.|",
  "900|2400|{p} is open again. It smells like smoke and confidence.|st=open big fx=party"],
"romance": ["pair:friends",
  "0|0|{a} laughed way too hard at something {b} said at {p}.|+4 fx=heart",
  "60|300|{a} asked {b} to get {food} sometime. {b} said \"like, now?\"|+5 fx=heart",
  "60|400|{a} and {b} are on a date at {p}. Everyone is watching.|+6 fx=heart big",
  "600|2000|{b} gave {a} {x}. {a} said it's the nicest thing anyone's ever done.|+6 fx=heart getx",
  "1500|5000|{a} got down on one knee in front of {b}. {a} was tying a shoe. {b} said yes anyway.|+20 fx=heart big",
  "1500|4000|{a} and {b} got married at {p}. {c} cried the whole time and won't say why.|marry fx=party big"],
"breakup": ["married",
  "0|0|{a} and {b} are arguing about how to load a dishwasher.|-10",
  "60|400|{b} is sleeping in a tent in front of {p}.|-10",
  "400|1500|{a} apologized with {food}. {b} is thinking about it.|+8",
  "200|900|{a} and {b} made up. They're throwing out the dishwasher.|+25 fx=heart big"],
"feud": ["pair",
  "0|0|{a} says {b} stole {thex}. {b} says {excuse}.|-10",
  "20|90|{a} put up a sign at {p}: \"{b} KNOWS WHAT THEY DID\".|-6",
  "20|120|{b} put up a bigger sign.|-6",
  "60|300|{a} is suing {b}. Both of them hired Priya.|-10 big",
  "300|1500|Court is in session: {a} against {b}. Priya is arguing with herself and losing.|at=The Courthouse big",
  "20|60|The judge asked to see {thex}. The judge has been sitting on it.|at=The Courthouse",
  "10|40|Verdict: {a} and {b} have to share {thex}. {a} gets weekends.|+15 big at=The Courthouse"],
"goose": ["town", "p:work,food,shop,fun",
  "0|0|A goose walked into {p} and sat down.|fx=goose",
  "5|30|Officer Dan was called about the goose at {p}. Officer Dan is in the car with the doors locked.|fx=goose",
  "20|90|The goose now runs {p}.|fx=goose big",
  "30|200|{a} asked the goose at {p} for a raise and got one.|$a20 fx=goose",
  "100|500|Honestly, {p} has never run better.|fx=goose",
  "200|900|The goose left {p} without a word. {a} is taking it hard.|big"],
"election": ["town3",
  "0|0|There's going to be an election. {a}, {b} and {c} are all running for mayor.|big",
  "60|300|{a} promises free {food} for everybody.|",
  "60|300|{b} promises to find out what the noise is.|",
  "60|300|{c} promises nothing and is winning.|",
  "200|600|The debate at Town Hall ended when {a} brought out {x}.|at=Town Hall big",
  "300|900|Everybody voted. There are more votes than people.|at=Town Hall",
  "30|120|{w} is the new mayor. First act: a nap.|mayor big fx=party at=Town Hall"],
"band": ["pair",
  "0|0|{a} and {b} are starting a band. Neither one owns an instrument.|+6",
  "100|500|The band is called {band}.|+2",
  "100|600|{band} practiced at {p}. A {animal} asked to join and was better.|fx=music",
  "500|2000|{band} played their first show at {p}. They only know one song and it's 40 minutes long.|fx=music big",
  "300|1500|{band} broke up over who gets to stand in the middle.|-15 big",
  "2000|6000|{band} is back together. The {animal} is the lead singer now.|+20 fx=music big"],
"pet": ["town",
  "0|0|{a} can't find a {animal} they never told anyone about.|",
  "30|120|{a} put up posters. The drawing looks exactly like {b}.|",
  "30|200|Three people turned in {b}.|",
  "60|400|The {animal} was at {p} the whole time, being served {food}.|big fx=heart",],
"giant": ["town",
  "0|0|{a} is growing a pumpkin behind {p}. It's normal sized. For now.|",
  "600|1500|{a}'s pumpkin is bigger than {b}.|",
  "600|1500|{a}'s pumpkin is blocking the road. Traffic has been told to wait.|big",
  "300|900|{b} is living in {a}'s pumpkin.|",
  "300|1200|{a}'s pumpkin rolled down the hill and into {p}. Everybody's having pie.|big fx=party"],
"move_in": ["new",
  "0|0|A moving truck stopped in front of {p}. It has {x} tied to the roof.|",
  "10|40|{n} moved into town. {n} {job}. So far: {trait}.|new big fx=party"],
"build": ["newplace",
  "0|0|{a} is standing in an empty lot, pointing. Something is getting built.|build",
  "200|700|The walls are up at {q}. One of them is upside down.|",
  "200|900|{b} is up on the roof of {q} and has forgotten how to get down.|",
  "300|1200|{q} is open! {a} cut the ribbon with {x}.|finish big fx=party"],
"heist": ["pair",
  "0|0|Somebody stole every left shoe at {p}.|",
  "30|200|Officer Dan is looking for a suspect with two left feet.|",
  "60|400|{a} has been seen walking in circles. Very suspicious.|",
  "60|300|{b} confessed. Then {a} confessed. Then the {animal} looked guilty.|big",
  "60|300|The shoes were in the lost and found. Nobody had checked.|big"],
"outage": ["town",
  "0|0|The power went out at {p}. {a} was using the toaster.|",
  "2|10|The whole town is dark. {a} is still holding the toast.|fx=dark big",
  "10|60|Everybody's outside with flashlights telling the same ghost story.|fx=dark",
  "20|90|The power is back. {b} had plugged the town into itself.|big"],
"fish": ["Walt",
  "0|0|Walt says there's a giant fish in Duck Pond. Walt says a lot of things.|at=Duck Pond",
  "100|600|Walt says the fish spoke. It said \"no\".|at=Duck Pond",
  "300|1500|{b} went looking for Walt's fish and came back quiet.|at=Duck Pond",
  "300|2000|The fish came up, looked at everybody, and went back down. Walt has never been happier.|big at=Duck Pond fx=splash"],
"chili": ["town3",
  "0|0|Chili contest today at {p}. {a}, {b} and {c} are in.|",
  "30|90|{a}'s chili ate through the spoon.|fx=smoke",
  "10|60|{b}'s chili is just ketchup. The judges are fighting about it.|",
  "20|90|{c} forgot to bring chili and won.|$c50 big fx=party"],
"talent": ["town3",
  "0|0|Talent show tonight at {p}. {a} has been warming up since yesterday.|",
  "60|240|{a} did {hobby} for the talent show. Two people clapped. One was {a}.|fx=music",
  "4|15|{b} did a magic trick and {c} is gone.|big",
  "10|60|{c} was found at {q2}. {c} won't talk about it. {b} took first place.|big fx=party"],
"raccoon": ["night",
  "0|0|A raccoon broke into {p} and left money on the counter.|fx=raccoon",
  "10|60|The raccoon came back for the change.|fx=raccoon",
  "300|900|{a} checked the cameras at {p}. The raccoon was wearing a tie.|big"],
"statue": ["town",
  "0|0|There's a statue in front of {p} that wasn't there yesterday.|",
  "60|300|The statue at {p} looks like {a}. {a} is acting very normal about it.|big",
  "300|1200|The statue at {p} is facing the other way now.|",
  "400|1500|The statue is gone. There's a note. It says \"brb\".|big"],
"war": ["pair",
  "0|0|{a} started selling lemonade outside {p} for a dollar.|$a5",
  "10|60|{b} set up across the street and sells it for 90 cents.|-5 $b5",
  "10|60|{a} is paying people to drink the lemonade.|$a-15 -5",
  "10|60|{b} is chasing people with lemonade.|-5",
  "20|90|The town has run out of lemons. Both stands are now selling {food}.|+10 big"],
"cones": ["town",
  "0|0|{a} put a traffic cone in front of {p}. Nobody questioned it.|",
  "100|500|There are 14 traffic cones at {p}. People are going around.|",
  "200|800|The cones at {p} have a line. People are waiting in it. For what?|big",
  "200|900|{a} got to the front of the line. It was a cone.|",
  "200|900|All the cones are gone. {b} misses them.|"],
"trumpet": ["Dizzy",
  "0|0|Dizzy is practicing the trumpet at {p}.|fx=music",
  "10|40|Dizzy is still practicing the trumpet at {p}.|fx=music",
  "10|40|{b} offered Dizzy thirty bucks to stop.|$b-30",
  "5|30|Dizzy used the thirty bucks to buy a louder trumpet.|fx=music big"],
"pothole": ["town",
  "0|0|There's a pothole outside {p}. {a} reported it to {b}, who doesn't work there.|",
  "300|1500|The pothole outside {p} has a name now. It's {name2}.|",
  "300|1500|{a} threw a birthday party for the pothole. Better turnout than last year's festival.|big fx=party",
  "600|2500|They fixed the pothole. People left flowers.|big"],
"vending": ["town", "p:work,fun,shop",
  "0|0|The vending machine at {p} gave {a} {food}. It's a drinks machine.|",
  "100|600|The vending machine at {p} got employee of the month.|big",
  "200|900|{b} lost an argument with the vending machine.|",
  "300|1500|The vending machine at {p} asked for a day off. They gave it one.|big"],
"light": ["night",
  "0|0|There's a strange light over {p}.|fx=ufo",
  "3|15|{a} went out to look at the light. So did {b}. So did a {animal}.|fx=ufo",
  "3|20|The light over {p} is gone. So is {a}'s mailbox.|big fx=ufo",
  "600|1500|{a}'s mailbox is back. It's cleaner.|"],
"movie": ["town3",
  "0|0|{a} is making a movie at {p}. The script is one page. The page says \"explosion?\"|",
  "60|300|{b} is playing the hero. {c} is playing the horse.|",
  "60|400|They blew up the wrong car. It was {b}'s.|fx=smoke big -8",
  "600|2500|{a}'s movie is out. It's 11 minutes long and has two endings. {c} got great reviews.|big fx=party"],
"soup": ["town", "p:food",
  "0|0|{p} left the soup running overnight.|",
  "5|40|There's soup in the street outside {p}. {a} went home to get a bread roll.|fx=splash big",
  "10|60|{b} is kayaking in the soup.|fx=splash",
  "60|240|The soup is gone. {a} says {excuse}. |"],
"festival": ["town3",
  "0|0|Today is the {fest} Festival. Nobody remembers voting for it.|big fx=party",
  "20|90|{a} won the {fest} Festival race by going the wrong way.|fx=party",
  "20|90|{b} ate {food} for the crowd. The crowd didn't ask.|fx=party",
  "30|120|{c} gave a speech about what the {fest} Festival really means. It took two hours.|fx=party",
  "20|90|Fireworks! Most of them went up.|fx=fireworks big"],
}
FESTS = ["Turnip", "Left Shoe", "Quiet", "Second Best", "Big Hat", "Gravel", "Almost Spring", "Lost Button", "Goose Apology", "Upside Down", "Free Chair", "Loud Soup", "Tiny Boat", "Borrowed Ladder"]
BANDS = ["Wet Cardboard", "The Second Tuesdays", "Gravel Mouth", "Dad's Ladder", "Four Ducks Tall", "The Apologies", "Hot Parking Lot", "Soup Weather", "Nobody's Uncle", "The Loud Chairs"]
PETNAMES = ["Kevin", "Greg", "Susan", "Professor", "Tiny", "The Colonel", "Beans", "Debra", "Toast", "Mister Wet", "Barbara", "Speed", "Lunch", "Gravy", "Princess", "Todd", "Moss", "Biscuit", "Sir", "Paul"]
# What people still say about a story afterwards
PAST = {
    "law": "the mayor paid their own fine.", "speech": "the mayor did an impression of a road.", "challenge": "the mayor won with 112 percent of the vote.", "ribbon": "the mayor cut {b}'s shoelaces.", "holiday": "it was {b} Day.",
    "leave": "{n} walked over the hill with one lamp.", "closing": "{n} got folded up and carried away.", "clock": "a {animal} ran the town clock.", "bench": "one bench was two countries.", "box": "a box hummed at {p} for days.", "dinner": "{b} brought {x} to dinner.", "record": "{a} almost held a world record for {hobby}.", "swap": "{b} broke {a}'s whole job in one day.",
    "fire": "{a} sued a fire and won.", "romance": "{a} tied a shoe and ended up married to {b}.", "breakup": "{a} and {b} nearly split up over a dishwasher.", "feud": "{a} took {b} to court over {thex}.",
    "goose": "a goose ran {p}.", "election": "{w} became mayor by accident.", "band": "{band} played one song for 40 minutes.", "pet": "three people turned in {b}.", "giant": "{a}'s pumpkin flattened {p}.",
    "build": "{b} got stuck on the roof of {q}.", "heist": "somebody stole every left shoe at {p}.", "outage": "{b} plugged the town into itself.", "fish": "Walt was right about the fish.", "chili": "{c} won a chili contest with no chili.",
    "talent": "{b} made {c} disappear.", "raccoon": "a raccoon in a tie paid {p} back.", "statue": "a statue of {a} walked off.", "war": "the town ran out of lemons.", "cones": "people lined up for a cone.", "trumpet": "{b} paid for a louder trumpet.",
    "pothole": "a pothole named {name2} got a birthday party.", "vending": "a vending machine was employee of the month.", "light": "a light in the sky took {a}'s mailbox.", "movie": "{a} blew up {b}'s car for a movie.", "soup": "{b} kayaked through the soup.", "festival": "{a} won the {fest} Festival race backwards.",
}
# Days before the same kind of story can happen again
REST = {"election": 12, "festival": 6, "romance": 3, "breakup": 9, "build": 2, "move_in": 2, "leave": 5, "closing": 6, "fire": 5}
