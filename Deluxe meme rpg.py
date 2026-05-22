
# === ATTRIBUTION NOTICE ===
# This Python code was developed as part of an AP Computer Science Principles project.
# Assistance, including code debugging, simplification, and conceptual guidance,
# was provided by Google AI (Gemini). The student actively directed and programmed the development process,
# provided specifications, and learned from the conceptualizations.
# === END ATTRIBUTION NOTICE ===

import random
import time
import math

# --- Player Stuff (Global Variables are easy mode) ---
AUTO_SPEED = 0.5
player = {
    "name": "Chad",
    "class": "Brawler",
    "level": 1,
    "xp": 0,
    "xp_needed": 10,
    "hp": 20,
    "max_hp": 20,
    "attack": 3,
    "defense": 1,
    "gold": 10,
    "weapon": "Fists of Fury",
    "armor": "Basic Tunic",
    "inventory": [],
    "weird_items": 0,
    "enemies_eloped_with": 0,
    "times_tripped": 0,
    "quizzes_failed": 0,
    "beans_consumed": 0,
    "following_bard": False,
    "infinity_stones_held": 0, # Track count, not specific stones for simplicity
    "has_empty_gauntlet": False, # Need the empty gauntlet first
    "has_charged_gauntlet": False # Flag for charged gauntlet
}
game_over = False
game_difficulty = "Normal" # Added difficulty setting
WIN_LEVEL = 1

# --- Enemy Stuff (MOAR meme baddies + Descriptions!) ---
# Name: [HP, Attack, Defense, XP, Gold Min, Gold Max, Description]
ENEMIES = {
    "Grumpy Goblin":        [8, 2, 0, 5, 1, 5, "It's short, green, and looks like it needs coffee."],
    "Confused Skeleton":    [12, 3, 1, 8, 3, 8, "It rattles menacingly, but seems unsure why it's here."],
    "Slightly Annoyed Orc": [20, 4, 1, 12, 5, 12, "Less 'WAAAGH!', more 'Ugh, Mondays...'"],
    "Suspiciously Large Rat":[6, 3, 0, 4, 0, 3, "Seriously, that's way too big for a rat. Probably eats goblins."],
    "Angry Pigeon":         [5, 4, 0, 3, 0, 1, "Never underestimate the fury of a city bird."],
    "Sentient Mailbox":     [15, 1, 3, 10, 5, 10, "It's seen things. Terrible things. Mostly junk mail."],
    "Caffeinated Squirrel": [10, 5, 0, 9, 2, 6, "Moving at the speed of pure jitter."],
    "Existential Dread Slime":[18, 2, 2, 11, 4, 9, "Gazing into it makes you question your life choices."],
    "Aggressively Helpful NPC":[10, 1, 1, 6, 10, 20, "'HEY! LISTEN!' It seems to want to help... violently?"],
    "Stack Overflow Error": [25, 5, 0, 15, 0, 0, "It keeps trying the same attack over and over. Maybe recursion?"],
    "Chad Goblin":          [15, 4, 1, 9, 5, 10, "Flexes its tiny muscles. Wears sunglasses indoors."],
    "Motivational Speaker Ghost":[10, 0, 0, 5, 0, 5, "Floats ominously, ready to inspire you... to death?"],
    "Rogue Dust Bunny":     [3, 1, 0, 1, 0, 1, "It's fluff... with malice!"],
    "Literal Bug":          [1, 1, 0, 1, 0, 0, "Annoying buzzing sound included. Not a feature."],
    "Marketing Gnoll":      [14, 3, 1, 7, 8, 15, "Wants to sell you timeshares and extended warranties."],
    "Grumpy Catctus":       [10, 3, 2, 6, 2, 7, "It's prickly, both literally and figuratively."],
    "Ninja Turtle (Intern)":[18, 4, 2, 10, 5, 15, "Knows Cowabunga... and maybe one karate chop."],
    "Sentient Puddle":      [12, 2, 0, 4, 1, 3, "Looks deceptively shallow. Might contain horrors. Or just mud."],
    "Annoying Minstrel":    [9, 2, 0, 6, 3, 7, "Its singing could peel paint. Uses a lute aggressively."],
    "Mimic (Trash Can)":    [20, 1, 4, 10, 10, 20, "Smells awful. Surprisingly sturdy."],
    "Meme Sphinx":          [25, 0, 2, 20, 15, 25, "Poses riddles of questionable origin. Has a smug aura."],
    "Your Missing Sock":    [5, 2, 0, 3, 0, 1, "So THAT'S where it went! It seems bitter."],
    "Philoso-raptor":       [16, 4, 1, 9, 4, 8, "Taps its claw, ready to ask life's tough questions."],
    "Karen (Manager Hunter)":[25, 3, 1, 10, 5, 10, "Wants to speak to the dungeon manager. Now."],
    "Florida Man":          [15, 6, 0, 12, 1, 20, "Unpredictable energy. Might wrestle a gator next turn."],
    "Lo-Fi Beats Slime":    [30, 1, 1, 8, 2, 5, "Very chill. Makes you feel sleepy..."],
    "Printer (Out of Cyan)":[20, 2, 4, 7, 0, 0, "Constantly jamming. Refuses to print in black and white."],
    "Rickroll Elemental":   [15, 0, 1, 5, 5, 5, "Never gonna give you up... or attack you. Might drop Rick Astley lyrics."],
    "Schrodinger's Cat":    [13, 3, 1, 7, 2, 6, "Is it hostile? Is it not? Hard to say until you observe it attack."], # Added
    "Keyboard Warrior":     [10, 5, 0, 8, 5, 10, "All attack, no defense. Fueled by internet rage."], # Added
    "The Final Tax Form":   [50, 5, 5, 50, 50, 100, "The true final boss. Resistance is futile, pay up."],
    "Final Boss Intern":    [45, 7, 3, 40, 30, 50, "Trying its best. Reports directly to the Tax Form."]
}

# --- Very Simple Loot (More Junk! + Descriptions!) ---
# Name: [Type ('weapon'/'armor'/'junk'), Attack Bonus, Defense Bonus, Value, Description]
LOOT = {
    "Slightly Pointier Stick": ["weapon", 1, 0, 5, "It's slightly pointier than a regular stick."],
    "Dented Pot Lid":     ["armor", 0, 1, 5, "Has seen better meals. Provides minor protection."],
    "Actually a Sword":   ["weapon", 2, 0, 15, "Surprisingly sharp for something found here."],
    "Shiny Breastplate":  ["armor", 0, 2, 15, "Reflects light... and maybe attacks."],
    "Legendary Spork":    ["weapon", 3, 0, 30, "The ultimate utensil of destruction."],
    "Cardboard Box":      ["armor", 0, 0, 1, "Provides +5 stealth in the right conditions. (Not really)."],
    "Slightly Used Napkin":["junk", 0, 0, 0, "Ew."],
    "Questionable Rock":  ["junk", 0, 0, 1, "It might be judging you."],
    "Mysterious Orb":     ["junk", 0, 0, 10, "It hums with potential... or indigestion."],
    "Half-Eaten Taco":    ["junk", 0, 0, -1, "Smells... adventurous. Best not."],
    "+1 Sock":            ["armor", 0, 0, 2, "Slightly increases your chances of finding its partner."],
    "Rubber Chicken":     ["weapon", 0, 0, 3, "Its comedic value is immeasurable. Attack value isn't."],
    "Bag of Holding... Maybe?":["junk", 0, 0, 20, "Looks like a regular bag. Maybe it's bigger on the inside?"],
    "Floppy Disk of Doom": ["junk", 0, 0, 5, "Contains 1.44MB of pure, concentrated DOOM (probably)."],
    "Pet Rock (Sedentary)":["junk", 0, 0, 4, "It's very well-behaved."],
    "Suspiciously Glowing Mushroom": ["junk", 0, 0, 8, "Eat me? Maybe? Probably not."],
    "Can of Beans":       ["junk", 0, 0, 2, "The magical fruit! Or just... beans."],
    "Shiny Penny":        ["junk", 0, 0, 1, "Find a penny, pick it up..."],
    "Motivational Poster": ["junk", 0, 0, 3, "Reads 'Hang In There!' Features a kitten."],
    "Coupon for Hugs":    ["junk", 0, 0, 0, "Redeemable... somewhere?"],
    "Slightly Deflated Balloon": ["junk", 0, 0, 0, "Its party days are over."],
    "Infinity Stone (Generic)": ["junk", 0, 0, 100, "A very shiny, very powerful paperweight. Need the Gauntlet."],
    "Power Stone": ["junk", 0, 0, 200, "The red stone hums with pure destructive force. Somewhere, Vin Diesel approves."],
    "Space Stone": ["junk", 0, 0, 200, "A glowing blue gem. Would probably let you teleport straight to the kitchen(if you can figure out how to use it)."],
    "Reality Stone": ["junk", 0, 0, 200, "A deep crimson gem that bends perception. Basically Photoshop, but in rock form."],
    "Soul Stone": ["junk", 0, 0, 200, "An ominous orange gem. What did it cost? ...Everything."],
    "Mind Stone": ["junk", 0, 0, 200, "A golden stone that hums with intelligence. Touch it and suddenly you understand quantum physics."],
    "Time Stone": ["junk", 0, 0, 200, "\"Dormammu, I've come to bargain!\" More time to procrastinate..... maybe."], # Simplified Stone
    "Infinity Gauntlet (Empty)": ["junk", 0, 0, 250, "A fancy glove. Needs more bling."], # Rare Gauntlet
    "Infinity Gauntlet (Charged)": ["junk", 0, 0, 1000, "The power of the cosmos, ready for a snap."], # Special item
    "NFT of a Rock":      ["junk", 0, 0, 0, "Totally unique. Fungible? Non-fungible? Who knows."],
    "Potion of Ultimate Memery": ["junk", 0, 0, 50, "Drink this to achieve peak meme potential (temporary)."],
    "Pokeball (Empty)":   ["junk", 0, 0, 25, "Gotta catch... something? Seems empty."],
    "Companion Cube":     ["junk", 0, 0, 42, "Will never threaten to stab you. Promises fidelity."],
    "Portal Gun (Broken)":["junk", 0, 0, 30, "Doesn't seem to make portals. Maybe a paperweight?"],
    "Plumbus":            ["junk", 0, 0, 35, "Everyone knows what a Plumbus does."], # Added
    "Elder Scroll (Readable?)": ["junk", 0, 0, 75, "Reading it might grant knowledge... or blindness."], # Added
    "Red Swingline Stapler": ["junk", 0, 0, 20, "Don't touch my stapler."], # Added
    "Left Airpod":        ["junk", 0, 0, 15, "Where's the right one?"], # Added
    "Cake (Maybe Lie?)":  ["junk", 0, 0, 10, "Looks delicious... or is it a trap?"], # Added
    "Blue Shell":         ["junk", 0, 0, 5, "Instills dread in whoever is in first place."] # Added
}

# --- Text Variations (Maximum Random!) ---
# (Expand existing lists with more options)
EXPLORE_MSGS = ["You wander around...", "Looking for trouble...", "Time to explore!", "Is that... glitter?", " whistling a jaunty tune...", "You trip over a root.", "Feeling adventurous!", "Let's see what's over here...", "This dungeon ain't gonna explore itself!", "Maybe there's pizza this way?", "You contemplate the void.", "Onwards, to glory! Or maybe just lunch.", "You check your reflection in a puddle.", "Is this liminal space?", "You poke the wall. It doesn't react.", "Adventure awaits! Or maybe just a goblin.", "You follow a mysterious draft...", "The floor seems sticky here.", "You hum the dungeon theme song.", "You practice the Default Dance."]
NOTHING_MSGS = ["Just some dust bunnies.", "The coast is clear.", "Nothing interesting here.", "You see a cloud that looks vaguely like a potato.", "Dead end. Or is it? (It is).", "You hear distant elevator music.", "You take a moment to appreciate the moss.", "It's suspiciously quiet.", "You practice your dramatic pose. Nobody saw.", "You find a single, lonely Cheerio.", "The silence is deafening. Or maybe you just need earplugs.", "You consider starting a moss farm.", "You briefly forget why you're here.", "A tumbleweed rolls past. How did it get in here?", "You find a note: 'IOU one adventure'.", "Seems safe... too safe?", "You do a quick vibe check. It's... okay.", "You find a perfectly normal rock. You leave it.", "The air smells faintly of ozone and memes."]
ENEMY_APPEAR_MSGS = ["blocks the path!", "jumps out!", "looks at you funny!", "demands your lunch money!", "appears from thin air!", "challenges you to a staring contest!", "wants to talk about your cart's extended warranty!", "materializes with a *pop*!", "offers you unsolicited advice!", "slides into your DMs (dungeon messages)!", "requests a duel!", "seems lost.", "emerges from the shadows!", "asks if you have games on your phone!", "rises from the ground!", "drops from the ceiling!", "challenges you to rock-paper-scissors!", "clearly hasn't had its coffee yet."]
PLAYER_ATTACK_MSGS = ["You attack the {enemy} with your {weapon} for {dmg} damage!",
                      "A mighty blow! You hit the {enemy} for {dmg} damage!",
                      "{weapon} connects! {enemy} takes {dmg} damage!",
                      "YEET! You smack the {enemy} for {dmg} damage!",
                      "You unleash the power of {weapon}! {enemy} takes {dmg}!",
                      "Take that, {enemy}! {dmg} damage dealt!",
                      "Bonk! {enemy} takes {dmg} damage!",
                      "A valiant effort! {dmg} damage to {enemy}!",
                      "You hit the {enemy} right in the pixels! {dmg} damage!",
                      "Critical Existence Failure! (Just kidding, {dmg} damage to {enemy}).",
                      "You poke the {enemy} for {dmg} damage!",
                      "An attack happens! {enemy} takes {dmg} damage!",
                      "You use {weapon}! It's somewhat effective! {dmg} damage!",
                      "Hadoken! (Visually, it's just a punch). {dmg} damage to {enemy}!",
                      "You try spinning, that's a good trick! {dmg} damage to {enemy}!"]
ENEMY_ATTACK_MSGS = ["The {enemy} attacks you for {dmg} damage!",
                     "Ouch! {enemy} hits you for {dmg} damage!",
                     "The {enemy} bonks you for {dmg} damage!",
                     "{enemy}'s attack connects for {dmg} damage!",
                     "You take {dmg} damage from the {enemy}!",
                     "That looked like it hurt! {dmg} damage taken!",
                     "The {enemy} gives you a mean look and {dmg} damage!",
                     "{enemy} uses 'Mild Inconvenience'! It deals {dmg} damage!",
                     "The {enemy} throws something squishy! {dmg} damage!",
                     "A glancing blow! You take {dmg} damage!",
                     "{enemy} uses its signature move! {dmg} damage!",
                     "The {enemy} pokes you annoyingly for {dmg} damage!",
                     "The {enemy} attempts a combo! Deals {dmg} damage!"]
DEFEAT_MSGS = ["*** You defeated the {enemy}! GG! ***",
               "*** {enemy} has been vanquished! Nice! ***",
               "*** Down goes {enemy}! You're the best! ***",
               "*** {enemy} goes POOF! You win! ***",
               "*** Another one bites the dust! Victory! ***",
               "*** {enemy} has ceased to be! You get the loot! ***",
               "*** {enemy} returns to the void (or respawn point). Victory! ***",
               "*** {enemy} exploded into {loot_num} gold pieces! (Figuratively) ***",
               "*** {enemy} has been retired. Great success! ***",
               "*** Enemy deleted! You get {loot_num} points! (XP, actually) ***",
               "*** GET REKT, {enemy}! Victory! ***"]
FLEE_SUCCESS_MSGS = ["You bravely run away! (It worked!)", "Got outta there!", "You escape, whew!", "See ya, wouldn't wanna be ya!", "Made like a tree and got out of here!", "You successfully ninja-vanished!", "You pulled a sneaky on 'em!", "You escaped! Time for a tactical retreat (and maybe a snack).", "You noped right out of there!", "You executed Plan R (Run)!"]
FLEE_FAIL_MSGS = ["Can't escape! Gotta fight!", "Your escape attempt failed miserably!", "The enemy blocks your path!", "You tripped while trying to run!", "Your legs turned to jelly! No escape!", "The enemy laughs at your attempt to flee!", "Escape plan failed. Plan B: PANIC!", "Not fast enough!", "The enemy anticipated your move!"]
WEIRD_THING_MSGS = ["You found a weird looking thing!", "What is this glowing doodad?", "A strange object lies on the ground.", "Huh, that wasn't there a second ago...", "An object of immense... weirdness.", "Is this... art?", "It pulsates gently. Or maybe you're just tired.", "It hums ominously. Or maybe that's your stomach."]
LEVEL_UP_MSGS = ["\n*** DING! LEVEL UP! ***", "\n*** LEVEL GET! ***", "\n*** POWER OVERWHELMING! ***", "\n*** YOU FEEL STRONGER! MAYBE? ***", "\n*** GRATZ! LEVEL {level}! ***", "\n*** ACHIEVEMENT UNLOCKED: Level {level}! ***", "\n*** NEXT TIER UNLOCKED! Level {level}! ***"]
STAT_INCREASE_MSGS = ["Your stats increase!", "You feel slightly beefier.", "More power!", "Check out these gains!", "Stats went up! Probably.", "You got slightly less squishy!", "Upgrades, people, upgrades!", "You feel... marginally more competent!"]
INTRO_MSGS = ["Alright, {name} the {player_class}, let's do this!",
              "Welcome, {name} the {player_class}! Try not to die.",
              "Let the legend of {name} the {player_class} begin! Or end quickly.",
              "Time to shine, {name} the {player_class}!",
              "{name} the {player_class} enters the dungeon. What could go wrong?",
              "Adventure time for {name} the {player_class}! Let's get this bread (or gold)."]
WIN_ENDINGS = ["\n" + "*"*10 + " OMG YOU WON! " + "*"*10 + "\nCongrats, {name}! You reached Level {level}!\nYou're basically the best. Go brag.\n" + "*"*32,
               "\n" + "*"*10 + " VICTORY! " + "*"*10 + "\nLevel {level} achieved! {name}, you legend!\nThe dungeon is yours! (Mostly).\n" + "*"*28,
               "\n" + "*"*10 + " YOU DID IT! " + "*"*10 + "\n{name} the {class} reached Level {level}!\nTime for a celebratory nap.\n" + "*"*30,
               "\n" + "*"*10 + " WINNER WINNER! " + "*"*10 + "\nLevel {level}! {name} has conquered the memes!\nWhat will you do with all this power?\n" + "*"*36,
               "\n" + "*"*10 + " EPIC WIN! " + "*"*10 + "\n{name} the {class} is now Level {level}!\nThe enemies tremble! The loot is yours!\n" + "*"*34]
LOSE_ENDINGS = ["\nOof. You died.", "\nShoulda dodged.", "\nGAME OVER MAN!", "\nWelp, that's it then.", "\nYour adventure ends here.", "\nMaybe try Brawler next time?", "\nSkill issue?", "\nReturned to main menu... of life.", "\nBetter luck next time!", "\nYou have become one with the floor.", "\nYour HP reached zero. Sad!", "\nMission failed. We'll get 'em next time.", "\nDon't worry, it's just a game... right?", "\nYou are defeated. Try again?", "\nFISSION MAILED.", "\nTask failed successfully? No, just failed."]
AUTO_ADVENTURE_START_MSGS = ["\n--- AUTO ADVENTURE ENGAGED ---", "\n--- LAZY MODE ACTIVATED ---", "\n--- LET THE GRIND BEGIN ---", "\n--- WATCHING THE NUMBERS GO UP ---", "\n--- TRUE AUTO: NO BRAKES! ---", "\n--- INITIATING AUTO-CHAOS ---"]
AUTO_ADVENTURE_STOP_MSGS = ["\n[AUTO] HP low! Stopping auto-adventure.", "\n[AUTO] Taking a break. Auto-adventure paused.", "\n[AUTO] That's enough auto for now.", "\n[AUTO] Need manual intervention! Stopping."] # Kept for potential future toggle mode
AUTO_ADVENTURE_FINISHED_MSGS = ["\n--- AUTO ADVENTURE FINISHED ---", "\n--- GRINDING COMPLETE (FOR NOW) ---", "\n--- BACK TO MANUAL LABOR ---", "\n--- THE MACHINE STOPS ---", "\n--- AUTO-RUN CONCLUDED ---", "\n--- END OF AUTO-LINE ---"]
AUTO_EXPLORE_MSGS = ["[AUTO] Exploring...", "[AUTO] Onward!", "[AUTO] What's next?", "[AUTO] Checking things out...", "[AUTO] Rolling for encounters...", "[AUTO] Beep boop, exploring...", "[AUTO] Searching for pixels...", "[AUTO] Simulating adventure..."]
AUTO_COMBAT_START_MSGS = ["[AUTO] Enemy sighted!", "[AUTO] Fight time!", "[AUTO] Engaging target!", "[AUTO] Initiating combat protocols!", "[AUTO] Target acquired! Pew pew!", "[AUTO] Combat routine initiated!"]
AUTO_LOOT_MSGS = ["[AUTO] Found {gold} Gold!", "[AUTO] Ooh, shiny! +{gold} Gold!", "[AUTO] Gold acquired: {gold} G.", "[AUTO] Pocketed {gold} Gold.", "[AUTO] Mo' money: {gold} G!", "[AUTO] +{gold} Gold. Nice."]
AUTO_LOOT_ITEM_MSGS = ["[AUTO] Loot drop: {item}!", "[AUTO] Enemy dropped {item}!", "[AUTO] Got an item: {item}!", "[AUTO] Added {item} to the pile.", "[AUTO] Ooh, piece of candy! ({item})", "[AUTO] Found {item}!"]
AUTO_NOTHING_MSGS = ["[AUTO] Area clear.", "[AUTO] Nothing found.", "[AUTO] Moving on.", "[AUTO] All quiet.", "[AUTO] No threats detected.", "[AUTO] Just vibes."]
AUTO_RUN_END_MEMES = ["[AUTO] Got bored and wandered off.",
                      "[AUTO] Found a comfy rock and decided to nap.",
                      "[AUTO] Distracted by a particularly interesting butterfly.",
                      "[AUTO] Decided to retire and become a cheese farmer.",
                      "[AUTO] Ascended to a higher plane of existence (or just got lost).",
                      "[AUTO] Accidentally deleted the dungeon map.",
                      "[AUTO] The script got tired. Stopping.",
                      "[AUTO] Found the exit. Bye!",
                      "[AUTO] Error 404: Adventure Not Found. Stopping.",
                      "[AUTO] Ran out of snacks. Ending run.",
                      "[AUTO] Remembered it left the oven on. Stopping.",
                      "[AUTO] Achieved enlightenment. No need for adventure now.",
                      "[AUTO] Just... stopped. No reason."]
GHOST_PEP_TALKS = ["The Motivational Speaker Ghost gives you an inspiring speech! You feel... slightly motivated?",
                   "The Ghost tells you to 'believe in yourself'! You feel unchanged.",
                   "The Ghost shares a 'funny' anecdote. You politely chuckle.",
                   "The Ghost reminds you 'winners never quit'! (Unless they run away).",
                   "The Ghost asks if you've considered its multi-level marketing plan.",
                   "The Ghost just sighs dramatically.",
                   "The Ghost points... vaguely. Helpful."]
FOUND_GOLD_MSGS = ["You stumbled upon {gold} Gold! Score!",
                   "Neat! {gold} Gold on the ground!",
                   "Your lucky day! Found {gold} Gold!",
                   "Cha-ching! +{gold} Gold!",
                   "Oooh, floor gold! +{gold} G!"]
BUTTON_RESULTS = ["...a trap door opens beneath you! You lose 5 gold cushioning your fall.",
                  "...confetti rains down! Yay?",
                  "...all enemies in the dungeon get +1 Attack permanently! Oops.",
                  "...a nearby Angry Pigeon gets +5 HP!",
                  "...you hear a distant flushing sound.",
                  "...a voice booms 'SELF DESTRUCT SEQUENCE ACTIVATED'. Just kidding... maybe.",
                  "...the button dispenses a single Can of Beans.",
                  "...you feel an urge to subscribe to a newsletter.",
                  "...the button crumbles to dust. Nothing happens.",
                  "...the button triggers a dungeon-wide self-destruct! GAME OVER!", # Real Game Over chance!
                  "...your weapon temporarily turns into a Rubber Chicken!",
                  "...you gain 1 XP. Worth it?",
                  "...the button plays a loud 'WOLOLO' sound. You feel slightly converted?"]
QUIZ_QUESTIONS = [
    ("What has an eye, but cannot see?", ["Needle", "Potato", "Cyclops"], "1"),
    ("What is always coming, but never arrives?", ["Tomorrow", "Mailman", "Pizza Delivery"], "1"),
    ("What has keys, but opens no locks?", ["Piano", "Keyboard", "Donkey"], "1"), # Both 1 and 2 could work
    ("What is the airspeed velocity of an unladen swallow?", ["African or European?", "42", "I don't know that!"], "1"), # Monty Python!
    ("What gets wetter as it dries?", ["Towel", "Sponge", "My Tears"], "1"),
    ("How many beans make five?", ["Bean + Bean + Bean + Bean + Bean", "A few", "It's classified"], "1"),
    ("Is this the real life? Is this just fantasy?", ["Caught in a landslide", "No escape from reality", "Open your eyes"], "2"), # Queen!
    ("PC or Console?", ["PC Master Race", "Console Peasant", "Mobile Gamer (Ascended)"], "3"), # The true answer
    ("Forward I am heavy, but backward I am not. What am I?", ["Ton", "Not", "A scale"], "1"),
    ("What has cities, but no houses, forests, but no trees, and water, but no fish?", ["Map", "Computer", "Dream"], "1"),
    ("What is full of holes but still holds water?", ["Sponge", "Bad Boat", "Swiss Cheese"], "1"),
    ("What question can you never answer yes to?", ["Are you asleep yet?", "Is this statement false?", "Have you stopped beating your wife?"], "1"), # Logic!
    ("What has one voice, but speaks all languages?", ["Echo", "Radio", "The Internet"], "1"),
    ("What is the meaning of life?", ["42", "Chocolate", "To crush your enemies"], "1"), # Hitchhiker's Guide
    ("Where does the missing sock go?", ["The Dryer Dimension", "Under the bed", "It becomes a ghost"], "1"),
    ("Why did the chicken cross the road?", ["To get to the other side", "It was stapled to the bard", "To escape this dungeon"], "1")
]
PHILOSORAPTOR_QUESTIONS = ["If you replace your weapon piece by piece, is it still the same weapon?",
                           "If time travel is possible, where are the tourists from the future?",
                           "Does a set of all sets contain itself?",
                           "If you expect the unexpected, doesn't that make the unexpected expected?",
                           "Is the S in 'Spain' silent?",
                           "If you try to fail, and succeed, which have you done?",
                           "If you punch yourself and it hurts, are you strong or weak?"]
MANAGER_LINES = ["The Manager sighs. 'Look, just take 15 gold and leave.'",
                 "The Manager glares. 'Karen is right! Apologize! Lose 5 HP.'",
                 "The Manager facepalms. 'Karen, you're fired. Adventurer, here's 5 gold for your trouble.'",
                 "The Manager looks confused. 'Wait, who are you people?' Nothing happens.",
                 "The Manager promotes you! 'You're the new Karen!' (+1 Attack, -1 Defense).",
                 "The Manager sighs again. 'Security!' A Chad Goblin appears!"] # Manager calls backup
HONEST_MERCHANT_LINES = ["'Welcome! Fair prices, no tricks!'",
                         "'Finally, an honest face! Take a look!'",
                         "'My prices are so low, they're practically underground!'"]
BARD_DAD_NAMES = ["Bard's Dad (Level 99)", "Bardbarian The Elder", "Sir Reginald Songweaver III"]
SHADY_BRO_NAMES = ["Shady Figure's BIG Brother", "Definitely Not Suspicious Bruiser", "Vinnie 'The Persuader'"]
EAT_RESULTS_EXPANDED = ["...it tastes like regret. You lose 5 HP.",
                       "...surprisingly tasty! You gain 3 HP!",
                       "...nothing happens. Anti-climactic.",
                       "...you feel... strange. Attack +1, Defense -1!",
                       "...you grow a third arm for 5 seconds. Weird.",
                       "...you suddenly understand JavaScript. Lose 10 HP.",
                       "...it was minty fresh! No effect.",
                       "...you feel an overwhelming urge to collect stamps. Weird.",
                       "...tastes like sadness. No effect.",
                       "...you burp glitter for the next hour. +1 Weird Item?"]
POKE_RESULTS_EXPANDED = ["...it explodes harmlessly into glitter.",
                        "...it lets out a sad 'womp womp' sound.",
                        "...it zaps you for 1 HP!",
                        "...it turns into a Grumpy Goblin!",
                        "...it offers you a cryptic riddle you instantly forget.",
                        "...the stick gets stuck. You lose the stick (not really).",
                        "...it unfolds into a map to 'Somewhere Else'. You discard it.",
                        "...it shouts 'Ouch!' in a tiny voice.",
                        "...it giggles. Creepy.",
                        "...a tiny flag pops out saying 'Made you look!'"]

# --- Helper Functions ---
def check_gauntlet_upgrade():
    if "Infinity Gauntlet (Empty)" in player["inventory"]:
        if all(stone in player["inventory"] for stone in INFINITY_STONES):
            player["inventory"].remove("Infinity Gauntlet (Empty)")
            for stone in INFINITY_STONES:
                player["inventory"].remove(stone)
            player["inventory"].append("Infinity Gauntlet (Charged)")
            print("Your gauntlet hums with power... It's ready!")


def display_stats():
    """Shows the player's glorious stats."""
    print(random.choice(["\n--- YOUR MAGNIFICENCE ---", "\n--- CHECK YOURSELF ---", "\n--- STATS & STUFF ---"]))
    print(f"Name: {player['name']} | Class: {player['class']} | Level: {player['level']}")
    print(f"XP: {player['xp']} / {player['xp_needed']}")
    print(f"HP: {player['hp']} / {player['max_hp']}")
    print(f"Attack: {player['attack']} ({player['weapon']})")
    print(f"Defense: {player['defense']} ({player['armor']})")
    print(f"Gold: {player['gold']} G")
    # Meme Stats Section
    print("--- Meme Stats ---")
    print(f"Times Tripped: {player['times_tripped']}")
    print(f"Weird Items Collected: {player['weird_items']}")
    print(f"Enemies Eloped With: {player['enemies_eloped_with']}")
    print(f"Quizzes Failed: {player['quizzes_failed']}")
    print(f"Beans Consumed: {player['beans_consumed']}")
    print(f"Infinity Stones Held: {player['infinity_stones_held']}/6") # Renamed for clarity
    print(f"Has Empty Gauntlet: {'Yes' if player['has_empty_gauntlet'] else 'No'}")
    print(f"Has Charged Gauntlet: {'Yes' if player['has_charged_gauntlet'] else 'No'}")
    print(f"Bard Following: {'Yes' if player['following_bard'] else 'No'}")
    print("-------------------------")

def display_inventory():
    """Shows the junk the player has collected."""
    print(random.choice(["\n--- YOUR STUFF ---", "\n--- POCKET CONTENTS ---", "\n--- THE HOARD ---"]))
    print(f"Weapon: {player['weapon']}")
    print(f"Armor: {player['armor']}")
    print(f"Gold: {player['gold']} G")
    if not player['inventory']:
        print("Inventory: Tragically Empty (besides equipped stuff)")
    else:
        print("Inventory:")
        item_counts = {}
        for item_name in player['inventory']:
            item_counts[item_name] = item_counts.get(item_name, 0) + 1
        for item_name in sorted(item_counts.keys()):
            count = item_counts[item_name]
            # Add flavor for specific junk items / descriptions from LOOT
            display_name = item_name
            description = ""
            if item_name in LOOT:
                description = LOOT[item_name][4] # Get description from LOOT dict
            elif item_name == "Weird Object":
                 description = "It defies description."

            # Add specific flavor text overrides
            if item_name == "Half-Eaten Taco": display_name += " (Smells funny)"
            if item_name == "Questionable Rock": display_name += " (Might be sentient?)"
            if item_name == "Rubber Chicken": display_name += " (With a pulley in the middle?)"
            if item_name == "Infinity Gauntlet (Empty)": display_name += " (Requires 6 stones)"
            if item_name == "Infinity Gauntlet (Charged)": display_name += " (Ready to Snap!)"
            if item_name == "Infinity Stone (Generic)": display_name += " (Shiny!)"


            print(f"  - {display_name} x{count}" + (f" | {description}" if description else "")) # Append description if exists

    if player['weird_items'] > 0:
        print(f"Weird Objects Collected: {player['weird_items']}")
    if player['enemies_eloped_with'] > 0:
        print(f"Enemies Eloped With: {player['enemies_eloped_with']}")
    print("------------------")

def gain_xp(amount):
    global game_over
    """Gives XP, checks for level up (ding!)."""
    if game_over: return

    player['xp'] += amount
    print(f"\nYou got {amount} XP! {random.choice(['Nice.', 'Sweet.', 'Poggers!', 'Alright!', 'XP GET!'])}")

    # --- Level Up ---
    leveled_up = False
    while player['xp'] >= player['xp_needed']:
        if player['level'] >= WIN_LEVEL: break
        leveled_up = True
        player['level'] += 1
        player['xp'] -= player['xp_needed']
        player['xp_needed'] = int(player['xp_needed'] * 1.6)

        hp_gain = random.randint(3, 6)
        attack_gain = random.randint(0, 1)
        defense_gain = random.randint(0, 1)

        # Class bonuses
        if player['class'] == "Brawler": hp_gain += 1; attack_gain += 1
        elif player['class'] == "Tank": hp_gain += 2; defense_gain += 1
        elif player['class'] == "Sneaker": attack_gain += 1
        elif player['class'] == "Wizard?": hp_gain += random.randint(0,1); attack_gain += random.randint(1,2)
        elif player['class'] == "Gamer": hp_gain += 1; attack_gain += 1 if random.random() < 0.5 else 0; defense_gain += 1 if random.random() < 0.5 else 0

        player['max_hp'] += hp_gain
        player['attack'] += attack_gain
        player['defense'] += defense_gain
        player['hp'] = player['max_hp'] # Full heal

        print(random.choice(LEVEL_UP_MSGS).format(level=player['level']))
        print(random.choice(STAT_INCREASE_MSGS))
        print(f"  +Max HP: +{hp_gain} (Total: {player['max_hp']})")
        print(f"  +Attack: +{attack_gain} (Total: {player['attack']})")
        print(f"  +Defense: +{defense_gain} (Total: {player['defense']})")
        HP_MESSAGES = ["Ready to punch more things!", "Feeling refreshed!", "Let's gooo!"]
        print(f"HP fully restored! {random.choice(HP_MESSAGES)}")

        print(f"Next level needs {player['xp_needed']} XP.")

        # Check win condition immediately after level up
        if player['level'] >= WIN_LEVEL:
            win_msg = random.choice(WIN_ENDINGS).format(name=player['name'], level=player['level'], player_class=player['class'])
            print(win_msg)
            # Add conditional endings
            if player['enemies_eloped_with'] > 0:
                 print(f"You left the dungeon and lived happily ever after with your {player['enemies_eloped_with']} former enemy/enemies!")
            elif player['has_charged_gauntlet']:
                 print("You ponder the gauntlet. Maybe you'll snap later?")
            elif player['gold'] > 200: print("You retire to a life of extreme luxury (mostly instant noodles).")
            elif player['weird_items'] > 5: print("Your collection of weird objects is legendary. Museums are calling.")
            elif player['times_tripped'] > 10: print("Despite your victory, you mostly remember tripping a lot.")
            elif player['class'] == "Wizard?": print("You finally have enough power to... make better toast?")
            elif player['quizzes_failed'] > 3: print("You somehow won despite failing all those quizzes!")
            elif player['beans_consumed'] > 2: print("Your victory smells faintly of beans.")
            elif "Rubber Chicken" in player['inventory']: print("You brandish your Rubber Chicken in triumph!")


            game_over = True
            break # Exit level up loop if won

def calculate_damage(attacker_power, defender_defense):
    """Super simple damage calc."""
    damage = attacker_power - defender_defense + random.randint(-1, 2)
    return max(1, damage)

def fight_powerful_foe(foe_name, hp, attack, defense, xp, gold):
     """Initiates a fight with a specific powerful foe."""
     global game_over
     print(f"\nUh oh... {foe_name} appears! They look REALLY strong!")
     print(f"({hp} HP, {attack} Atk, {defense} Def)")
     time.sleep(1.5)

     enemy = {"name": foe_name, "hp": hp, "max_hp": hp, "attack": attack, "defense": defense, "xp": xp, "gold_min": gold, "gold_max": gold+10}

     turn = 1
     while player['hp'] > 0 and enemy['hp'] > 0:
         print(f"\n--- Turn {turn} vs {foe_name} ---")
         print(f"Your HP: {player['hp']}/{player['max_hp']}")
         print(f"{enemy['name']} HP: {enemy['hp']}/{enemy['max_hp']}")

         # Player Turn (only attack?)
         print("You attack bravely (or foolishly)!")
         time.sleep(0.5)
         damage_dealt = calculate_damage(player['attack'], enemy['defense'])
         enemy['hp'] -= damage_dealt
         print(f"You hit {enemy['name']} for {damage_dealt} damage!")
         if enemy['hp'] <= 0:
             print(f"*** Unbelievable! You defeated {enemy['name']}! ***")
             gain_xp(enemy['xp'])
             player['gold'] += random.randint(enemy['gold_min'], enemy['gold_max'])
             return "won" # Survived!

         # Enemy Turn
         print(f"\n{enemy['name']}'s turn...")
         time.sleep(0.5)
         damage_taken = calculate_damage(enemy['attack'], player['defense'])
         player['hp'] -= damage_taken
         print(f"{enemy['name']} obliterates you for {damage_taken} damage!")
         if player['hp'] <= 0:
             print(f"You were no match for {foe_name}...")
             print(random.choice(LOSE_ENDINGS))
             game_over = True
             return "lost"
         turn += 1
         time.sleep(0.5)
     return "error" # Should end via win/loss

# --- Event Condition Functions  ---
def has_orb(): return "Mysterious Orb" in player['inventory']
def has_mushroom(): return "Suspiciously Glowing Mushroom" in player['inventory']
def has_floppy(): return "Floppy Disk of Doom" in player['inventory']
def has_pokeball(): return "Pokeball (Empty)" in player['inventory']
def has_cube(): return "Companion Cube" in player['inventory']
def has_plumbus(): return "Plumbus" in player['inventory']
def has_scroll(): return "Elder Scroll (Readable?)" in player['inventory']
def has_stapler(): return "Red Swingline Stapler" in player['inventory']
def has_cake(): return "Cake (Maybe Lie?)" in player['inventory']
# --- Rickroll Lyrics (For the Rickroll Elemental) ---
RICKROLL_LYRICS_LIST = [
    "We're no strangers to love",
    "You know the rules and so do I",
    "A full commitment's what I'm thinking of",
    "You wouldn't get this from any other guy",
    "I just wanna tell you how I'm feeling",
    "Gotta make you understand",
    "", # Stanza break
    "Never gonna give you up",
    "Never gonna let you down",
    "Never gonna run around and desert you",
    "Never gonna make you cry",
    "Never gonna say goodbye",
    "Never gonna tell a lie and hurt you",
    "", # Stanza break
    "We've known each other for so long",
    "Your heart's been aching but you're too shy to say it",
    "Inside we both know what's been going on",
    "We know the game and we're gonna play it",
    "", # Stanza break
    "And if you ask me how I'm feeling",
    "Don't tell me you're too blind to see",
    "", # Stanza break
    "Never gonna give you up",
    "Never gonna let you down",
    "Never gonna run around and desert you",
    "Never gonna make you cry",
    "Never gonna say goodbye",
    "Never gonna tell a lie and hurt you",
    "", # Stanza break
    "Never gonna give you up",
    "Never gonna let you down",
    "Never gonna run around and desert you",
    "Never gonna make you cry",
    "Never gonna say goodbye",
    "Never gonna tell a lie and hurt you",
    "", # Stanza break
    "(Ooh, give you up)", # Ad-libs
    "(Ooh, give you up)",
    "(Ooh)",
    "Never gonna give, never gonna give",
    "(Give you up)",
    "(Ooh)",
    "Never gonna give, never gonna give",
    "(Give you up)",
    "", # Stanza break
    "We've known each other for so long",
    "Your heart's been aching but you're too shy to say it",
    "Inside we both know what's been going on",
    "We know the game and we're gonna play it",
    "", # Stanza break
    "I just wanna tell you how I'm feeling",
    "Gotta make you understand",
    "", # Stanza break
    "Never gonna give you up",
    "Never gonna let you down",
    "Never gonna run around and desert you",
    "Never gonna make you cry",
    "Never gonna say goodbye",
    "Never gonna tell a lie and hurt you",
    "", # Stanza break
    "Never gonna give you up",
    "Never gonna let you down",
    "Never gonna run around and desert you",
    "Never gonna make you cry",
    "Never gonna say goodbye",
    "Never gonna tell a lie and hurt you",
    "", # Stanza break
    "Never gonna give you up", # Ending ad-libs
    "Never gonna let you down",
    "Never gonna run around and desert you",
    "Never gonna make you cry",
    "Never gonna say goodbye",
    "Never gonna tell a lie and hurt you"
]
def combat():
    """Handles a fight. Punching happens here."""
    global game_over, player, RICKROLL_LYRICS_LIST # Declare RICKROLL_LYRICS_LIST

    enemy_name = random.choice(list(ENEMIES.keys()))
    # Greatly increase chance of boss if player is high level?
    if player['level'] >= WIN_LEVEL - 1 and random.random() < 0.25:
         enemy_name = random.choice(["The Final Tax Form", "Final Boss Intern"])

    enemy_stats = ENEMIES[enemy_name]
    enemy = { "name": enemy_name, "hp": enemy_stats[0], "max_hp": enemy_stats[0], "attack": enemy_stats[1], "defense": enemy_stats[2], "xp": enemy_stats[3], "gold_min": enemy_stats[4], "gold_max": enemy_stats[5], "description": enemy_stats[6] }

    # Apply difficulty modifiers
    if game_difficulty == "Realistic":
        enemy['hp'] = int(enemy['hp'] * 1.5)
        enemy['max_hp'] = enemy['hp']
        enemy['attack'] = int(enemy['attack'] * 1.3)
        enemy['defense'] = int(enemy['defense'] * 1.2)
        enemy['xp'] = int(enemy['xp'] * 1.2)
        enemy['gold_min'] = int(enemy['gold_min'] * 1.1)
        enemy['gold_max'] = int(enemy['gold_max'] * 1.1)

    print(f"\n--- {random.choice(['UH OH!', 'ENCOUNTER!', 'FIGHT START!', 'BOSS MUSIC INTENSIFIES?'])} ---")
    # Special Intros / Description
    if enemy_name == "Marketing Gnoll": print(f"A {enemy_name} slides up, '{enemy['description']}' It attacks!")
    elif enemy_name == "The Final Tax Form": print(f"Oh no! It's {enemy_name}! {enemy['description']} It demands fiscal tribute!")
    elif enemy_name == "Your Missing Sock": print(f"You found {enemy_name}! {enemy['description']} It seems... angry.")
    elif enemy_name == "Meme Sphinx": print(f"A {enemy_name} appears! {enemy['description']}")
    elif enemy_name == "Karen (Manager Hunter)": print(f"A {enemy_name} storms towards you! {enemy['description']}")
    # Remove the simple hum line here, the full lyrics will play on its turn
    # elif enemy_name == "Rickroll Elemental": print(f"A swirling {enemy_name} appears! {enemy['description']} You hear faint music...")
    elif enemy_name == "Keyboard Warrior": print(f"A {enemy_name} appears, furiously typing! {enemy['description']}")
    else:
        print(f"A wild {enemy['name']} ({enemy['hp']} HP) {random.choice(ENEMY_APPEAR_MSGS)}")
        print(f"Description: {enemy['description']}")


    # --- Special Encounters ---
    if enemy['name'] == "Meme Sphinx":
        print("Instead of attacking, it poses a riddle!")
        quiz_result = event_sudden_quiz(forced=True)
        if quiz_result == "game_over": return "lost"
        elif quiz_result == "continue":
            print(f"The Meme Sphinx seems satisfied and vanishes, leaving behind its loot!")
            gain_xp(enemy['xp'])
            gold_found = random.randint(enemy['gold_min'], enemy['gold_max'])
            if gold_found > 0: player['gold'] += gold_found; print(f"Found {gold_found} Gold!")
            if random.random() < 0.5:
                loot_name = random.choice(["Mysterious Orb", "Questionable Rock", "+1 Sock", "Motivational Poster"])
                print(f"It also dropped a {loot_name}!"); player['inventory'].append(loot_name)
            return "won"
        else: return "fled"
    elif enemy['name'] == "Karen (Manager Hunter)":
         return event_manager_encounter()


    # --- Normal Combat ---
    print(random.choice(["Time to fight!", "Prepare for battle!", "Let's dance!", "Engage!"]))
    print("--------------")
    time.sleep(1)

    turn = 1
    while player['hp'] > 0 and enemy['hp'] > 0:
        print(f"\n--- Turn {turn} ---")
        print(f"Your HP: {player['hp']}/{player['max_hp']}")
        print(f"{enemy['name']} HP: {enemy['hp']}/{enemy['max_hp']}")

        # --- Player Turn ---
        print("\nChoose action:")
        print("1. Attack!")
        print("2. Try to Run Away (50% chance)")
        print("3. Pokeball.")
        choice = ""
        while choice not in ['1', '2', '3']:
            choice = input("> ").strip()

        if choice == '1':
            # --- Player Attack ---
            if random.random() < 0.05: # Crit Fail
                print(f"Whoops! You swing wildly and miss completely! {random.choice(['Doh!', 'Oof.', 'Clumsy!'])}")
            else: # Normal attack
                damage_dealt = calculate_damage(player['attack'], enemy['defense'])
                enemy['hp'] -= damage_dealt
                print(random.choice(PLAYER_ATTACK_MSGS).format(enemy=enemy['name'], weapon=player['weapon'], dmg=damage_dealt))
                # Grumpy Catctus Prickle Damage
                if enemy['name'] == "Grumpy Catctus" and enemy['hp'] > 0 and random.random() < 0.3:
                     prickle_dmg = 1
                     player['hp'] -= prickle_dmg
                     print(f"The {enemy['name']} prickles you back for {prickle_dmg} damage!")

            if enemy['hp'] <= 0:
                print(random.choice(DEFEAT_MSGS).format(enemy=enemy['name'], loot_num=random.randint(1,100)))
                break
        elif choice == '2':
            if random.random() < 0.5:
                print(random.choice(FLEE_SUCCESS_MSGS))
                return "fled"
            else:
                print(random.choice(FLEE_FAIL_MSGS))
        elif choice == '3':
            if has_pokeball():
                captured = use_pokeball(enemy)
                if captured:
                    print(f"\nYou caught {enemy['name']}! Battle ends.")
                    return
            else:
                print("You don’t have any Pokeballs!", "What are you doing?")

        # --- Enemy Turn (if still alive) ---
        if enemy['hp'] > 0:
            print(f"\n{enemy['name']}'s turn... {random.choice(['', '(uh oh)', '(brace yourself)', '(it prepares...)'])}")
            time.sleep(0.5)
            # Special enemy actions
            if enemy['name'] == "Motivational Speaker Ghost": print(random.choice(GHOST_PEP_TALKS))
            elif enemy['name'] == "Annoying Minstrel" and random.random() < 0.3: print(f"The {enemy['name']} starts singing an annoying song instead of attacking!")
            elif enemy['name'] == "Marketing Gnoll" and random.random() < 0.2: print(f"The {enemy['name']} tries to sell you dungeon insurance instead of attacking!")
            elif enemy['name'] == "Philoso-raptor" and random.random() < 0.25:
                 print(f"The {enemy['name']} pauses and asks, '{random.choice(PHILOSORAPTOR_QUESTIONS)}'")
                 time.sleep(0.5); print("You take 1 psychic damage trying to comprehend."); player['hp'] -= 1
            elif enemy['name'] == "The Final Tax Form" and player['gold'] > 0 and random.random() < 0.4:
                 gold_drain = random.randint(1, max(1, player['gold'] // 5)); print(f"The {enemy['name']} levies a tax! You lose {gold_drain} gold!"); player['gold'] -= gold_drain
            elif enemy['name'] == "Lo-Fi Beats Slime" and random.random() < 0.2: print(f"The {enemy['name']} oozes relaxingly. You feel sleepy... (Turn wasted?)")
            elif enemy['name'] == "Printer (Out of Cyan)" and random.random() < 0.3: print(f"The {enemy['name']} jams! It fails to attack.")
            # --- Rickroll Elemental sings here! ---
            elif enemy['name'] == "Rickroll Elemental":
                print(f"The {enemy['name']} decides to sing!")
                for line in RICKROLL_LYRICS_LIST:
                    print(line)
                    time.sleep(0.1) # Small delay per line
            # --- End Rickroll Elemental action ---
            elif enemy['name'] == "Schrodinger's Cat" and random.random() < 0.4: print(f"The {enemy['name']} might be attacking... or not. It phases out this turn.")
            elif enemy['name'] == "Keyboard Warrior" and random.random() < 0.2: print(f"The {enemy['name']} furiously types insults! Your defense feels lower! (-1 Def flavor)")
            elif enemy['name'] == "Sentient Puddle" and random.random() < 0.3: print(f"The {enemy['name']} splashes menacingly! You feel soggy. (No effect)")
            else: # Normal attack
                damage_taken = calculate_damage(enemy['attack'], player['defense'])
                player['hp'] -= damage_taken
                print(random.choice(ENEMY_ATTACK_MSGS).format(enemy=enemy['name'], dmg=damage_taken))

            # Check HP after enemy action
            if player['hp'] <= 0:
                print(random.choice(LOSE_ENDINGS))
                if player['level'] == 1: print("Didn't even make it past level 1...")
                elif "Dragon" in enemy['name'] or "Intern" in enemy['name'] or "Tax Form" in enemy['name']: print(f"Maybe don't fight bosses ({enemy['name']}) next time?")
                elif player['times_tripped'] > 5: print("Perhaps watch your step more?")
                elif player['hp'] <= -10: print("That was... overkill.")
                elif enemy['name'] == "Literal Bug": print("Defeated by a bug. How embarrassing.")
                elif enemy['name'] == "Your Missing Sock": print("The sock got its revenge.")
                elif enemy['name'] == "Philoso-raptor": print("Defeated by pure logic (and claws).")
                elif enemy['name'] == "Karen (Manager Hunter)": print("She finally found the manager... it was you.")
                elif enemy['name'] == "Printer (Out of Cyan)": print("Defeated by office equipment. Tragic.")
                elif player['quizzes_failed'] > player['level']: print("Maybe study more next time?")
                elif player['beans_consumed'] > player['level']: print("Your final moments smelled faintly of beans.")


                game_over = True
                return "lost"

        turn += 1
        time.sleep(0.5)

    # --- Post-Combat (if enemy defeated) ---
    if enemy['hp'] <= 0 and not game_over:
        gain_xp(enemy['xp'])
        if game_over: return "won"

        gold_found = random.randint(enemy['gold_min'], enemy['gold_max'])
        if gold_found > 0:
            player['gold'] += gold_found
            print(f"Found {gold_found} Gold! {random.choice(['Sweet!', 'Nice.', '$$$!', ''])}")

        # Loot Drop Logic
        if random.random() < 0.40:
             # ... (loot logic) ...
             pass # Keep existing loot logic here

        return "won"
    return "error"


# Modify the auto_explore_step function
def auto_explore_step():
    """Simulates one step of auto-exploration for True Auto Mode."""
    global player, game_over, AUTO_SPEED, RICKROLL_LYRICS_LIST # Declare RICKROLL_LYRICS_LIST

    print(f"[AUTO] {random.choice(AUTO_EXPLORE_MSGS)}")
    time.sleep(AUTO_SPEED)

    if random.random() < 0.05:
        print(f"[AUTO] ...tripped!")
        player['times_tripped'] += 1
        time.sleep(AUTO_SPEED)

    check_gauntlet_upgrade()

    event_chance = random.random()
    explore_result = "continue"

    if event_chance < 0.75: # 75% Combat
        print(random.choice(AUTO_COMBAT_START_MSGS))
        time.sleep(AUTO_SPEED)

        # --- Auto Combat Setup ---
        enemy_name = random.choice(list(ENEMIES.keys()))
        enemy_stats = ENEMIES[enemy_name]
        enemy = { "name": enemy_name, "hp": enemy_stats[0], "max_hp": enemy_stats[0], "attack": enemy_stats[1], "defense": enemy_stats[2], "xp": enemy_stats[3], "gold_min": enemy_stats[4], "gold_max": enemy_stats[5], "description": enemy_stats[6] }

        # Apply difficulty mods
        if game_difficulty == "Realistic":
            enemy['hp'] = int(enemy['hp'] * 1.5); enemy['max_hp'] = enemy['hp']
            enemy['attack'] = int(enemy['attack'] * 1.3); enemy['defense'] = int(enemy['defense'] * 1.2)

        print(f"[AUTO] Engaging {enemy['name']} ({enemy['hp']}/{enemy['max_hp']} HP)")
        print(f"[AUTO] Description: {enemy['description']}") # Display description for the backup
        time.sleep(AUTO_SPEED * 0.8)


        # --- Special Auto Encounter: Meme Sphinx ---
        if enemy['name'] == "Meme Sphinx":
            # ... (Sphinx logic) ...
            if explore_result != "game_over": return explore_result

        # --- Special Auto Encounter: Karen ---
        elif enemy['name'] == "Karen (Manager Hunter)":
             # ... (Karen logic) ...
             if explore_result != "game_over": return explore_result # Exit if Karen encounter resolved without fallback combat


        # --- Normal Auto Combat (or fallback) ---
        if explore_result != "won_combat" and explore_result != "game_over":
            auto_combat_turn = 0
            while player['hp'] > 0 and enemy['hp'] > 0:
                auto_combat_turn += 1
                if auto_combat_turn > 15:
                    print(f"[AUTO] Combat vs {enemy['name']} taking too long, enemy vanishes mysteriously.")
                    time.sleep(AUTO_SPEED)
                    explore_result = "continue"
                    break
                # Player attacks
                print(f"[AUTO] Player attacks {enemy['name']}...")
                time.sleep(AUTO_SPEED * 0.4)
                if random.random() < 0.03:
                     print("[AUTO] Whoops! Attack missed!")
                     time.sleep(AUTO_SPEED * 0.6)
                else:
                     dmg_dealt = calculate_damage(player['attack'], enemy['defense'])
                     enemy['hp'] -= dmg_dealt
                     print(f"[AUTO] Dealt {dmg_dealt} damage.")
                     time.sleep(AUTO_SPEED * 0.6)
                     print(f"[AUTO] {enemy['name']} HP: {enemy['hp']}/{enemy['max_hp']}")
                     time.sleep(AUTO_SPEED * 0.8)

                     if enemy['name'] == "Grumpy Catctus" and enemy['hp'] > 0 and random.random() < 0.3:
                          prickle_dmg = 1
                          player['hp'] -= prickle_dmg
                          print(f"[AUTO] The {enemy['name']} prickles you back for {prickle_dmg} damage! Your HP: {player['hp']}/{player['max_hp']}")
                          time.sleep(AUTO_SPEED * 0.8)


                if enemy['hp'] <= 0:
                    print(f"[AUTO] Defeated {enemy['name']}!")
                    time.sleep(AUTO_SPEED)
                    xp_gain = enemy['xp']
                    gold_gain = random.randint(enemy['gold_min'], enemy['gold_max'])
                    gain_xp(xp_gain)
                    if game_over:
                        explore_result = "game_over"
                        time.sleep(AUTO_SPEED * 2)
                        break
                    player['gold'] += gold_gain
                    if random.random() < 0.25:
                        if LOOT:
                            loot_name = random.choice(list(LOOT.keys()))
                            player['inventory'].append(loot_name)
                            if loot_name == "Infinity Stone (Generic)":
                                if player['has_empty_gauntlet']:
                                     player['infinity_stones_held'] += 1
                                     if player['infinity_stones_held'] >= 6:
                                          print("[AUTO] *** COLLECTED ALL INFINITY STONES IN AUTO-MODE! ***")
                                          player['inventory'] = [item for item in player['inventory'] if item != "Infinity Gauntlet (Empty)" and item != "Infinity Stone (Generic)"]
                                          player['inventory'].append("Infinity Gauntlet (Charged)")
                                          player['has_empty_gauntlet'] = False; player['has_charged_gauntlet'] = True
                                          print("[AUTO] Gauntlet charged! (Will need manual snap later)")
                            elif loot_name == "Infinity Gauntlet (Empty)":
                                 if not player['has_empty_gauntlet'] and not player['has_charged_gauntlet']:
                                     player['has_empty_gauntlet'] = True
                                 else:
                                      player['inventory'].remove("Infinity Gauntlet (Empty)")
                    time.sleep(AUTO_SPEED)

                    explore_result = "won_combat"
                    break

                # Enemy attacks
                print(f"[AUTO] {enemy['name']}'s turn...")
                time.sleep(AUTO_SPEED * 0.4)
                # Special enemy actions
                if enemy['name'] == "Motivational Speaker Ghost": print("[AUTO] " + random.choice(GHOST_PEP_TALKS)); time.sleep(AUTO_SPEED) # Added AUTO prefix and sleep
                elif enemy['name'] == "Annoying Minstrel" and random.random() < 0.3: print(f"[AUTO] The {enemy['name']} starts singing an annoying song instead of attacking!"); time.sleep(AUTO_SPEED) # Added AUTO prefix and sleep
                elif enemy['name'] == "Marketing Gnoll" and random.random() < 0.2: print(f"[AUTO] The {enemy['name']} tries to sell you dungeon insurance instead of attacking!"); time.sleep(AUTO_SPEED) # Added AUTO prefix and sleep
                elif enemy['name'] == "Philoso-raptor" and random.random() < 0.25:
                     print(f"[AUTO] The {enemy['name']} pauses and asks, '{random.choice(PHILOSORAPTOR_QUESTIONS)}'")
                     time.sleep(AUTO_SPEED * 0.5); print("[AUTO] You take 1 psychic damage trying to comprehend."); player['hp'] -= 1; time.sleep(AUTO_SPEED * 0.8) # Added AUTO prefix and adjusted sleeps
                elif enemy['name'] == "The Final Tax Form" and player['gold'] > 0 and random.random() < 0.4:
                     gold_drain = random.randint(1, max(1, player['gold'] // 5)); print(f"[AUTO] The {enemy['name']} levies a tax! You lose {gold_drain} gold!"); player['gold'] -= gold_drain; time.sleep(AUTO_SPEED * 0.8) # Added AUTO prefix and sleep
                elif enemy['name'] == "Lo-Fi Beats Slime" and random.random() < 0.2: print(f"[AUTO] The {enemy['name']} oozes relaxingly. You feel sleepy... (Turn wasted?)"); time.sleep(AUTO_SPEED) # Added AUTO prefix and sleep
                elif enemy['name'] == "Printer (Out of Cyan)" and random.random() < 0.3: print(f"[AUTO] The {enemy['name']} jams! It fails to attack."); time.sleep(AUTO_SPEED) # Added AUTO prefix and sleep
                # --- Rickroll Elemental sings here! ---
                elif enemy['name'] == "Rickroll Elemental":
                    print(f"[AUTO] The {enemy['name']} decides to sing!")
                    for line in RICKROLL_LYRICS_LIST:
                        print(f"[AUTO] {line}") # Added AUTO prefix to each line
                        time.sleep(AUTO_SPEED * 0.05) # Very short delay per line in auto
                # --- End Rickroll Elemental action ---
                elif enemy['name'] == "Schrodinger's Cat" and random.random() < 0.4: print(f"[AUTO] The {enemy['name']} might be attacking... or not. It phases out this turn."); time.sleep(AUTO_SPEED) # Added AUTO prefix and sleep
                elif enemy['name'] == "Keyboard Warrior" and random.random() < 0.2: print(f"[AUTO] The {enemy['name']} furiously types insults! Your defense feels lower! (-1 Def flavor)"); time.sleep(AUTO_SPEED) # Added AUTO prefix and sleep
                elif enemy['name'] == "Sentient Puddle" and random.random() < 0.3: print(f"[AUTO] The {enemy['name']} splashes menacingly! You feel soggy. (No effect)"); time.sleep(AUTO_SPEED) # Added AUTO prefix and sleep
                else: # Normal attack
                     dmg_taken = calculate_damage(enemy['attack'], player['defense'])
                     player['hp'] -= dmg_taken
                     print(f"[AUTO] The {enemy['name']} attacks you for {dmg_taken} damage! Your HP: {player['hp']}/{player['max_hp']}")
                     time.sleep(AUTO_SPEED * 0.8)


                if player['hp'] <= 0:
                    print(f"[AUTO] You were defeated by the {enemy['name']}!")
                    if player['level'] == 1: print("[AUTO] Didn't even make it past level 1...")
                    elif enemy['name'] in ["The Final Tax Form", "Final Boss Intern"]: print(f"[AUTO] Maybe don't fight bosses ({enemy['name']}) next time?")
                    elif player['times_tripped'] > 5: print("[AUTO] Perhaps watch your step more?")
                    elif player['hp'] <= -5: print("[AUTO] That was... overkill.")
                    elif enemy['name'] == "Literal Bug": print("[AUTO] Defeated by a bug. How embarrassing.")
                    elif enemy['name'] == "Your Missing Sock": print("[AUTO] The sock got its revenge.")
                    elif enemy['name'] == "Philoso-raptor": print("[AUTO] Defeated by pure logic (and claws).")
                    elif "Karen" in enemy['name']: print("[AUTO] She finally found the manager... it was you.")
                    elif "Chad Goblin" in enemy['name'] and "Karen (Manager Hunter)" not in player['inventory']: print("[AUTO] Karen's backup finished you off.")
                    elif enemy['name'] == "Printer (Out of Cyan)": print("[AUTO] Defeated by office equipment. Tragic.")
                    elif player['quizzes_failed'] > player['level']: print("[AUTO] Maybe study more next time?")
                    elif player['beans_consumed'] > player['level']: print("[AUTO] Your final moments smelled faintly of beans.")

                    print(f"[AUTO] {random.choice(LOSE_ENDINGS)}")
                    time.sleep(AUTO_SPEED)
                    print("[AUTO] Wow, that went horribly in auto-mode! Want more control? Try playing manually (Option 1)!")
                    time.sleep(AUTO_SPEED)
                    game_over = True
                    explore_result = "game_over"
                    break

            if explore_result == "game_over":
                 return explore_result


    elif event_chance < 0.92:
        gold_found = random.randint(5, 25)
        player['gold'] += gold_found
        print(random.choice(AUTO_LOOT_MSGS).format(gold=gold_found))
        time.sleep(AUTO_SPEED)
    else:
        print(random.choice(AUTO_NOTHING_MSGS))
        time.sleep(AUTO_SPEED)


    if random.random() < 0.015:
        print(f"[AUTO] {random.choice(AUTO_RUN_END_MEMES)}")
        time.sleep(AUTO_SPEED * 2)
        return "auto_stopped_meme"

    return "continue"

# --- Exploration Events ---


def event_weird_thing():
    """Find a strange object with choices."""
    print(f"\n{random.choice(WEIRD_THING_MSGS)}")
    print("What do you do?")
    print("1. Poke it with a stick")
    print("2. Try to eat it (why?)")
    print("3. Take it (add to weird collection)")
    print("4. Ignore it")

    choice = ""  
    while choice not in ['1', '2', '3', '4']:  
        choice = input("> ").strip()


    if choice == '1':
        result = random.choice(POKE_RESULTS_EXPANDED); print(result)
        if "zaps" in result: player['hp'] -= 1
        elif "Goblin" in result: return combat()
    elif choice == '2':
        result = random.choice(EAT_RESULTS_EXPANDED); print(result)
        if "lose 5 HP" in result: player['hp'] = max(1, player['hp'] - 5)
        elif "lose 10 HP" in result: player['hp'] = max(1, player['hp'] - 10)
        elif "gain 3 HP" in result: player['hp'] = min(player['max_hp'], player['hp'] + 3)
        elif "Attack +1, Defense -1" in result:
            player['attack'] += 1; player['defense'] = max(0, player['defense'] - 1)
            print(f"New Stats -> Attack: {player['attack']}, Defense: {player['defense']}")
        elif "Weird Item" in result: player['weird_items'] += 1
    elif choice == '3':
        print("You pocket the weird object. Who knows what it does?")
        player['weird_items'] += 1; player['inventory'].append("Weird Object")
    elif choice == '4': print("Probably wise. You leave the strange object alone.")

    if player['hp'] <= 0: player['hp'] = 1; print("That weird thing nearly killed you! You have 1 HP left.")
    return "continue"

def event_shady_deal():
    """Encounter a shady figure offering a deal."""
    global player
    print(f"\n{random.choice(['A figure in a trench coat whispers,', 'Someone shifty beckons you over,', 'You see a suspicious person lurking...'])} 'Psst, wanna buy something?'")
    cost = random.randint(15, 30)
    print(f"'Got this... thing. Guaranteed good. Only {cost} gold.'")
    print("What do you do?")
    print(f"1. Buy the 'thing' ({cost} G)")
    print("2. Tell them to get lost")
    print("3. Attack the shady figure!")

    choice = ""  
    while choice not in ['1', '2', '3']:  
        choice = input("> ").strip()


    if choice == '1':
        if player['gold'] >= cost:
            player['gold'] -= cost
            deal_results = ["It's a Slightly Used Napkin! ...Great.", "It's a Healing Potion! (+20 HP)", "It's... a rock. Thanks.", "It's a trap! A Confused Skeleton attacks!", "It's a 'Get Rich Quick' pamphlet. Seems legit.", "It's a coupon for 10% off your next shady deal.", "It's a Can of Beans! Nutritious!", "It's an NFT of a Rock! Priceless! (Value: 0)"]
            result = random.choice(deal_results); print(f"You hand over the gold. {result}")
            if "Napkin" in result: player['inventory'].append("Slightly Used Napkin")
            elif "Potion" in result: player['hp'] = min(player['max_hp'], player['hp'] + 20); print(f"You feel better! HP is now {player['hp']}.")
            elif "rock" in result: player['inventory'].append("Questionable Rock")
            elif "pamphlet" in result: player['inventory'].append("Get Rich Quick Pamphlet")
            elif "coupon" in result: player['inventory'].append("Shady Coupon")
            elif "Beans" in result: player['inventory'].append("Can of Beans")
            elif "NFT" in result: player['inventory'].append("NFT of a Rock")
            elif "Skeleton" in result: return combat()
        else: print("'No gold, no deal!' The figure vanishes.")
    elif choice == '2': print("'Fine, your loss!' The figure disappears into the shadows.")
    elif choice == '3':
        print("'You'll regret this!' The figure hisses.")
        if random.random() < 0.1:
             protector_name = random.choice(SHADY_BRO_NAMES)
             return fight_powerful_foe(protector_name, 100, 15, 5, 100, 50)
        else: print("(It was probably just a Grumpy Goblin in a coat anyway...)"); return combat()
    return "continue"

def event_loot_goblin():
    """A rare chance to find a goblin carrying extra loot."""
    print(f"\n{random.choice(['You spot a Goblin hastily stuffing shiny things into a sack!', 'Is that a Goblin... with a bigger bag than usual?', 'A Goblin trips, spilling gold everywhere!'])}")
    print("It hasn't seen you yet.")
    print("1. Ambush the Goblin!")
    print("2. Try to sneak past.")

    choice = ""  
    while choice not in ['1', '2']:  
        choice = input("> ").strip()


    if choice == '1': print("You jump out! 'Aha!' The ?Goblin? drops some loot and attacks!"); return combat()
    elif choice == '2':
        if random.random() < 0.6: print("You successfully sneak past. Phew."); return "continue"
        else: print("Oops! You stepped on a twig. The Goblin turns and attacks!"); return combat()
    return "continue"

def event_mysterious_button():
    """Find a big red button."""
    global game_over, player
    print(f"\n{random.choice(['You find a big, shiny, red button on the wall.', 'A pedestal holds a single, tempting button.', 'There is a button here. It practically screams PUSH ME.'])} It says 'DO NOT PUSH'.")
    print("What do you do?")
    print("1. PUSH THE BUTTON!")
    print("2. Wisely walk away.")

    choice = ""  
    while choice not in ['1', '2']:  
        choice = input("> ").strip()


    if choice == '1':
        result = random.choice(BUTTON_RESULTS); print(result)
        if "lose 5 gold" in result: player['gold'] = max(0, player['gold'] - 5)
        elif "Can of Beans" in result: player['inventory'].append("Can of Beans"); player['beans_consumed'] += 1
        elif "Rubber Chicken" in result: print("Your weapon temporarily turns into a Rubber Chicken!")
        elif "gain 1 XP" in result: gain_xp(1)
        elif "GAME OVER" in result: print("Well, that was unexpected."); game_over = True; return "game_over"
    elif choice == '2': print("You resist the urge. Probably for the best.")
    return "continue"

def event_sudden_quiz(forced=False):
    """A wild quiz appears!"""
    global player, game_over
    if not forced: print("\nSuddenly, a disembodied voice booms: 'ANSWER MY RIDDLE, MORTAL!'")

    question, answers, correct_index_str = random.choice(QUIZ_QUESTIONS)

    print(f"\n'{question}'")
    for i, answer in enumerate(answers): print(f"{i+1}. {answer}")

    choice = ""; prompt = "> " if forced else "(Enter number or 'skip')> "
    valid_choices = [str(i+1) for i in range(len(answers))]
    if not forced: valid_choices.append("skip")
    while choice not in valid_choices: choice = input(prompt).strip().lower()

    if choice == "skip" and not forced: print("'Coward!' The voice fades. Nothing happens."); return "continue"
    elif choice == correct_index_str: print("'Correct!' The voice sounds pleased. You find 10 gold!"); player['gold'] += 10
    else:
        hp_loss = random.randint(5, 10); gold_loss = random.randint(2, 8) # Increased penalties
        print(f"'WRONG!' You feel a sharp pain and your pockets feel lighter. Lose {hp_loss} HP and {gold_loss} Gold!")
        player['hp'] = max(1, player['hp'] - hp_loss); player['gold'] = max(0, player['gold'] - gold_loss); player['quizzes_failed'] += 1
        if player['hp'] <= 0: print("The quiz was too much for you!"); game_over = True; return "game_over"
    return "continue"

def event_mysterious_orb():
    """Interact with a Mysterious Orb if the player has one."""
    global player
    if not has_orb(): return "continue"

    print("\nYou feel the Mysterious Orb in your pocket pulse gently.")
    print("What do you do with it?")
    print("1. Polish it vigorously")
    print("2. Throw it against the wall")
    print("3. Whisper secrets to it")
    print("4. Ignore it")

    choice = ""  
    while choice not in ['1', '2', '3', '4']:  
        choice = input("> ").strip()


    if choice != '4':
        try: player['inventory'].remove("Mysterious Orb"); print("(The Mysterious Orb is used up)")
        except ValueError: print("(Wait, where did your orb go?)"); return "continue"

    if choice == '1':
        orb_polish_results = ["It shines brightly, granting you +1 Attack!", "It gets warm and gives you +2 Max HP!", "It cracks slightly. Nothing else happens.", "It glows, then fades. You feel... the same.", "It shows you a vision... of a half-eaten taco. Huh."]
        result = random.choice(orb_polish_results); print(result)
        if "+1 Attack" in result: player['attack'] += 1
        elif "+2 Max HP" in result: player['max_hp'] += 2; player['hp'] = min(player['max_hp'], player['hp'] + 2)
    elif choice == '2':
        orb_throw_results = ["It shatters, releasing a puff of smoke.", "It bounces harmlessly.", "It embeds itself in the wall. Oops.", "It shatters and a Literal Bug crawls out!", "It hits the wall and yells 'Ouch!'"]
        result = random.choice(orb_throw_results); print(result)
        if "Bug" in result: return combat()
    elif choice == '3':
        orb_whisper_results = ["It seems to listen, then does nothing.", "It glows faintly. You feel slightly more defensive (+1 Defense).", "It whispers back, but you can't understand it.", "It absorbs your secrets and vanishes.", "It tells you a bad joke."]
        result = random.choice(orb_whisper_results); print(result)
        if "+1 Defense" in result: player['defense'] += 1
    elif choice == '4': print("You decide not to mess with the orb right now.")

    return "continue"

def event_suspicious_mushroom():
    """Interact with a Suspiciously Glowing Mushroom if the player has one."""
    global player
    if not has_mushroom(): return "continue"

    print("\nThe Suspiciously Glowing Mushroom in your bag emits a faint, pulsing light.")
    print("What will you do?")
    print("1. Eat the mushroom (Bold!)")
    print("2. Sniff the mushroom cautiously")
    print("3. Toss it away")
    print("4. Ignore it for now")

    choice = ""  
    while choice not in ['1', '2', '3', '4']:  
        choice = input("> ").strip()


    if choice != '4':
        try: player['inventory'].remove("Suspiciously Glowing Mushroom"); print("(The mushroom is gone)")
        except ValueError: print("(Your mushroom vanished before you could use it!)"); return "continue"

    if choice == '1':
        mushroom_eat_results = ["It tastes... electric! You recover 10 HP!", "A terrible choice! You lose 8 HP!", "You see colours! Everything seems slightly faster (+1 Attack for a bit)!", "You feel sluggish. (-1 Defense for a bit).", "It tastes like chicken? No effect.", "You suddenly crave... more mushrooms?", "You gain the ability to talk to squirrels. They aren't impressed."]
        result = random.choice(mushroom_eat_results); print(result)
        if "recover 10 HP" in result: player['hp'] = min(player['max_hp'], player['hp'] + 10)
        elif "lose 8 HP" in result: player['hp'] = max(1, player['hp'] - 8)
    elif choice == '2':
        mushroom_sniff_results = ["It smells earthy. Nothing happens.", "You inhale spores! You feel dizzy (-2 HP).", "It smells... surprisingly good? (+1 HP).", "You get a strong whiff. Your defense feels slightly higher (+1 Defense)."]
        result = random.choice(mushroom_sniff_results); print(result)
        if "-2 HP" in result: player['hp'] = max(1, player['hp'] - 2)
        elif "+1 HP" in result: player['hp'] = min(player['max_hp'], player['hp'] + 1)
        elif "+1 Defense" in result: player['defense'] += 1
    elif choice == '3': print("You wisely throw the glowing mushroom away before it does something weird.")

    if player['hp'] <= 0: player['hp'] = 1; print("That mushroom was NOT friendly! You have 1 HP left.")
    return "continue"

def event_mystery_food():
    """Find some questionable food."""
    global player
    food_options = ["a half-eaten taco", "a can of beans", "a questionable rock", "a suspiciously glowing mushroom", "a single, dry cracker", "what might be jerky", "a slice of suspiciously green cake", "a lone meatball"]
    found_food = random.choice(food_options)
    print(f"\nYou find {found_food} on the ground.")

    item_name = "Weird Food" # Default
    if "taco" in found_food: item_name = "Half-Eaten Taco"
    elif "beans" in found_food: item_name = "Can of Beans"
    elif "rock" in found_food: item_name = "Questionable Rock"
    elif "mushroom" in found_food: item_name = "Suspiciously Glowing Mushroom"
    elif "cracker" in found_food: item_name = "Dry Cracker"
    elif "jerky" in found_food: item_name = "Mystery Jerky"
    elif "cake" in found_food: item_name = "Green Cake Slice"
    elif "meatball" in found_food: item_name = "Lone Meatball" # New item

    if item_name in LOOT or item_name in ["Dry Cracker", "Mystery Jerky", "Green Cake Slice", "Lone Meatball"]:
        player['inventory'].append(item_name); print(f"(Added {item_name} to inventory)")
    else: player['inventory'].append(item_name); print(f"(Added {item_name} to inventory)")

    print("Do you eat it?")
    print("1. Yes (YOLO!)")
    print("2. No (Probably smart)")

    choice = ""  
    while choice not in ['1', '2']:  
        choice = input("> ").strip()

    if choice == '1':
        try: player['inventory'].remove(item_name)
        except ValueError: pass

        if item_name == "Half-Eaten Taco": print("You eat the taco. It's... lukewarm. Lose 1 HP."); player['hp'] = max(1, player['hp'] - 1)
        elif item_name == "Can of Beans": print("You eat the beans. You feel... powerful? (+1 HP, +1 Bean Consumed)"); player['hp'] = min(player['max_hp'], player['hp'] + 1); player['beans_consumed'] += 1
        elif item_name == "Questionable Rock": print("You try to eat the rock. You fail. Your teeth hurt.")
        elif item_name == "Suspiciously Glowing Mushroom":
             mushroom_eat_results = ["It tastes... electric! You recover 10 HP!", "A terrible choice! You lose 8 HP!", "You see colours!", "You feel sluggish.", "It tastes like chicken? No effect."]
             result = random.choice(mushroom_eat_results); print(result)
             if "recover 10 HP" in result: player['hp'] = min(player['max_hp'], player['hp'] + 10)
             elif "lose 8 HP" in result: player['hp'] = max(1, player['hp'] - 8)
        elif item_name == "Dry Cracker": print("You eat the cracker. It's incredibly dry. -1 HP."); player['hp'] = max(1, player['hp'] - 1)
        elif item_name == "Mystery Jerky":
             jerky_results = ["Tastes like victory! +3 HP!", "Tastes like defeat! -3 HP.", "Tastes... like jerky. No effect."]; result = random.choice(jerky_results); print(result)
             if "+3 HP" in result: player['hp'] = min(player['max_hp'], player['hp'] + 3)
             elif "-3 HP" in result: player['hp'] = max(1, player['hp'] - 3)
        elif item_name == "Green Cake Slice": print("You eat the cake. It's surprisingly moist! ...Wait, is that mold? Lose 4 HP."); player['hp'] = max(1, player['hp'] - 4)
        elif item_name == "Lone Meatball": print("You eat the meatball. It rolls around your stomach. No effect... yet?"); # Maybe trigger later event? Too complex for now.
        else: print("You eat the weird food. It tastes like static. No effect.")

        if player['hp'] <= 0: player['hp'] = 1; print("Eating random floor food was a bad idea! You have 1 HP left.")
    elif choice == '2': print(f"You decide not to eat the {found_food}. Good call.")

    return "continue"

def event_annoying_bard():
    """An annoying bard starts following you."""
    global player
    if player['following_bard']:
        bard_actions = ["The annoying bard is still following you, singing slightly off-key.",
                        "The bard tries a high note... and cracks.",
                        "The bard asks for requests. You ignore them.",
                        "The bard trips but incorporates it into their 'dance'.",
                        "The bard offers you some questionable stew. You politely decline.",
                        "The bard composes a song about your adventures. It's mostly inaccurate."]
        print(f"\n{random.choice(bard_actions)}")
        if random.random() < 0.2: print("The bard suddenly remembers another appointment and leaves!"); player['following_bard'] = False
        elif random.random() < 0.1: print("The bard's song is surprisingly catchy! You feel slightly faster! (+1 Attack?)")
        return "continue"
    else:
        print("\nYou hear loud, terrible singing. An Annoying Minstrel approaches!") # Renamed
        print("'Greetings, adventurer! Allow me to accompany you with a song!'")
        print("1. 'Uh, no thanks.'")
        print("2. 'Sure, why not?' (Minstrel starts following)")
        print("3. Attack the Minstrel!")

        choice = ""  
    while choice not in ['1', '2', '3']:  
        choice = input("> ").strip()


        if choice == '1': print("The minstrel looks dejected. 'Fine! Be that way!' He storms off.")
        elif choice == '2': print("'Excellent!' The minstrel starts following you, singing loudly."); player['following_bard'] = True
        elif choice == '3':
            print("'Hey!' The minstrel defends themself!")
            if random.random() < 0.15: # 15% chance for protector
                 protector_name = random.choice(BARD_DAD_NAMES)
                 return fight_powerful_foe(protector_name, 120, 18, 8, 150, 100)
            else: return combat() # Fight regular Annoying Minstrel

    return "continue"

def event_trap_floor():
    """A simple trap event."""
    global player, game_over
    print(f"\n{random.choice(['You step on a loose floor tile!', 'Click! Something underfoot gives way!', 'Watch your step! Too late...'])}")
    trap_outcomes = ["...Click! A dart shoots out, hitting you for 3 damage!",
                     "...A net drops from the ceiling! You struggle free, but lose 5 gold.",
                     "...It's just a loose tile. Nothing happens.",
                     "...A comical spring noise echoes. You lose 1 HP from surprise.",
                     "...Slime covers the floor! You slip and lose 2 HP."]
    result = random.choice(trap_outcomes); print(result)
    if "3 damage" in result: player['hp'] = max(1, player['hp'] - 3)
    elif "lose 5 gold" in result: player['gold'] = max(0, player['gold'] - 5)
    elif "lose 1 HP" in result: player['hp'] = max(1, player['hp'] - 1)
    elif "lose 2 HP" in result: player['hp'] = max(1, player['hp'] - 2)

    if player['hp'] <= 0: print("That trap was surprisingly effective!"); game_over = True; return "game_over"
    return "continue"

def event_mysterious_merchant():
    """A merchant selling one weird item."""
    global player
    print(f"\n{random.choice(['A strange merchant appears, offering only one item.', 'From the shadows emerges a merchant... with just one thing.', 'A bizarre vendor beckons...'])}")
    possible_items = [name for name, data in LOOT.items() if data[0] == 'junk' or name == "Rubber Chicken" or name == "Cardboard Box"]
    if not possible_items: return "continue"
    item_name = random.choice(possible_items)
    item_data = LOOT[item_name]
    cost = random.randint(item_data[3] * 2, item_data[3] * 5 + 10)
    description = item_data[4]

    print(f"'Behold! The legendary {item_name}! {description} A bargain at {cost} gold!'")
    print("1. Buy it!")
    print("2. 'No thanks.'")

    choice = ""  
    while choice not in ['1', '2']:  
        choice = input("> ").strip()


    if choice == '1':
        if player['gold'] >= cost:
            player['gold'] -= cost; player['inventory'].append(item_name)
            print(f"You bought the {item_name}! The merchant vanishes.")
            if item_name == "Mysterious Orb": player['weird_items'] += 1
        else: print("'Come back when you have REAL money!' The merchant vanishes.")
    elif choice == '2': print("'Your loss!' The merchant vanishes in a puff of smoke.")

    return "continue"

def event_honest_merchant():
    """A rare honest merchant! (Maybe)"""
    global player
    print(f"\n{random.choice(HONEST_MERCHANT_LINES)} An unusually non-shady merchant waves you over.")
    is_actually_honest = random.random() < 0.7 # Reduced honesty chance!
    if is_actually_honest:
        print("'Reasonable prices! Quality goods!'")
    else:
        print("'Best prices, friend! Totally legit!' (He winks suspiciously)")

    items_for_sale = {}
    for _ in range(random.randint(2, 4)):
         item_type = random.choice(["weapon", "armor"])
         possible_gear = [name for name, data in LOOT.items() if data[0] == item_type]
         if possible_gear:
             item_name = random.choice(possible_gear)
             if item_name not in items_for_sale:
                 base_value = max(1, LOOT[item_name][3])
                 display_price = int(base_value * random.uniform(1.8, 3.5)) if not is_actually_honest else base_value # Higher scam price
                 items_for_sale[item_name] = display_price

    if not items_for_sale: print("'Ah, seems I'm out of stock today!'"); return "continue"

    print("Merchant's Wares:")
    options = list(items_for_sale.keys())
    for i, item_name in enumerate(options):
        print(f"{i+1}. {item_name} - {items_for_sale[item_name]} G ({LOOT[item_name][4]})")

    choice = -1
    try: buy_input = input(f"Enter item number to buy (1-{len(options)}), or 0 to cancel: ").strip(); choice = int(buy_input)
    except ValueError: print("Invalid input."); return "continue"

    if 1 <= choice <= len(options):
        item_name = options[choice-1]; cost = items_for_sale[item_name]
        if player['gold'] >= cost:
            player['gold'] -= cost; player['inventory'].append(item_name)
            if is_actually_honest: print(f"Bought {item_name} for a fair price!")
            else:
                print(f"Bought {item_name}. It feels... cheaper than you paid.")
                if random.random() < 0.2: # 20% chance the scam item breaks
                     print(f"Oh no! The {item_name} you just bought crumbles to dust!")
                     player['inventory'].remove(item_name)
        else: print("'Looks like you're a bit short.'")
    else: print("'Changed your mind? Fair enough!'")

    return "continue"

def event_meme_blessing():
    """Receive a temporary meme blessing."""
    global player
    print(f"\n{random.choice(['A beam of pure meme energy shines down upon you!', 'You suddenly feel... extremely online.', 'The RNG gods smile upon you!'])}")
    blessings = ["You feel... Dank. (+2 Attack for a bit!)", "You are filled with Big Dick Energy! (+2 Defense for a bit!)", "Stonks! You find 15 Gold!", "You feel the power of Doge! (+5 Max HP temporarily!)", "You achieve Peak Performance! (No actual effect, just vibes).", "You are blessed by the Spaghetti Monster! (+3 HP).", "You gain the 'Plot Armor' buff! (Probably does nothing)."]
    result = random.choice(blessings); print(result)
    if "Attack" in result: pass # Flavor only
    elif "Defense" in result: pass # Flavor only
    elif "Gold" in result: player['gold'] += 15
    elif "Max HP" in result: player['hp'] += 5; player['max_hp'] += 5
    elif "+3 HP" in result: player['hp'] = min(player['max_hp'], player['hp'] + 3)
    return "continue"

def event_floppy_disk():
    """Try to read the Floppy Disk of Doom."""
    global player
    if not has_floppy(): return "continue"

    print("\nYou decide to examine the Floppy Disk of Doom.")
    print("You don't have a drive, but you try inserting it into a crack in the wall.")
    print("1. Try REALLY hard to insert it.")
    print("2. Give up.")

    choice = ""  
    while choice not in ['1', '2']:  
        choice = input("> ").strip()


    if choice == '1':
        disk_results = ["The wall whirs! It prints '404 Not Found'.", "Sparks fly! Lose 4 HP.", "The disk is absorbed! You gain 10 XP!", "It plays a tinny version of the Nyan Cat theme.", "A Literal Bug crawls out!", "It prints a recipe for bean dip."]
        result = random.choice(disk_results); print(result)
        try: player['inventory'].remove("Floppy Disk of Doom")
        except ValueError: pass
        if "Lose 4 HP" in result: player['hp'] = max(1, player['hp'] - 4)
        elif "gain 10 XP" in result: gain_xp(10)
        elif "Bug" in result: return combat()
        elif "bean dip" in result: player['inventory'].append("Bean Dip Recipe")
    elif choice == '2': print("Probably for the best. It is doomed, after all.")

    if player['hp'] <= 0: player['hp'] = 1; print("Messing with old tech is dangerous! (1 HP left)")
    return "continue"

def event_pokeball():
    """Try to catch an enemy."""
    global player
    if not has_pokeball(): return "continue"

    print("\nYou encounter a weak-looking Grumpy Goblin!")
    print("You remember you have an empty Pokeball!")
    print("1. Throw the Pokeball!")
    print("2. Just fight normally.")
    print("3. Run away.")

    choice = ""  
    while choice not in ['1', '2', '3']:  
        choice = input("> ").strip()


    if choice == '1':
        print("You throw the Pokeball...")
        time.sleep(1)
        # Remove pokeball whether it works or not
        try: player['inventory'].remove("Pokeball (Empty)")
        except ValueError: pass

        catch_chance = 0.15 # Base catch chance
        if random.random() < catch_chance:
            print("...Wiggle... Wiggle... Click! Gotcha! The Grumpy Goblin was caught!")
            player['inventory'].append("Grumpy Goblin (Caught)") # Add as junk item
            print("(Added Grumpy Goblin (Caught) to inventory!)")
            return "continue" # Treat as winning without XP/gold
        elif random.random() < 0.5: # Chance ball breaks on fail
             print("...The Pokeball bounces off and breaks!")
             return combat() # Failed catch, start combat
        else:
            print("...The Pokeball bounces off! The Goblin is angry!")
            player['inventory'].append("Pokeball (Empty)") # Give it back if it didn't break
            print("(The Pokeball returned to your inventory)")
            return combat() # Failed catch, start combat
    elif choice == '2': print("You decide to fight it the old-fashioned way."); return combat()
    elif choice == '3': print("You decide not to risk it and run away."); return "fled"

    return "continue"

def event_companion_cube():
     """Flavor event for the Companion Cube."""
     if not has_cube(): return "continue"
     cube_lines = ["You glance at your Companion Cube. It seems... content.",
                   "The Companion Cube provides silent moral support.",
                   "You pat the Companion Cube. It doesn't react, but you feel better.",
                   "You briefly consider incinerating the Companion Cube, but decide against it."]
     print(f"\n{random.choice(cube_lines)}")
     if random.random() < 0.05: print("You feel strangely protected by its presence! (+1 Defense for a bit)")
     return "continue"

def event_plumbus():
    """Explain the Plumbus."""
    if not has_plumbus(): return "continue"
    print("\nYou take out the Plumbus. Everyone knows what it does:")
    time.sleep(0.5); print("- First, they take the dinglebop...")
    time.sleep(0.5); print("- ...and smooth it out with a bunch of schleem.")
    time.sleep(0.5); print("- The schleem is then repurposed for later batches.")
    time.sleep(0.5); print("- They take the dinglebop and push it through the grumbo...")
    time.sleep(0.5); print("- ...where the fleeb is rubbed against it.")
    time.sleep(0.5); print("It's important that the fleeb is rubbed, because the fleeb has all the fleeb juice.")
    time.sleep(0.5); print("Then, a schlami shows up, and he rubs it... and spits on it.")
    time.sleep(0.5); print("They cut the fleeb.")
    time.sleep(0.5); print("There's several hizzards in the way.")
    time.sleep(0.5); print("The blamfs rub against the chumbles.")
    time.sleep(0.5); print("And the ploobis and grumbo are shaved away.")
    time.sleep(0.5); print("That leaves you with... a regular old Plumbus.")
    print("(You feel enlightened, but gain nothing else.)")
    return "continue"

def event_elder_scroll():
    """Read the Elder Scroll."""
    global player, game_over
    if not has_scroll(): return "continue"

    print("\nYou hold the Elder Scroll. Its ancient power beckons.")
    print("Reading it could grant immense knowledge... or break your mind.")
    print("1. Read the Scroll (Risky!)")
    print("2. Put it away safely")

    choice = ""  
    while choice not in ['1', '2']:  
        choice = input("> ").strip()


    if choice == '1':
        print("You unfurl the Elder Scroll... Visions flood your mind!")
        try: player['inventory'].remove("Elder Scroll (Readable?)"); print("(The Scroll vanishes after being read)")
        except ValueError: pass

        scroll_outcome = random.random()
        if scroll_outcome < 0.1: # 10% Good outcome
            gained_xp = random.randint(20, 50)
            print(f"You comprehend a fraction of its power! Gained {gained_xp} XP!")
            gain_xp(gained_xp)
        elif scroll_outcome < 0.6: # 50% Bad outcome
            hp_loss = random.randint(5, 15)
            print(f"The knowledge is too much! Your mind burns! Lose {hp_loss} HP!")
            player['hp'] = max(1, player['hp'] - hp_loss)
            if player['hp'] <= 0: print("The Elder Scroll consumed you!"); game_over = True; return "game_over"
        else: # 40% Neutral / Weird outcome
             weird_results = ["You learn the location of every sweetroll ever stolen.",
                              "You see the beginning and end of time. It's confusing.",
                              "You learn how to properly fold a fitted sheet.",
                              "You forget your own name for a moment."]
             print(random.choice(weird_results))
    elif choice == '2':
        print("You decide not to meddle with forces beyond your comprehension.")

    return "continue"

def event_stapler():
    """Event related to the stapler."""
    if not has_stapler(): return "continue"
    stapler_events = ["You clutch your Red Swingline Stapler tightly. It's yours.",
                      "A Grumpy Goblin eyes your stapler greedily. You glare back.",
                      "You briefly consider stapling something to the wall.",
                      "You whisper 'I believe you have my stapler?' to a nearby rock."]
    print(f"\n{random.choice(stapler_events)}")
    # Low chance of combat over the stapler?
    if "Goblin" in stapler_events[-1] and random.random() < 0.1:
         print("The Goblin decides to fight you for it!")
         return combat()
    return "continue"

def event_cake():
    """Is the cake a lie?"""
    global player
    if not has_cake(): return "continue"

    print("\nYou look at the Cake (Maybe Lie?). It looks delicious.")
    print("1. Eat the Cake!")
    print("2. Throw it away (Just in case)")
    print("3. Keep carrying it (It's probably fine)")

    choice = ""  
    while choice not in ['1', '2', '3']:  
        choice = input("> ").strip()


    if choice == '1':
         print("You take a bite...")
         time.sleep(0.5)
         try: player['inventory'].remove("Cake (Maybe Lie?)")
         except ValueError: pass
         if random.random() < 0.7: # 70% chance it's good
              heal = random.randint(5, 10)
              print(f"It's delicious and moist! You heal {heal} HP!")
              player['hp'] = min(player['max_hp'], player['hp'] + heal)
         else: # 30% chance it's a lie (trap)
              damage = random.randint(3, 6)
              print(f"The cake WAS a lie! It explodes slightly! Lose {damage} HP!")
              player['hp'] = max(1, player['hp'] - damage)
              if player['hp'] <= 0: print("Defeated by cake..."); global game_over; game_over = True; return "game_over"
    elif choice == '2':
         print("You throw the suspicious cake away. Better safe than sorry.")
         try: player['inventory'].remove("Cake (Maybe Lie?)")
         except ValueError: pass
    elif choice == '3':
         print("You keep the cake. It continues to look delicious... maybe.")

    return "continue"
import random

def use_pokeball(enemy):
    base_catch_rate = 0.30  # Default chance (30%)
    
    # Adjust chance based on enemy type
    if "Goblin" in enemy["name"]:
        catch_rate = base_catch_rate + 0.20  # Goblins are easier to catch
    elif "Dragon" in enemy["name"]:
        catch_rate = base_catch_rate - 0.15  # Dragons are harder
    elif "Pigeon" in enemy["name"]:
        catch_rate = base_catch_rate + 0.10  # Birds are unpredictable
    else:
        catch_rate = base_catch_rate  # Standard rate for unknown creatures
    
    # Random chance to catch
    chance = random.random()
    if chance < catch_rate:
        print(f"You successfully caught {enemy['name']} in the Pokeball!")
        player["inventory"].append(f"Caught {enemy['name']}")
        return True
    else:
        print(f"{enemy['name']} broke free!")
        return False


# --- Refactored Exploration ---
# Event Structure: (function, probability, condition_func)
EVENTS = [
    (combat, 0.30, None),
    (lambda: print(random.choice(FOUND_GOLD_MSGS).format(gold=random.randint(5,25))) or "continue" if player.__setitem__('gold', player['gold'] + random.randint(5,25)) else "continue", 0.09, None), # Gold Find
    (event_weird_thing, 0.06, None),
    (event_shady_deal, 0.05, None),
    (event_loot_goblin, 0.03, None),
    (event_mysterious_button, 0.05, None),
    (event_sudden_quiz, 0.05, None),
    (event_mysterious_orb, 0.03, has_orb),
    (event_suspicious_mushroom, 0.03, has_mushroom),
    (event_mystery_food, 0.06, None),
    (event_annoying_bard, 0.03, None),
    (event_trap_floor, 0.04, None),
    (event_mysterious_merchant, 0.03, None),
    (event_honest_merchant, 0.01, None),
    (event_meme_blessing, 0.02, None),
    (event_floppy_disk, 0.02, has_floppy),
    (event_pokeball, 0.02, has_pokeball),
    (event_companion_cube, 0.03, has_cube),
    (event_plumbus, 0.01, has_plumbus), # Rare, requires item
    (event_elder_scroll, 0.01, has_scroll), # Rare, requires item
    (event_stapler, 0.02, has_stapler), # Flavor
    (event_cake, 0.02, has_cake) # Requires cake
    # Total probability ~ 0.97, leaving ~3% chance for Nothing
]

def explore():
    """Player explores, triggering events based on defined structure."""
    global player
    # Bard follow effect
    if player['following_bard'] and random.random() < 0.15:
         bard_actions = ["The bard sings a surprisingly decent tune! +1 HP.", "The bard trips over their own lute.", "The bard finds a shiny penny!", "The bard's song distracts you slightly.", "The bard asks if you've heard their latest single."]
         action = random.choice(bard_actions); print(f"\nWhile exploring, the Annoying Minstrel {action.split('!')[0].lower()}...")
         if "+1 HP" in action: player['hp'] = min(player['max_hp'], player['hp'] + 1)
         elif "penny" in action: player['gold'] += 1; player['inventory'].append("Shiny Penny")
    
    print(f"\n{random.choice(EXPLORE_MSGS)}")
    time.sleep(0.5)
    
    if random.random() < 0.1:
        print(f"...and you trip! {random.choice(['Ouch.', 'Graceful as ever.', 'Who put that there?'])}")
        player['times_tripped'] += 1
        time.sleep(0.3)

    check_gauntlet_upgrade()

    # --- Event Selection ---
    possible_events = []
    for event_func, probability, condition_func in EVENTS:
        if condition_func is None or condition_func():
            possible_events.append((event_func, probability))

    rand_roll = random.random()
    cumulative_prob = 0.0
    chosen_event_func = None

    for event_func, probability in possible_events:
        cumulative_prob += probability
        if rand_roll < cumulative_prob:
            chosen_event_func = event_func
            break

    # Trigger chosen event or 'nothing'
    outcome = "continue"
    if chosen_event_func:
        outcome = chosen_event_func()
        if game_over: return "game_over"
    else:
        print(random.choice(NOTHING_MSGS))
        outcome = "continue"

    # Ensure outcome is valid
    if outcome not in ["continue", "game_over", "fled", "won", "lost", "auto_stopped_meme"]:
         print(f"(Debug: Event returned unexpected outcome: {outcome})")
         outcome = "continue"

    return outcome


# --- True Auto Adventure Mode ---
# --- True Auto Adventure Mode ---
def auto_explore_step():
    """Simulates one step of auto-exploration for True Auto Mode."""
    global player, game_over, AUTO_SPEED, RICKROLL_LYRICS_LIST

    print(f"[AUTO] {random.choice(AUTO_EXPLORE_MSGS)}")
    time.sleep(AUTO_SPEED)

    if random.random() < 0.05:
        print(f"[AUTO] ...tripped!")
        player['times_tripped'] += 1
        time.sleep(AUTO_SPEED)

    check_gauntlet_upgrade()

    event_chance = random.random()
    explore_result = "continue"

    if event_chance < 0.75: # 75% Combat
        print(random.choice(AUTO_COMBAT_START_MSGS))
        time.sleep(AUTO_SPEED)

        # --- Auto Combat Setup ---
        enemy_name = random.choice(list(ENEMIES.keys()))
        enemy_stats = ENEMIES[enemy_name] # Get stats list from ENEMIES

        # Create the local enemy dictionary for THIS fight instance (still needed for HP)
        # We still add the description here, but won't use it for the initial print below
        enemy = { "name": enemy_name, "hp": enemy_stats[0], "max_hp": enemy_stats[0], "attack": enemy_stats[1], "defense": enemy_stats[2], "xp": enemy_stats[3], "gold_min": enemy_stats[4], "gold_max": enemy_stats[5], "description": enemy_stats[6] }


        # Apply difficulty mods
        if game_difficulty == "Realistic":
            enemy['hp'] = int(enemy['hp'] * 1.5); enemy['max_hp'] = enemy['hp']
            enemy['attack'] = int(enemy['attack'] * 1.3); enemy['defense'] = int(enemy['defense'] * 1.2)


        # --- Add initial enemy HP and Description display here ---
        print(f"[AUTO] Engaging {enemy['name']} ({enemy['hp']}/{enemy['max_hp']} HP)")
        # --- Access description directly from ENEMIES using -1 ---
        # Use .get() for key safety, and [-1] for the last element (description)
        print(f"[AUTO] Description: {ENEMIES.get(enemy_name, ['Error: No description.'])[-1]}")
        time.sleep(AUTO_SPEED * 0.8)


        # --- Special Auto Encounter: Meme Sphinx ---
        if enemy['name'] == "Meme Sphinx":
            print("[AUTO] Encountered Meme Sphinx! Answering riddle automatically (probably wrong)...")
            time.sleep(AUTO_SPEED * 0.8)
            # ... (rest of Sphinx logic - it resolves the encounter or leads to loss, no further combat loop here) ...
            if explore_result != "game_over": return explore_result


        # --- Special Auto Encounter: Karen ---
        elif enemy['name'] == "Karen (Manager Hunter)":
             print("[AUTO] Encountered Karen! The manager is called automatically...")
             time.sleep(AUTO_SPEED * 0.8)
             manager_outcome = random.choice(MANAGER_LINES)
             print(f"[AUTO] Manager says: '{manager_outcome}'")
             # ... (manager outcome effects) ...
             if "Chad Goblin" in manager_outcome:
                  print("[AUTO] Manager called backup! Fighting Chad Goblin instead!")
                  enemy_name = "Chad Goblin" # Update enemy_name for the fallback fight
                  enemy_stats = ENEMIES[enemy_name] # Get stats list for the fallback enemy

                  # Create the local enemy dictionary for the fallback fight (still needed for HP)
                  enemy = { "name": enemy_name, "hp": enemy_stats[0], "max_hp": enemy_stats[0], "attack": enemy_stats[1], "defense": enemy_stats[2], "xp": enemy_stats[3], "gold_min": enemy_stats[4], "gold_max": enemy_stats[5], "description": enemy_stats[6] } # Still add description here

                  # Display HP and description for the fallback enemy
                  print(f"[AUTO] Engaging {enemy['name']} ({enemy['hp']}/{enemy['max_hp']} HP)")
                  # --- Access description directly from ENEMIES using -1 for the fallback ---
                  print(f"[AUTO] Description: {ENEMIES.get(enemy_name, ['Error: No description.'])[-1]}")
                  time.sleep(AUTO_SPEED * 0.8)
             else:
                  gain_xp(10)
                  explore_result = "won_combat"

             # ... (Karen defeat logic) ...
             if explore_result != "game_over": return explore_result # Exit if Karen encounter resolved without fallback combat


        # --- Normal Auto Combat (or fallback from Karen) ---
        # This block runs if the event was a normal enemy, or if Karen called backup (Chad Goblin)
        # If the Sphinx or initial Karen encounter resulted in game_over or was won,
        # the explore_result will prevent this block from running.
        if explore_result != "won_combat" and explore_result != "game_over":
            auto_combat_turn = 0
            while player['hp'] > 0 and enemy['hp'] > 0:
                auto_combat_turn += 1
                if auto_combat_turn > 15:
                    print(f"[AUTO] Combat vs {enemy['name']} taking too long, enemy vanishes mysteriously.")
                    time.sleep(AUTO_SPEED)
                    explore_result = "continue"
                    break
                # Player attacks
                print(f"[AUTO] Player attacks {enemy['name']}...")
                time.sleep(AUTO_SPEED * 0.4)
                if random.random() < 0.03:
                     print("[AUTO] Whoops! Attack missed!")
                     time.sleep(AUTO_SPEED * 0.6)
                else:
                     dmg_dealt = calculate_damage(player['attack'], enemy['defense'])
                     # Modify enemy HP using the local enemy dictionary
                     enemy['hp'] -= dmg_dealt
                     print(f"[AUTO] Dealt {dmg_dealt} damage.")
                     time.sleep(AUTO_SPEED * 0.6)
                     print(f"[AUTO] {enemy['name']} HP: {enemy['hp']}/{enemy['max_hp']}")
                     time.sleep(AUTO_SPEED * 0.8)

                     if enemy['name'] == "Grumpy Catctus" and enemy['hp'] > 0 and random.random() < 0.3:
                          prickle_dmg = 1
                          player['hp'] -= prickle_dmg
                          print(f"[AUTO] The {enemy['name']} prickles you back for {prickle_dmg} damage! Your HP: {player['hp']}/{player['max_hp']}")
                          time.sleep(AUTO_SPEED * 0.8)


                if enemy['hp'] <= 0:
                    print(f"[AUTO] Defeated {enemy['name']}!")
                    time.sleep(AUTO_SPEED)
                    xp_gain = enemy['xp'] # Access XP from local enemy dict
                    gold_gain = random.randint(enemy['gold_min'], enemy['gold_max']) # Access gold from local enemy dict
                    gain_xp(xp_gain)
                    if game_over:
                        explore_result = "game_over"
                        time.sleep(AUTO_SPEED * 2)
                        break
                    player['gold'] += gold_gain
                    if random.random() < 0.25:
                        # ... (loot logic) ...
                        pass # Loot logic remains the same
                    time.sleep(AUTO_SPEED)

                    explore_result = "won_combat"
                    break

                # Enemy attacks
                print(f"[AUTO] {enemy['name']}'s turn...") # Access name from local enemy dict
                time.sleep(AUTO_SPEED * 0.4)
                # Special enemy actions (These also access name from local enemy dict)
                if enemy['name'] == "Motivational Speaker Ghost": print("[AUTO] " + random.choice(GHOST_PEP_TALKS)); time.sleep(AUTO_SPEED)
                elif enemy['name'] == "Annoying Minstrel" and random.random() < 0.3: print(f"[AUTO] The {enemy['name']} starts singing an annoying song instead of attacking!"); time.sleep(AUTO_SPEED)
                elif enemy['name'] == "Marketing Gnoll" and random.random() < 0.2: print(f"[AUTO] The {enemy['name']} tries to sell you dungeon insurance instead of attacking!"); time.sleep(AUTO_SPEED)
                elif enemy['name'] == "Philoso-raptor" and random.random() < 0.25:
                     print(f"[AUTO] The {enemy['name']} pauses and asks, '{random.choice(PHILOSORAPTOR_QUESTIONS)}'")
                     time.sleep(AUTO_SPEED * 0.5); print("[AUTO] You take 1 psychic damage trying to comprehend."); player['hp'] -= 1; time.sleep(AUTO_SPEED * 0.8)
                elif enemy['name'] == "The Final Tax Form" and player['gold'] > 0 and random.random() < 0.4:
                     gold_drain = random.randint(1, max(1, player['gold'] // 5)); print(f"[AUTO] The {enemy['name']} levies a tax! You lose {gold_drain} gold!"); player['gold'] -= gold_drain; time.sleep(AUTO_SPEED * 0.8)
                elif enemy['name'] == "Lo-Fi Beats Slime" and random.random() < 0.2: print(f"[AUTO] The {enemy['name']} oozes relaxingly. You feel sleepy... (Turn wasted?)"); time.sleep(AUTO_SPEED)
                elif enemy['name'] == "Printer (Out of Cyan)" and random.random() < 0.3: print(f"[AUTO] The {enemy['name']} jams! It fails to attack."); time.sleep(AUTO_SPEED)
                elif enemy['name'] == "Rickroll Elemental":
                    print(f"[AUTO] The {enemy['name']} decides to sing!")
                    for line in RICKROLL_LYRICS_LIST:
                        print(f"[AUTO] {line}")
                        time.sleep(AUTO_SPEED * 0.05)
                elif enemy['name'] == "Schrodinger's Cat" and random.random() < 0.4: print(f"[AUTO] The {enemy['name']} might be attacking... or not. It phases out this turn."); time.sleep(AUTO_SPEED)
                elif enemy['name'] == "Keyboard Warrior" and random.random() < 0.2: print(f"[AUTO] The {enemy['name']} furiously types insults! Your defense feels lower! (-1 Def flavor)"); time.sleep(AUTO_SPEED)
                elif enemy['name'] == "Sentient Puddle" and random.random() < 0.3: print(f"[AUTO] The {enemy['name']} splashes menacingly! You feel soggy. (No effect)"); time.sleep(AUTO_SPEED)
                else: # Normal attack
                     dmg_taken = calculate_damage(enemy['attack'], player['defense']) # Access attack/defense from local enemy dict
                     player['hp'] -= dmg_taken
                     print(f"[AUTO] The {enemy['name']} attacks you for {dmg_taken} damage! Your HP: {player['hp']}/{player['max_hp']}") # Access name from local enemy dict
                     time.sleep(AUTO_SPEED * 0.8)


                if player['hp'] <= 0:
                    print(f"[AUTO] You were defeated by the {enemy['name']}!") # Access name from local enemy dict
                    # Specific Defeat Messages (These also access enemy name from local enemy dict)
                    if player['level'] == 1: print("[AUTO] Didn't even make it past level 1...")
                    elif enemy['name'] in ["The Final Tax Form", "Final Boss Intern"]: print(f"[AUTO] Maybe don't fight bosses ({enemy['name']}) next time?")
                    elif player['times_tripped'] > 5: print("[AUTO] Perhaps watch your step more?")
                    elif player['hp'] <= -5: print("[AUTO] That was... overkill.")
                    elif enemy['name'] == "Literal Bug": print("[AUTO] Defeated by a bug. How embarrassing.")
                    elif enemy['name'] == "Your Missing Sock": print("[AUTO] The sock got its revenge.")
                    elif enemy['name'] == "Philoso-raptor": print("[AUTO] Defeated by pure logic (and claws).")
                    elif "Karen" in enemy['name']: print("[AUTO] She finally found the manager... it was you.")
                    elif "Chad Goblin" in enemy['name'] and "Karen (Manager Hunter)" not in player['inventory']: print("[AUTO] Karen's backup finished you off.")
                    elif enemy['name'] == "Printer (Out of Cyan)": print("[AUTO] Defeated by office equipment. Tragic.")
                    elif player['quizzes_failed'] > player['level']: print("[AUTO] Maybe study more next time?")
                    elif player['beans_consumed'] > player['level']: print("[AUTO] Your final moments smelled faintly of beans.")

                    print(f"[AUTO] {random.choice(LOSE_ENDINGS)}")
                    time.sleep(AUTO_SPEED)
                    print("[AUTO] Wow, that went horribly in auto-mode! Want more control? Try playing manually (Option 1)!")
                    time.sleep(AUTO_SPEED)
                    game_over = True
                    explore_result = "game_over"
                    break

            if explore_result == "game_over":
                 return explore_result


    elif event_chance < 0.92:
        gold_found = random.randint(5, 25)
        player['gold'] += gold_found
        print(random.choice(AUTO_LOOT_MSGS).format(gold=gold_found))
        time.sleep(AUTO_SPEED)
    else:
        print(random.choice(AUTO_NOTHING_MSGS))
        time.sleep(AUTO_SPEED)


    if random.random() < 0.015:
        print(f"[AUTO] {random.choice(AUTO_RUN_END_MEMES)}")
        time.sleep(AUTO_SPEED * 2)
        return "auto_stopped_meme"

    return "continue"

    """Simulates one step of auto-exploration for True Auto Mode."""


    print(f"[AUTO] {random.choice(AUTO_EXPLORE_MSGS)}")
    time.sleep(AUTO_SPEED) # Use global speed

    if random.random() < 0.05:
        print(f"[AUTO] ...tripped!")
        player['times_tripped'] += 1
        time.sleep(AUTO_SPEED) # Use global speed

    check_gauntlet_upgrade() # Also check gauntlet in auto

    event_chance = random.random()
    explore_result = "continue"

    # Auto mode has slightly different event chances - maybe more combat/gold?
    if event_chance < 0.75: # 75% Combat
        print(random.choice(AUTO_COMBAT_START_MSGS))
        time.sleep(AUTO_SPEED) # Use global speed

        # --- Auto Combat Setup ---
        enemy_name = random.choice(list(ENEMIES.keys()))
        enemy_stats = ENEMIES[enemy_name]
        enemy = { "name": enemy_name, "hp": enemy_stats[0], "max_hp": enemy_stats[0], "attack": enemy_stats[1], "defense": enemy_stats[2], "xp": enemy_stats[3], "gold_min": enemy_stats[4], "gold_max": enemy_stats[5] }

        # Apply difficulty mods in auto too
        if game_difficulty == "Realistic":
            enemy['hp'] = int(enemy['hp'] * 1.5); enemy['max_hp'] = enemy['hp']
            enemy['attack'] = int(enemy['attack'] * 1.3); enemy['defense'] = int(enemy['defense'] * 1.2)

        # --- Add initial enemy HP display here ---
        print(f"[AUTO] Engaging {enemy['name']} ({enemy['hp']}/{enemy['max_hp']} HP)")
        print(f"[AUTO] Description: {enemy['description']}") # Display description for the backup
        time.sleep(AUTO_SPEED * 0.8) # Slightly shorter pause after engagement

        # --- Special Auto Encounter: Meme Sphinx ---
        if enemy['name'] == "Meme Sphinx":
            print("[AUTO] Encountered Meme Sphinx! Answering riddle automatically (probably wrong)...")
            time.sleep(AUTO_SPEED * 0.8) # Use global speed multiplier
            if random.random() < 0.3:
                 print("[AUTO] Guessed correctly! Got loot!")
                 gain_xp(enemy['xp'])
                 gold_found = random.randint(enemy['gold_min'], enemy['gold_max'])
                 player['gold'] += gold_found
                 if random.random() < 0.5:
                     loot_name = random.choice(["Mysterious Orb", "Questionable Rock", "+1 Sock", "Motivational Poster"])
                     player['inventory'].append(loot_name)
                 explore_result = "won_combat"
            else:
                 hp_loss = random.randint(5, 10)
                 gold_loss = random.randint(2, 8)
                 print(f"[AUTO] Guessed wrong! Lost {hp_loss} HP and {gold_loss} Gold.")
                 player['hp'] = max(1, player['hp'] - hp_loss)
                 player['gold'] = max(0, player['gold'] - gold_loss)
                 player['quizzes_failed'] += 1
                 if player['hp'] <= 0:
                     print(f"[AUTO] Defeated by the riddle of the {enemy['name']}!")
                     if player['hp'] <= -5: print("[AUTO] That defeat was... intellectually brutal.")
                     print(f"[AUTO] {random.choice(LOSE_ENDINGS)}")
                     print("[AUTO] Wow, that went horribly in auto-mode! Want more control? Try playing manually (Option 1)!")
                     game_over = True
                     explore_result = "game_over"
                 else:
                     explore_result = "continue"
            if explore_result != "game_over": return explore_result

        # --- Special Auto Encounter: Karen ---
        elif enemy['name'] == "Karen (Manager Hunter)":
             print("[AUTO] Encountered Karen! The manager is called automatically...")
             time.sleep(AUTO_SPEED * 0.8)
             manager_outcome = random.choice(MANAGER_LINES)
             print(f"[AUTO] Manager says: '{manager_outcome}'")
             if "take 15 gold" in manager_outcome: player['gold'] += 15
             elif "Lose 5 HP" in manager_outcome: player['hp'] = max(1, player['hp'] - 5)
             elif "here's 5 gold" in manager_outcome: player['gold'] += 5
             elif "+1 Attack, -1 Defense" in manager_outcome: player['attack'] += 1; player['defense'] = max(0, player['defense'] - 1)
             elif "Chad Goblin" in manager_outcome:
                  print("[AUTO] Manager called backup! Fighting Chad Goblin instead!")
                  enemy_name = "Chad Goblin"
                  enemy_stats = ENEMIES[enemy_name]
                  enemy = { "name": enemy_name, "hp": enemy_stats[0], "max_hp": enemy_stats[0], "attack": enemy_stats[1], "defense": enemy_stats[2], "xp": enemy_stats[3], "gold_min": enemy_stats[4], "gold_max": enemy_stats[5] }
                  print(f"[AUTO] Engaging {enemy['name']} ({enemy['hp']}/{enemy['max_hp']} HP)")
                  time.sleep(AUTO_SPEED * 0.8)
             else:
                  gain_xp(10)
                  explore_result = "won_combat"

             if player['hp'] <= 0:
                  print(f"[AUTO] Defeated by the {enemy['name']} encounter!")
                  if player['hp'] <= -5: print("[AUTO] The paperwork was just too much.")
                  print(f"[AUTO] {random.choice(LOSE_ENDINGS)}")
                  game_over = True
                  explore_result = "game_over"
             elif "Chad Goblin" not in manager_outcome:
                  if explore_result != "game_over": return explore_result

        # --- Normal Auto Combat (or fallback) ---
        if explore_result != "won_combat" and explore_result != "game_over":
            auto_combat_turn = 0
            while player['hp'] > 0 and enemy['hp'] > 0:
                auto_combat_turn += 1
                if auto_combat_turn > 15:
                    print(f"[AUTO] Combat vs {enemy['name']} taking too long, enemy vanishes mysteriously.")
                    time.sleep(AUTO_SPEED) # Use global speed
                    explore_result = "continue"
                    break
                # Player attacks
                print(f"[AUTO] Player attacks {enemy['name']}...")
                time.sleep(AUTO_SPEED * 0.4) # Short pause
                if random.random() < 0.03:
                     print("[AUTO] Whoops! Attack missed!")
                     time.sleep(AUTO_SPEED * 0.6) # Pause after miss
                else:
                     dmg_dealt = calculate_damage(player['attack'], enemy['defense'])
                     enemy['hp'] -= dmg_dealt
                     print(f"[AUTO] Dealt {dmg_dealt} damage.")
                     time.sleep(AUTO_SPEED * 0.6) # Pause after damage
                     print(f"[AUTO] {enemy['name']} HP: {enemy['hp']}/{enemy['max_hp']}")
                     time.sleep(AUTO_SPEED * 0.8) # Pause after showing HP

                     if enemy['name'] == "Grumpy Catctus" and enemy['hp'] > 0 and random.random() < 0.3:
                          prickle_dmg = 1
                          player['hp'] -= prickle_dmg
                          print(f"[AUTO] The {enemy['name']} prickles you back for {prickle_dmg} damage! Your HP: {player['hp']}/{player['max_hp']}")
                          time.sleep(AUTO_SPEED * 0.8)


                if enemy['hp'] <= 0:
                    print(f"[AUTO] Defeated {enemy['name']}!")
                    time.sleep(AUTO_SPEED) # Pause after win
                    xp_gain = enemy['xp']
                    gold_gain = random.randint(enemy['gold_min'], enemy['gold_max'])
                    gain_xp(xp_gain)
                    if game_over:
                        explore_result = "game_over"
                        time.sleep(AUTO_SPEED * 2) # Longer pause on win/game over
                        break
                    player['gold'] += gold_gain
                    if random.random() < 0.25:
                        if LOOT:
                            loot_name = random.choice(list(LOOT.keys()))
                            player['inventory'].append(loot_name)
                            if loot_name == "Infinity Stone (Generic)":
                                if player['has_empty_gauntlet']:
                                     player['infinity_stones_held'] += 1
                                     if player['infinity_stones_held'] >= 6:
                                          print("[AUTO] *** COLLECTED ALL INFINITY STONES IN AUTO-MODE! ***")
                                          player['inventory'] = [item for item in player['inventory'] if item != "Infinity Gauntlet (Empty)" and item != "Infinity Stone (Generic)"]
                                          player['inventory'].append("Infinity Gauntlet (Charged)")
                                          player['has_empty_gauntlet'] = False; player['has_charged_gauntlet'] = True
                                          print("[AUTO] Gauntlet charged! (Will need manual snap later)")
                            elif loot_name == "Infinity Gauntlet (Empty)":
                                 if not player['has_empty_gauntlet'] and not player['has_charged_gauntlet']:
                                     player['has_empty_gauntlet'] = True
                                 else:
                                      player['inventory'].remove("Infinity Gauntlet (Empty)")
                    time.sleep(AUTO_SPEED) # Pause after loot

                    explore_result = "won_combat"
                    break

                # Enemy attacks
                print(f"[AUTO] {enemy['name']}'s turn...")
                time.sleep(AUTO_SPEED * 0.4)
                # Special enemy actions (if they exist and skip turn, a delay should be inside their block)
                if enemy['name'] not in ["Motivational Speaker Ghost", "Annoying Minstrel", "Marketing Gnoll", "Philoso-raptor", "The Final Tax Form", "Lo-Fi Beats Slime", "Printer (Out of Cyan)", "Rickroll Elemental", "Schrodinger's Cat", "Keyboard Warrior", "Sentient Puddle"]:
                     dmg_taken = calculate_damage(enemy['attack'], player['defense'])
                     player['hp'] -= dmg_taken
                     print(f"[AUTO] The {enemy['name']} attacks you for {dmg_taken} damage! Your HP: {player['hp']}/{player['max_hp']}")
                     time.sleep(AUTO_SPEED * 0.8) # Pause after attack


                # Check HP after enemy action
                if player['hp'] <= 0:
                    print(f"[AUTO] You were defeated by the {enemy['name']}!")
                    # Specific Defeat Messages
                    if player['level'] == 1: print("[AUTO] Didn't even make it past level 1...")
                    elif enemy['name'] in ["The Final Tax Form", "Final Boss Intern"]: print(f"[AUTO] Maybe don't fight bosses ({enemy['name']}) next time?")
                    elif player['times_tripped'] > 5: print("[AUTO] Perhaps watch your step more?")
                    elif player['hp'] <= -5: print("[AUTO] That was... overkill.")
                    elif enemy['name'] == "Literal Bug": print("[AUTO] Defeated by a bug. How embarrassing.")
                    elif enemy['name'] == "Your Missing Sock": print("[AUTO] The sock got its revenge.")
                    elif enemy['name'] == "Philoso-raptor": print("[AUTO] Defeated by pure logic (and claws).")
                    elif "Karen" in enemy['name']: print("[AUTO] She finally found the manager... it was you.")
                    elif "Chad Goblin" in enemy['name'] and "Karen (Manager Hunter)" not in player['inventory']: print("[AUTO] Karen's backup finished you off.")
                    elif enemy['name'] == "Printer (Out of Cyan)": print("[AUTO] Defeated by office equipment. Tragic.")
                    elif player['quizzes_failed'] > player['level']: print("[AUTO] Maybe study more next time?")
                    elif player['beans_consumed'] > player['level']: print("[AUTO] Your final moments smelled faintly of beans.")

                    print(f"[AUTO] {random.choice(LOSE_ENDINGS)}")
                    time.sleep(AUTO_SPEED) # Pause after losing message
                    print("[AUTO] Wow, that went horribly in auto-mode! Want more control? Try playing manually (Option 1)!")
                    time.sleep(AUTO_SPEED) # Final pause before returning
                    game_over = True
                    explore_result = "game_over"
                    break

            # After the combat loop finishes (win or lose)
            if explore_result == "game_over":
                 return explore_result


    elif event_chance < 0.92: # Gold Find
        gold_found = random.randint(5, 25)
        player['gold'] += gold_found
        print(random.choice(AUTO_LOOT_MSGS).format(gold=gold_found))
        time.sleep(AUTO_SPEED) # Pause after finding gold
    else: # 8% Nothing
        print(random.choice(AUTO_NOTHING_MSGS))
        time.sleep(AUTO_SPEED) # Pause after finding nothing


    # Rare funny auto-adventure outcomes for True Auto
    if random.random() < 0.015:
        print(f"[AUTO] {random.choice(AUTO_RUN_END_MEMES)}")
        time.sleep(AUTO_SPEED * 2) # Longer pause on meme ending
        return "auto_stopped_meme"

    return "continue"


def run_true_auto_adventure(max_steps=1000):
    """Runs the game automatically with scrolling text until stopped or condition met."""
    global game_over, AUTO_SPEED # Declare AUTO_SPEED as global

    print("\n--- TRUE AUTO ADVENTURE MODE ---")
    print("(Watching the chaos unfold...)")
    time.sleep(AUTO_SPEED * 3) # Pause after start message

    steps = 0

    # The small delay after each step is now handled by the sleeps INSIDE auto_explore_step
    # Removing the redundant time.sleep(0.05) here.

    while steps < max_steps and not game_over:
        step_result = auto_explore_step()
        steps += 1

        if step_result == "game_over":
            break
        if step_result == "auto_stopped_meme":
            print("[TRUE AUTO] Well, that was weird. Stopping run.")
            # Delay handled inside auto_explore_step
            break

        # Print status update periodically
        if steps % 25 == 0: # Status update every 25 steps
             print(f"[TRUE AUTO] --- Step {steps} --- HP: {player['hp']}/{player['max_hp']}, Gold: {player['gold']}, Level: {player['level']} ---")
             time.sleep(AUTO_SPEED * 4) # Longer pause for status update


    print("\n--- TRUE AUTO ADVENTURE ENDED ---")
    time.sleep(AUTO_SPEED * 2) # Pause after end message
    if not game_over:
        display_stats() # Display final stats if not game over from defeat

# --- Game Setup ---
def setup_player():
    """Gets player name and class."""
    global player, game_difficulty

    p_name = ""
    while not p_name:
        p_name = input(f"Enter your legendary name ({player['name']}): ").strip()
        if not p_name: p_name = player['name']
    player['name'] = p_name

    print("\nChoose your Class:")
    print("1. Brawler (Strönk)")
    print("2. Tank (Thicc)")
    print("3. Sneaker (Fast?)")
    print("4. Wizard? (Glass Cannon??)")
    print("5. Gamer (Max APM)")
    class_choice = ""
    while class_choice not in ['1', '2', '3', '4', '5']:
        class_choice = input("> ").strip()
        if class_choice == '': class_choice = '1'

    print("\nChoose Difficulty:")
    print("1. Normal (Standard memes)")
    print("2. Realistic (Meme Souls - Enemies tougher!)")
    diff_choice = ""
    while diff_choice not in ['1', '2']:
        diff_choice = input("> ").strip()
        if diff_choice == '': diff_choice = '1'

    game_difficulty = "Realistic" if diff_choice == '2' else "Normal"
    print(f"Difficulty set to: {game_difficulty}")

    # Reset stats
    player['level'] = 1; player['xp'] = 0; player['xp_needed'] = 10
    player['hp'] = 20; player['max_hp'] = 20; player['attack'] = 3; player['defense'] = 1
    player['gold'] = 10; player['weapon'] = "Fists of Fury"; player['armor'] = "Basic Tunic"
    player['inventory'] = []; player['weird_items'] = 0; player['enemies_eloped_with'] = 0
    player['times_tripped'] = 0; player['quizzes_failed'] = 0; player['beans_consumed'] = 0
    player['following_bard'] = False; player['infinity_stones_held'] = 0; player['has_empty_gauntlet'] = False; player['has_charged_gauntlet'] = False

    # Apply class bonuses
    if class_choice == '1': player['class'] = "Brawler"; player['attack'] += 1; player['max_hp'] += 5; player['hp'] = player['max_hp']; player['weapon'] = "Slightly Bigger Fists"
    elif class_choice == '2': player['class'] = "Tank"; player['defense'] += 1; player['max_hp'] += 10; player['hp'] = player['max_hp']; player['armor'] = "Slightly Thicker Tunic"
    elif class_choice == '3': player['class'] = "Sneaker"; player['attack'] += 1; player['weapon'] = "Pointy Thing"
    elif class_choice == '4': player['class'] = "Wizard?"; player['attack'] += 2; player['max_hp'] -= 5; player['hp'] = player['max_hp']; player['weapon'] = "Sparkly Stick"; player['armor'] = "Bath Robe"
    elif class_choice == '5': player['class'] = "Gamer"; player['gold'] += 15

    # Apply difficulty malus to player?
    if game_difficulty == "Realistic":
         print("Realistic Mode: You feel slightly less heroic...")
         player['max_hp'] -= 2
         player['hp'] = player['max_hp']
         player['attack'] -= 1
         player['attack'] = max(1, player['attack'])

    print(random.choice(INTRO_MSGS).format(name=player['name'], player_class=player['class']))
    display_stats()
    input("Press Enter to start adventuring...")

def manage_gear():
    """Allows the player to equip items from their inventory."""
    global player

    while True:
        print("\n--- MANAGE GEAR ---")
        display_stats() # Show current stats and equipped gear
        print("-" * 20)

        equipable_items = []
        # Find equipable items (weapons or armor with bonuses) in inventory
        for item_name in player['inventory']:
            if item_name in LOOT:
                item_data = LOOT[item_name]
                item_type = item_data[0]
                attack_bonus = item_data[1]
                defense_bonus = item_data[2]
                # Only list items that are weapon/armor and provide a bonus
                if (item_type == "weapon" and attack_bonus > 0) or (item_type == "armor" and defense_bonus > 0):
                     equipable_items.append(item_name)
            # Also handle items that might be equipable but not in LOOT with bonuses initially?
            # For now, stick to items defined in LOOT with bonuses > 0.

        if not equipable_items:
            print("Your inventory contains no equipable items (or they offer no bonuses).")
            print("-------------------")
            input("Press Enter to return...")
            return # Exit the gear management function

        print("Items available to equip (from inventory):")
        for i, item_name in enumerate(equipable_items):
            item_data = LOOT[item_name]
            bonus_str = ""
            if item_data[0] == "weapon": bonus_str = f"+{item_data[1]} Atk"
            elif item_data[0] == "armor": bonus_str = f"+{item_data[2]} Def"
            print(f"{i + 1}. {item_name} ({bonus_str})")

        print("0. Back")
        print("-" * 20)

        choice = input("Enter number to equip, or 0 to go back: ").strip()

        if choice == '0':
            return # Exit the gear management function

        try:
            choice_index = int(choice) - 1
            if 0 <= choice_index < len(equipable_items):
                selected_item_name = equipable_items[choice_index]
                selected_item_data = LOOT[selected_item_name]
                item_type = selected_item_data[0]
                new_attack_bonus = selected_item_data[1]
                new_defense_bonus = selected_item_data[2]

                old_item_name = ""
                old_attack_bonus = 0
                old_defense_bonus = 0
                equipped_stat = ""

                if item_type == "weapon":
                    old_item_name = player['weapon']
                    # Get bonus of currently equipped item
                    old_item_data = LOOT.get(old_item_name)
                    if old_item_data: # If the old item is in LOOT
                         old_attack_bonus = old_item_data[1]
                    else: # Handle initial gear like "Fists of Fury" if not in LOOT initially
                         # Assuming "Fists of Fury" gave the initial +3 Attack
                         if old_item_name == "Fists of Fury":
                             old_attack_bonus = 3 # Special case for initial gear
                         # If other non-LOOT items could be equipped, add their bonus logic here
                         # (Currently not possible with the given loot/equip logic)

                    # Update player stats
                    player['attack'] = player['attack'] - old_attack_bonus + new_attack_bonus
                    player['weapon'] = selected_item_name
                    equipped_stat = "Attack"
                    # Move items in inventory
                    player['inventory'].remove(selected_item_name)
                    # Don't add the starting gear back to inventory
                    if old_item_name != "Fists of Fury" and old_item_name != "Basic Tunic":
                         player['inventory'].append(old_item_name)

                elif item_type == "armor":
                    old_item_name = player['armor']
                     # Get bonus of currently equipped item
                    old_item_data = LOOT.get(old_item_name)
                    if old_item_data: # If the old item is in LOOT
                         old_defense_bonus = old_item_data[2]
                    else: # Handle initial gear like "Basic Tunic" if not in LOOT initially
                         # Assuming "Basic Tunic" gave the initial +1 Defense
                         if old_item_name == "Basic Tunic":
                             old_defense_bonus = 1 # Special case for initial gear
                         # If other non-LOOT items could be equipped, add their bonus logic here

                    # Update player stats
                    player['defense'] = player['defense'] - old_defense_bonus + new_defense_bonus
                    player['armor'] = selected_item_name
                    equipped_stat = "Defense"
                    # Move items in inventory
                    player['inventory'].remove(selected_item_name)
                    # Don't add the starting gear back to inventory
                    if old_item_name != "Fists of Fury" and old_item_name != "Basic Tunic":
                        player['inventory'].append(old_item_name)

                print(f"\nYou equipped {selected_item_name}!")
                print(f"Your {equipped_stat} is now {player[equipped_stat]}.")
                if old_item_name != "Fists of Fury" and old_item_name != "Basic Tunic":
                     print(f"{old_item_name} was moved back to your inventory.")

            else:
                print("Invalid number.")
        except ValueError:
            print("Invalid input. Please enter a number.")

# --- Main Game Loop ---
def main_loop():
    """The main loop that runs the game."""
    global game_over

    print("\n" + "="*30)
    print("   SUPER SIMPLE MEMY RPG DELUXE!")
    print("   TURBO CHAMPIONSHIP EDITION!")
    print(f"    Reach Level {WIN_LEVEL} to Win!")
    print("="*30)
    time.sleep(1)

    setup_player()

    # Ensure starter gear is in LOOT with its bonuses after setup
    # Use the stats from setup_player which include class bonuses
    initial_attack = player['attack'] - (1 if player['class'] == "Brawler" else 0) - (1 if player['class'] == "Sneaker" else 0) - (2 if player['class'] == "Wizard?" else 0)
    initial_defense = player['defense'] - (1 if player['class'] == "Tank" else 0)

    # Adjust base stats to 0 after calculating initial gear bonuses
    # This is crucial for the equip logic to work correctly by adding/subtracting bonuses.
    player['attack'] = 0
    player['defense'] = 0

    # Set the bonuses for the initial gear based on the stats *before* setting base to 0
    LOOT["Fists of Fury"] = ["weapon", initial_attack, 0, 0, "Your default punchy tools."]
    LOOT["Basic Tunic"] = ["armor", 0, initial_defense, 0, "Doesn't offer much protection."]

    # Now apply the bonuses from the initial gear to the base 0/0 stats
    player['attack'] += LOOT["Fists of Fury"][1]
    player['defense'] += LOOT["Basic Tunic"][2]


    while not game_over:
        print("\n" + "="*10 + " Main Menu " + "="*10)
        print("1. Explore Manually!")
        print("2. View Stats")
        print("3. View Inventory")
        print("4. Manage Gear") # Added new option
        if player['has_charged_gauntlet']:
             print("S. SNAP YOUR FINGERS! (End Game)")
        print("T. TRUE Auto Adventure (Watch Only)")
        print("Q. Quit")
        print("="*31)

        choice = input(f"What now, {player['name']}? ").strip().upper()

        if choice == '1':
            explore_result = explore()
            if explore_result == "game_over": break
        elif choice == '2':
            display_stats()
            input("\nPress Enter...")
        elif choice == '3':
            display_inventory()
            input("\nPress Enter...")
        elif choice == '4': # Call the new function
             manage_gear()
        elif choice == 'S' and player['has_charged_gauntlet']:
             print("\nYou raise the Infinity Gauntlet...")
             snap_confirm = input("Are you SURE you want to snap? (Y/N): ").strip().upper()
             if snap_confirm == 'Y':
                  print("\n*** SNAP! ***")
                  print("Half of all life... or maybe just some dust bunnies... disappear.")
                  print("Reality feels... different. You win?")
                  if player['gold'] < 10: print("You wish for more gold, but it doesn't work like that.")
                  game_over = True
                  break
             else:
                  print("You decide against ultimate power for now. Wise.")
        elif choice == 'T':
            run_true_auto_adventure(max_steps=random.randint(75, 200))
            if game_over: break
        elif choice == 'Q':
            print("\nQuit? But why? (Y/N)")
            if input("> ").strip().upper() == 'Y':
                print(random.choice(["Fine, be that way. Farewell!", "See ya!", "Ok, quitting time."]))
                break
            else:
                print(random.choice(["Ok, back to the action!", "Adventure calls!", "Good choice!"]))
        else:
            print(random.choice(["Invalid choice, try again!", "Huh?", "That's not an option...", "Did you type that right?", "Try 1, 2, 3, 4, T, S, or Q.", "Boop?"]))
            time.sleep(1)

    # --- Post-Game ---
    print("\n" + "="*15 + " GAME FINISHED " + "="*15)
    # Option to view final stats
    view_stats_choice = input("View final stats? (Y/N): ").strip().upper()
    if view_stats_choice == 'Y':
        display_stats()
        display_inventory()
        print("="*48)


# --- Run Game ---

try:
    main_loop()
except KeyboardInterrupt:
    print("\nCtrl+C detected! Stopping game abruptly.")
finally:
    print(f"\n--- Game Session Over --- {random.choice(['Thanks for playing!', 'Come back soon!', 'Hope you had fun!'])}")



