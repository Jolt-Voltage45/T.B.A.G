import os
os.system('clear')
import time

def clear_screen():
    #It clears the terminal on the Windows, and Mac
    os.system('clear' if os.name == 'nt' else 'clear')

def clock(seconds):
    time.sleep(seconds)

def intro_game():
    clear_screen()
    print("""
     ↂↂↂↂↂↂↂↂↂↂↂↂↂↂↂↂↂↂↂↂↂↂↂↂↂↂↂↂↂↂↂ
          📚 ESCAPING THE SCHOOL📚
     ↂↂↂↂↂↂↂↂↂↂↂↂↂↂↂↂↂↂↂↂↂↂↂↂↂↂↂↂↂↂↂ
         (Text based Adventure game)
          
        You were a student in Charlote Arts and Tech at Alexandria, Montana, US , 3 years ago.
        Now you are 13 years old and you somehow got stuck inside the school 📚. this school is massive
        with large corridors and huge spaces. The Cafeteria is covered in debris so you can't get lunch
        (there was a lot of 🍗) but you still can't get out of school so... 
        \nfind a way out and choose the correct options and choose wisely. Who knows you will make it alive
        \nYou are in the inside near the entrance you see three ways. A metalic door that is open, you hear 
        buzzing noises 🐝 and you see sparks ⚡️ in it, another a Hallway that looks dark 🌑 and ominous and has a gentle
        cold breeze 💨, and lastly a wooden door 🚪 that is close shut that you can open it, you can hear music 🎼 in it.""")
    choice_1 = input("\nWhat do choose: Metal Door?, Hallway?, or Wooden Door? ").lower()
    
    if choice_1 == 'metal door':
        electrician_Storage_Room()
    elif choice_1 == 'hallway':
        main_hall()
    elif choice_1 == 'wooden door':
        band_room()
    else:
        print ("Sorry pal, you need to try agian ♼")
        intro_game()
        
def band_room():
    clear_screen()
    print("""
        ♭♮♯♪♩♫♬♭♮♯♪♩♫♬♭♮♯♪♩♫♬♭♮♯♪♩♫♬
                  Band Room
        ♭♮♯♪♩♫♬♭♮♯♪♩♫♬♭♮♯♪♩♫♬♭♮♯♪♩♫♬
        
          You push open the heavy wooden doors. They creak loudly,
          echoing through the empty hall. Inside lies a dusty band room,
          its carpet worn from years of rehearsals. Music stands sit crooked,
          and a few faded sheets of music rest on the floor, 
          their notes barely visible beneath the dust.
          To your right, a smaller door stands slightly open. A tarnished nameplate reads Director’s
          Office. The room beyond looks abandoned — a desk covered in papers,
          a single chair pushed back, and the faint smell of old wood and brass in the air.
          Still, something about the silence feels… unsettled
          \n you see a royal-blue door that maybe leads somewhere, you
          also see a Marimba that still looks good even though the cymbal on it
          has a tint of what seems like kecthup, there is a Double wooden doors that smell
          like oil, and you see flashing lights.""")
    choice_2 = input("\nWhat do choose: Blue Door?, Marimba?, or Double Wooden doors? ").lower()
    
    if choice_2 == 'blue door':
        outside_band_field()
    elif choice_2 == 'double wooden doors':
        arcade()
    elif choice_2 == 'marimba':
        death("You went to the Marimba then suddenly a ghost jumpscare you.\nYou died by screaming to hard ")
    else:
        print ("Sorry pal, you need to try agian ♼")
        band_room()

def electrician_Storage_Room():
    clear_screen()
    print("""
          ⚡️🔋💡🔌🎛️⚡️🔋💡🔌🎛️⚡️🔋💡🔌🎛️⚡️🔋💡🔌🎛️
               Electrical Storage Room
          ⚡️🔋💡🔌🎛️⚡️🔋💡🔌🎛️⚡️🔋💡🔌🎛️⚡️🔋💡🔌🎛️
          
          You push open the metal doors and step into an Electric Storage Room.
          The air hums with power, and wires twist across the walls like restless
          serpents. The dim lights flicker, throwing nervous shadows that dance at
          the edge of your vision.To your left, a door glows with a faint blue light,
          pulsing softly like a heartbeat. In front of you, a yellow exposed wire spits
          sparks, and for some reason, you can’t look away—you almost want to touch it.
          On your right, double doors give off the scent of fresh herbs, oddly comforting
          yet tainted by something else… something metallic, unfamiliar, and alive.""")
    choice_3 = input("\nWhat do choose: Door?, Double Doors?, or Wire? ").lower()
    
    if choice_3 == 'door':
        technician_room()
    elif choice_3 == 'double doors':
        greenhouse()
    elif choice_3 == 'wire':
        death("You touch the wire, the wire sends you shocks of electricty. You died by simply touching the wire")
    else:
        print ("Sorry pal, you need to try agian ♼")
        electrician_Storage_Room()
    
def main_hall():
    clear_screen()
    print("""
        🗄️🗃️🗄️🗃️📔📙📘📗📕📖📚📓📒🗄️🗃️🗄️🗃️📔📙
                 Main Hall
        🗄️🗃️🗄️🗃️📔📙📘📗📕📖📚📓📒🗄️🗃️🗄️🗃️📔📙
          
          you continue down to the hallway. It lead you to the Main Hall,
          is a huge room with many doors, but many of them are closed off or simply locked.
          You see two doors that is unlock but also a hallway that continue down but it look
          darker and more onimous and the breeze is nowhere to be found, on your left there
          is a glass door that has the smell of fresh herbs and something that you don't know
          what it is, on the other side there is an Archway that looks old, probably rotten
          but you see books drop outside.""")
    choice_4 = input("\nWhat do choose: Archway?, Glass Door?, or Hallway? ").lower()
    
    if choice_4 == 'archway':
        libary()
    elif choice_4 == 'glass door':
        greenhouse()
    elif choice_4 == 'hallway':
        death("You continued down the hallway then suddenly it has a dead end with nowhere out. You died with no way out")
    else:
        print ("Sorry pal, you need to try agian ♼")
        main_hall()
        
def outside_band_field():
    clear_screen()
    print("""
        🌿🥁🎺🎷🎻🪘🌿🥁🎺🎷🎻🪘🌿🥁🎺🎷🎻🪘
             Outside Band Field
        🌿🥁🎺🎷🎻🪘🌿🥁🎺🎷🎻🪘🌿🥁🎺🎷🎻🪘
          
          You open the royal-blue door and you see is a huge field that has a parking spot, the grass, trees, 
          and bushes look rotten, and the smell is horrible. The conrete is crack with little life underneath it
          the place in total looks like a mess. There is cars that looks rundown and some of them are even destroyed
          you wised you can just run away, on the distance there is a school from afar but it looks destroyed with no
          life. There is a what it used to be a pond, where there is shaft on the bottom of the pit, then there is a 
          cave that has torches, that looks safe. """)
    choice_5 = input("\nWhat do choose: Hole?, or Cave? ").lower()
    
    if choice_5 == 'hole':
        basement()
    elif choice_5 == 'cave':
        death("You go in to the cave, realizing the lights were an illusion from not drinking water to much, and the rocks fell over at the entrance. You died with no escaped, and thirst")
    else:
        print ("Sorry pal, you need to try agian ♼")
        outside_band_field()
        
def arcade():
    clear_screen()
    print("""
        👾🕹️👾🕹️👾🕹️👾🕹️👾🕹️👾🕹️👾🕹️👾🕹️👾🕹️ 
                  Arcade
        👾🕹️👾🕹️👾🕹️👾🕹️👾🕹️👾🕹️👾🕹️👾🕹️👾🕹️  
          
          Your favorite place in the school — once bright, crowded, and alive. Now,
          it’s silent. The laughter, the music, the ringing of coins… all gone. But the
          memory still lingers, clinging to the air like a ghost.As you step farther in,
          two machines catch your eye. The first sits crooked against the wall, its back
          panel hanging loose, wires spilling out like tangled vines. Behind it, the faint 
          outline of a dark hallway catches your attention — so black it almost swallows 
          the light around it. You can feel a gentle draft coming from that direction, cool
          and steady. The second machine stands upright, its surface cracked and screen 
          flickering dimly. A faint hum rises from within it — rhythmic, pulsing, almost 
          like a heartbeat. Despite its damaged state, you feel drawn to it… like it wants 
          you to touch it.""")
    choice_6 = input("\nWhat do choose: Rundown?, or Loosen? ").lower()
    
    if choice_6 == 'loose' or 'loosen':
        safe_room()
    elif choice_6 == 'rundown':
        death("You touch the rundown machine, suddenly a force is pulling you inside the, with no way no. You are part of the game forever")
    else:
        print ("Sorry pal, you need to try agian ♼")
        arcade()
        
def libary():
    clear_screen()
    print("""
        📖📒📚📖📒📚📖📒📚📖📒📚📖📒📚📖📒📚
                   Libary
        📖📒📚📖📒📚📖📒📚📖📒📚📖📒📚📖📒📚  
          
          you went into a Libary the smell of old ink and paper stuck with your nose,
          the place is huge probably bigger than the other room, the center looks abandon
          with the reminiscence of the past. The books of each genre is still there but one 
          book looks odd a History Book in a fantasy genre, but there is a bookself that has
          a medium gap and that you are able to push it with all your strength.""")
    choice_7 = input("\nWhat do choose: Pull a book (Pull)?, or Pushes the Bookself (Push)? ").lower()
    
    if choice_7 == 'push':
        arcade()
    elif choice_7 == 'pull':
        Command_room()
    else:
        print ("Sorry pal, you need to try agian ♼")
        libary()

def greenhouse():
    clear_screen()
    print("""
        🌲🌻🌷🌺🌸🌹🌴🌿🌳🍄🪷🪻🎍🌾🌵
                Greenhouse
        🌲🌻🌷🌺🌸🌹🌴🌿🌳🍄🪷🪻🎍🌾🌵  
          
          You entered the greenhouse, the greenhouse is huge with a lot of plants 
          that are still alive even with no maintance there is a lot of trees ranging
          from palm to oak, there is plants that can vary in any way. Something is off
          though, you see a black flower that its pollen is gone. the leafs on it are 
          spiky, bewildered and rotten. You also see a Jungle tree that has a lot a cacaos
          but behind it there is a vent that is loose. There is a pasture of long grass
          that on the other side is a metal door that looks like a steampunk style""")
    choice_8 = input("\nWhat do choose: Climbed?, 'Continue' walking? , or Touch the plant? ").lower()
    
    if choice_8 == 'climbed':
        passage_way()
    elif choice_8 == 'continue':
        Command_room()
    elif choice_8 == 'touch the plant':
        cabin()
    else:
        print ("Sorry pal, you need to try agian ♼")
        greenhouse()

def basement():
    clear_screen()
    print("""
        🏠🪦🏠🪦🏠🪦🏠🪦🏠🪦🏠🪦🏠🪦🏠🪦🏠🪦
                    Basement
        🏠🪦🏠🪦🏠🪦🏠🪦🏠🪦🏠🪦🏠🪦🏠🪦🏠🪦  
          You went in the hole. You are sliding down the
          tunnel leading somewhere. After 30 minutes later
          you see a room and your legs are free for once 
          the room is full of stuff, with a bunch of off
          prop stuff and useless suff and sports things. 
          there is two ways one is a hallway on the right.
          it is eerie and mysterious with the lights broken
          and fully burned. on the other side is a room that
          is comfy and safe with a king size bed and a TV that
          is usable.""")
    choice_9 = input("\nWhat do choose: Right?, or Stay? ").lower()
    
    if choice_9 == 'right':
        safe_room()
    elif choice_9 == 'stay':
        death("you stayed in the room for a long time. You fell asleep and now there is no way you can wake up. You die while sleeping somehow")
    else:
        print ("Sorry pal, you need to try agian ♼")
        basement()

def technician_room():
    clear_screen()
    print("""
        💿💻🖥️⌨️🖱️🖲️💾💿💻🖥️⌨️🖱️🖲️💾💿💻  
              Technician Room
        💿💻🖥️⌨️🖱️🖲️💾💿💻🖥️⌨️🖱️🖲️💾💿💻  
          
          You open the door that led you to a bunch of computers.
          The logo that says 'TECHNICIAN ROOM' and you see a lot of 
          wires that thankfully weren't exposed. You see many
          computers that are down or destroyed, even one of the 
          computers got screen cracked by a brick. You see a chair
          that looks comfy and secured, and on the otherside there
          is a functional computer that has all the files. """)
    choice_10 = input("\nWhat do choose: computer?, or chair? ").lower()
    
    if choice_10 == 'chair':
        cabin()
    elif choice_10 == 'computer':
        death("You get close to the computer and you look at the files with care. You died while reading")
    else:
        print ("Sorry pal, you need to try agian ♼")
        technician_room()

def cabin():
    clear_screen()
    print("""
        🛖🏠🪵🛖🏠🪵🛖🏠🪵🛖🏠🪵🛖🏠🪵🛖🏠🪵
                     Cabin
        🛖🏠🪵🛖🏠🪵🛖🏠🪵🛖🏠🪵🛖🏠🪵🛖🏠🪵 
          
          You wake up, your head pounding. Something must have happened — but what?
          The room around you is completely unfamiliar. The walls are paneled with dark
          oak wood, and the air smells faintly of smoke and spilled beer. A few gambling
          machines flicker in the corner, their lights dim and buzzing.One window is shattered,
          letting in a crisp autumn breeze. Outside, red and gold leaves swirl through the air.
          You notice people scattered around the room, talking quietly to each other — strangers,
          every one of them. You have no idea who they are… or where you are.""")
    choice_11 = input("\nWhat do choose: talk?, or no? ").lower()
    
    if choice_11 == 'no':
        survived()
    elif choice_11 == 'talk':
        win("You talk to the people, and they told you a way to go out of this place, and they build you a teleporter. You escaped")
    else:
        print ("Sorry pal, you need to try agian ♼")
        cabin()

def Command_room():
    clear_screen()
    print("""
        📞📡🖥️🕹️🎚️📞📡🖥️🕹️🎚️📞📡🖥️🕹️🎚️📞📡🖥️🕹️🎚️📞📡
                     Command Room 
        📞📡🖥️🕹️🎚️📞📡🖥️🕹️🎚️📞📡🖥️🕹️🎚️📞📡🖥️🕹️🎚️📞📡  
          
          You went in a room that has a lot of navigation things.
          you see many electronics not touch. Even there is a unused 
          portal leading to earth. there are many buttons that has
          tags one of them is audio, probalbly for speakers, another
          one is for testing, but you see a red button with no label
          but you also see a wheel on the wall that has a used in something,
          and right next to it a hallway that lead you to something.""")
    choice_12 = input("\nWhat do choose: button?, hallway?, or wheel? ").lower()
    
    if choice_12 == 'button':
        passage_way()
    elif choice_12 == 'hallway':
        safe_room()
    elif choice_12 == 'wheel':
        break_room()
    else:
        print ("Sorry pal, you need to try agian ♼")
        Command_room()
 
def safe_room():
    clear_screen()
    print("""
        🏠🔐🛡️💵🏠🔐🛡️💵🏠🔐🛡️💵🏠🔐
                Safe Room
        🏠🔐🛡️💵🏠🔐🛡️💵🏠🔐🛡️💵🏠🔐  
          
          You enter one the most safest place in all school. This 
          place has full of secrets. Now it is just a room with a cameras
          broken. walls collasped, and money burn. The place is full of
          ruins. with corspes there killed in someway. There is a wall
          that has a sledgehammer near it, the wall is weak, and loose.
          There is a hallway that has a lot of debris, but still useable.
          Thenn there is a spot that is clean. You seen yourself pretty
          tired.""")
    choice_13 = input("\nWhat do choose: break?, left?, or stay? ").lower()
    
    if choice_13 == 'break':
        break_room()
    elif choice_13 == 'left':
        Command_room()
    elif choice_13 == 'stay':
        death("You stayed in the room befored it collasped. You died by rocks falling on to you")
    else:
        print ("Sorry pal, you need to try agian ♼")
        safe_room() 

def passage_way():
    clear_screen()
    print("""
        🌌📏🪨🧨🌌📏🪨🧨🌌📏🪨🧨🌌📏🪨🧨🌌📏🪨🧨
                   Passage Way
        🌌📏🪨🧨🌌📏🪨🧨🌌📏🪨🧨🌌📏🪨🧨🌌📏🪨🧨 
          
          You step into a shadowy corridor. The air thickens as
          the walls close in, and the sound of your footsteps fades
          into the stillness.Ahead, the passage splits into two.To 
          your left, a cool breeze carries the scent of wet stone 
          and open air. It feels calm — almost inviting.To your 
          right, a wave of warm air flows past your face, humming 
          faintly with some hidden energy. The light there flickers 
          like firelight.""")
    choice_14 = input("\nWhat do choose: left?, or right? ").lower()
    
    if choice_14 == 'left':
        win("You walked towards the cool breeze, the breeze grows brighter and brighter each moment. soon you see the outside for once in a while your free. you escaped")
    elif choice_14 == 'right':
        death("You go to the left as the warm gets warmer,for a brief moment, you hear what sounds like a sigh — not yours, but the passage itself — before everything fades into silence. You died by the song 'fire'")
    else:
        print ("Sorry pal, you need to try agian ♼")
        passage_way()

def break_room():
    clear_screen()
    print("""
        💔💎🥌🪦⚒️🛠️💔💎🥌🪦⚒️🛠️💔💎🥌🪦⚒️🛠️
                Break Room
          
          
          You step into a cluttered room filled with scattered furniture
          , boxes, and old supplies. Everything looks hastily fortified — 
          tables pushed against walls, shelves toppled over, and metal sheets
          bolted across the windows. Whoever was here last must have tried to
          make this place safe. In front of you, a large hole tears through the 
          floor and wall, filled with chunks of concrete and splintered wood.
          Beyond it, you can see faint daylight — it looks like the debris leads 
          outside. Above the doorway, a faded sign hangs crooked. The text reads 
          “BREAK ROOM”, though the lower half of the word room has been ripped 
          away, leaving jagged edges and exposed metal beneath it. The air smells 
          of dust and rust. This place might have been a refuge once… or maybe 
          something worse. you can skipped happly or run but better choose quickly
          before it tumbles off""")
    choice_15 = input("\nWhat do choose: skipping?, or run? ").lower()
    
    if choice_15 == 'run':
        win("You took a run, as the debris falling down. You see a spot light that leads you to the outside. You made it, your free")
    elif choice_15 == 'skipping' or "skip": 
        death("You smile to yourself. Maybe it’s the relief, or maybe it’s just the absurdity of it all,\nbut you decide to skip your way toward the exit and then you trip. You died because of tripping")
    else:
        print ("Sorry pal, you need to try agian ♼")
        break_room()

def survived():
    clear_screen()
    print("You survived in the cabin for now... killers will seek in a forever death...")
    clock(5)
    print("""
               🏳️🔳🏳️🔳🏳️🔳🏳️🔳🏳️🔳🏳️🔳🏳️🔳🏳️🔳🏳️🔳
                        YOU SURVIVED    
               🏳️🔳🏳️🔳🏳️🔳🏳️🔳🏳️🔳🏳️🔳🏳️🔳🏳️🔳🏳️🔳""")
    clock(4)
    try_agian()
 
def win(reason):
    clear_screen()
    print (reason)
    clock(5)
    print("""
             🎉🥳🎊🎁🎈🎉🥳🎊🎁🎈🎉🥳🎊🎁🎈
                     YOU WIN 
             🎉🥳🎊🎁🎈🎉🥳🎊🎁🎈🎉🥳🎊🎁🎈""")
    clock(3.5)
    try_agian()
 
def death(reason):
    clear_screen()
    print("""
             ☠️☠️☠️☠️☠️☠️☠️☠️☠️☠️☠️☠️☠️☠️☠️☠️☠️☠️☠️☠️☠️☠️☠️
                     YOU DIED
             🪦🪦🪦🪦🪦🪦🪦🪦🪦🪦🪦🪦🪦🪦🪦🪦🪦🪦🪦🪦🪦🪦🪦""")
    clock(3.5)
    print(reason)
    clock(5)
    try_agian()
 
def try_agian():
    clear_screen()
    option = input("Do you want to try agian? (yes/no): ")
    if option == "yes" or option == "Yes":
        intro_game()
    elif option == "no" or option == "No":
        print("Well... thank you for playing this. See you at the next time")
    else:
        print("Try agian...")
        try_agian()
        
intro_game()