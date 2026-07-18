#Allan Casanova
#This was really fun to make

#To Do:
#
#Move between rooms
#Destroying items and adding to the list
#Dark King win or lose function and flavor text
#error handling

def show_instructions():
    print("Light Vs. Dark")
    print("As a Soldier of Light, you must destroy 6 artifacts that give the Dark King power to weaken him "
          "and then face him in the Throne Room.")
    print("Move commands: go North, go East, go West, go South")
    print("Destroy Items: destroy item_name.")
    print(".\n.\n.")

def show_status(currentRoom, artDestroyed, item):
    print("You are in the: " + currentRoom)
    print("Artifacts destroyed:", artDestroyed)
    #validates the item in the room and not yet destroyed
    if (item != '' and item not in artDestroyed):
        print("You see a", item + ".")
    print("---------------------")
    print("Enter your next move: ")


show_instructions()


def main():
    currentRoom = 'Castle Entrance'
    artDestroyed = []
    item = 'item'
    while (currentRoom != 'Throne Room'):

        rooms = {"Castle Entrance": {"East": "Armory", "North": "Grand Hall", "item": ""},
            "Armory": {"West": "Castle Entrance", "item": "Helm"},
            "Grand Hall": {"North": "Treasury", "East": "Library", "South": "Castle Entrance", "West": "Courtyard", "item": "Cloak"},
            "Courtyard": {"East": "Grand Hall", "item": "Necklace"},
            "Treasury": {"South": "Grand Hall", "East": "Bedroom", "item": "Gem"},
            "Bedroom": {"West": "Treasury", "item": "Ring"},
            "Library": {"West": "Grand Hall", "North": "Throne Room", "item": "Journal"},
            "Throne Room": {"South": "Library", "item": ""}
    }

        show_status(currentRoom, artDestroyed, rooms[currentRoom][item])
        move = input()
        command = move.split()

        #validates the correctly entered command plus correct direction based on the current room.
        if (command[0] == 'go'):
            if currentRoom == 'Castle Entrance':
                if (command[1] == 'North' or command[1] == 'East'):
                    currentRoom = rooms[currentRoom][command[1]]
                    continue
                else:
                    print('Can\'t go that direction!')
                    continue
            if currentRoom == 'Armory':
                if (command[1] == 'West'):
                    currentRoom = rooms[currentRoom][command[1]]
                    continue
                else:
                    print('Can\'t go that direction!')
                    continue
            if currentRoom == 'Grand Hall':
                if (command[1] == 'North' or command[1] == 'West' or command[1] == 'East' or command[1] == 'South'):
                    currentRoom = rooms[currentRoom][command[1]]
                    continue
                else:
                    print('Can\'t go that direction!')
                    continue
            if currentRoom == 'Courtyard':
                if (command[1] == 'East'):
                    currentRoom = rooms[currentRoom][command[1]]
                    continue
                else:
                    print('Can\'t go that direction!')
                    continue
            if currentRoom == 'Treasury':
                if (command[1] == 'East' or command[1] == 'South'):
                    currentRoom = rooms[currentRoom][command[1]]
                    continue
                else:
                    print('Can\'t go that direction!' )
                    continue
            if currentRoom == 'Bedroom':
                if (command[1] == 'West'):
                    currentRoom = rooms[currentRoom][command[1]]
                    continue
                else:
                    print('Can\'t go that direction!')
                    continue
            if currentRoom == 'Library':
                if (command[1] == 'North' or command[1] == 'West'):
                    currentRoom = rooms[currentRoom][command[1]]
                    continue
                else:
                    print('Can\'t go that direction!')
                    continue

        if (command[0] == 'destroy'):
            if (command[1] == rooms[currentRoom][item]):
                print('You destroyed the', rooms[currentRoom][item] + "!")
                artDestroyed.append(rooms[currentRoom][item])

            else:
                print("Can\'t destroy item.")
        else:
            print('Invalid command!')

    print("You face the Dark King.")
    print(".\n.\n.\n.")
    artifacts = len(artDestroyed)

#checks the number of items in the artifacts destroyed list to see if you weakened the King enough.
    if (artifacts < 2):
        print("You were no match for the Dark King and consumed in eternal night.")
    elif (artifacts < 5 and artifacts > 2):
        print("You were overwhelmed by the Dark King's power and were forced to join him in his evil reign.")
    elif (artifacts == 5):
        print("You put up a good fight but the Dark King was just barely stronger and you were forced to retreat.")
    elif (artifacts == 6):
        print("You slay the Dark King and peace is brought back to the land. The light has won.")

    print("Thanks for playing!")

main()
