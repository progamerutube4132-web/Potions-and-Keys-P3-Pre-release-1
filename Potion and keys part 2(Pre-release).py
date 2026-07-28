import Potionsandkeyspart2loop as PK
import random

weapons = ["Common weapon", "Uncommon weapon", "Epic weapon", "Mythical weapon", "Legendary weapon" ]


inventory = []
current_room = 'Hall'
rooms = {
    'Bathroom': {
        'east': 'Living Room',
        'item': 'Poop Monster'
    },
    'Garage': {
        'south': 'Living Room',
        'item': 'Matches',
        'west': 'Weapon Room'
    },
    'Living Room': {
        'south': 'Dining Room',
        'west': 'Bathroom',
        'north': 'Garage',
        'item': 'toilet cleaner'
    },
    'Campsite': {
        'west': 'Forest',
        'item': 'Ice tickler'
    },
    'Forest': {
        'north': 'Garden',
        'east': 'Campsite',
        'item': 'Firewood'
    },
    'Hall': {
        'south': 'Kitchen',
        'east': 'Dining Room',
        'item': 'key'
    },
    'Kitchen': {
        'north': 'Hall',
        'item': 'monster'
    },
    'Dining Room': {
        'west': 'Hall',
        'north': 'Living Room',
        'south': 'Garden',
        'east': 'Grand Doors',
        'item': 'potion'
    },
    'Garden': {
        'north': 'Dining Room',
        'item': 'chainsaw',
        'south': 'Forest',
    },
    'Weapon Room': {
        'east': 'Garage',
    },
    'Grand Doors': {
        'west': 'Dining Room',
        'item': 'Owner'
    },
}

def Drops():
    if random.randint(0, 100) > 50 :
        inventory.append('potion')
    elif random.randint(0, 100) < 50 :
        inventory.append('key')
    elif random.randint(0, 100) == 50 :
        inventory.append('key')
        inventory.append('potion')


def Stats2():
    PK.map()
    PK.Stats()
    print('---------------------------')
    print(f'You are in the {current_room}')
    print(f'Inventory: {inventory}')
    if "item" in rooms[current_room] and rooms[current_room]["item"]:
        print(f'You see a {rooms[current_room]["item"]}')


while True:
    Stats2()
    move = input(">>>").lower().split(' ', 1)

    if not move or move[0] == '':
        continue
    #Moving Handeling
    if move[0] == 'go':
        if len(move) > 1 and move[1] in rooms[current_room]:
            current_room = rooms[current_room][move[1]]
        else:
            print("You can't go that way!")

    #Item Get Handleing
    elif move[0] == 'get':
        if len(move) > 1 and "item" in rooms[current_room] and move[1] == rooms[current_room]['item']:
            inventory.append(move[1])
            print(f'You got the {move[1]}!')
            rooms[current_room]['item'] = ''
        else:
            print(f"You don't see a {move[1] if len(move) > 1 else 'item'} here!")


    else:
        print("Invalid command. Use 'go' or 'get'.")
    # Weapon Vaulting
    if current_room == 'Weapon Room' and 'key' in inventory and 'potion' in inventory:
        a = random.randint(0, 4)
        print(f'You Got a {weapons[a]} weapon!')
        inventory.append(weapons[a])
        continue

    #Monster Defeating (kitchen)
    if 'item' in rooms[current_room] and rooms[current_room]['item'] == 'monster':
        if 'Common weapon' in inventory or 'Uncommon weapon' in inventory or 'Epic weapon' in inventory or 'Mythical weapon' in inventory or 'Legendary weapon' in inventory:
            if 'Common weapon' in inventory:
                if random.random() < 0.20:
                    print('You have brutally defeated the monster with a chainsaw!')
                    rooms[current_room]['item'] = ''
                    Drops()
            elif 'Uncommon weapon' in inventory:
                if random.random() < 0.30:
                    print('You have brutally defeated the monster with a chainsaw!')
                    rooms[current_room]['item'] = ''
                    Drops()
            elif 'Epic weapon' in inventory:
                if random.random() < 0.40:
                    print('You have brutally defeated the monster with a chainsaw!')
                    rooms[current_room]['item'] = ''
                    Drops()
            elif 'Mythical weapon' in inventory:
                if random.random() < 0.50:
                    print('You have brutally defeated the monster with a chainsaw!')
                    rooms[current_room]['item'] = ''
                    Drops()
            elif 'Legendary weapon' in inventory:
                if random.random() < 0.70:
                    print('You have brutally defeated the monster with a chainsaw!')
                    rooms[current_room]['item'] = ''
                    Drops()

        else:
            print('You have been eaten by a Monster! Game Over.')
            break

    #Monster Defeating(Bathroom)
    if 'item' in rooms[current_room] and rooms[current_room]['item'] == 'Poop Monster':
        if 'Common weapon' in inventory or 'Uncommon weapon' in inventory or 'Epic weapon' in inventory or 'Mythical weapon' in inventory or 'Legendary weapon' in inventory:
            if 'Common weapon' in inventory:
                if random.random() < 0.20:
                    print('You Cleaned the bathroom so much that that the poop monster flushed itself down the Toilet! You win!')
                    rooms[current_room]['item'] = ''
                    Drops()
            elif 'Uncommon weapon' in inventory:
                if random.random() < 0.30:
                    print('You Cleaned the bathroom so much that that the poop monster flushed itself down the Toilet! You win!')
                    rooms[current_room]['item'] = ''
                    Drops()
            elif 'Epic weapon' in inventory:
                if random.random() < 0.40:
                    print('You Cleaned the bathroom so much that that the poop monster flushed itself down the Toilet! You win!')
                    rooms[current_room]['item'] = ''
                    Drops()
            elif 'Mythical weapon' in inventory:
                if random.random() < 0.50:
                    print('You Cleaned the bathroom so much that that the poop monster flushed itself down the Toilet! You win!')
                    rooms[current_room]['item'] = ''
                    Drops()
            elif 'Legendary weapon' in inventory:
                if random.random() < 0.70:
                    print('You Cleaned the bathroom so much that that the poop monster flushed itself down the Toilet! You win!')
                    rooms[current_room]['item'] = ''
                    Drops()

        else:
            print('The Poop Monster Flushed You Down The Toilet! Game Over.')
            break

    #Monster Deafeating (Campsite)

    if 'item' in rooms[current_room] and rooms[current_room]['item'] == 'Ice Tickler':
        if 'Common weapon' in inventory or 'Uncommon weapon' in inventory or 'Epic weapon' in inventory or 'Mythical weapon' in inventory or 'Legendary weapon' in inventory:
            if 'Common weapon' in inventory:
                if random.random() < 0.20:
                    print(
                        'You melted the Ice Tickler!')
                    rooms[current_room]['item'] = ''
                    Drops()
            elif 'Uncommon weapon' in inventory:
                if random.random() < 0.30:
                    print(
                        'You melted the Ice Tickler!')
                    rooms[current_room]['item'] = ''
                    Drops()
            elif 'Epic weapon' in inventory:
                if random.random() < 0.40:
                    print(
                        'You melted the Ice Tickler!')
                    rooms[current_room]['item'] = ''
                    Drops()
            elif 'Mythical weapon' in inventory:
                if random.random() < 0.50:
                    print(
                        'You melted the Ice Tickler!')
                    rooms[current_room]['item'] = ''
                    Drops()
            elif 'Legendary weapon' in inventory:
                if random.random() < 0.70:
                    print(
                        'You melted the Ice Tickler!')
                    rooms[current_room]['item'] = ' '
                    Drops()

        else:
            print('The Poop Monster Flushed You Down The Toilet! Game Over.')
            break

    if rooms[current_room]['item'] == 'Owner':
        if 'Legendary weapon' in inventory:
            if random.random() < 0.50:
                print("Congrats, You Win and Get to Live in the Mansion!")

            else:
                print("The Owner Kicked You Out, You Lose")













