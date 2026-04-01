from random import shuffle

def generate_multiple_decks(number_of_decks):
    decks = []
    for i in range(number_of_decks):
        for j in range(len(deck)):
            decks.append(deck[j])
    return decks

def shuffle_decks(decks):
    shuffled_deck = []
    for x in range(len(decks)):
        shuffle(decks)
        shuffled_deck.append(decks[x])
    return shuffled_deck

def deal_card(playing_deck, spent_deck, index):
    card = playing_deck[index]
    [card_value] = card.values()
    print(card)
    index += 1
    spent_deck.append(playing_deck[index])
    playing_deck.pop(index)
    return  card_value

def calculate_hand_value(value1, value2):
    hand =+ value1 + value2
    return hand

def game(dealing_deck, counter=0):
    spent_deck = []
    player_hand = []
    dealer_hand = []

    player_card1 = deal_card(dealing_deck, spent_deck, counter)
    counter += 1
    player_hand.append(player_card1)

    dealer_card1 = deal_card(dealing_deck, spent_deck, counter)
    counter += 1
    dealer_hand.append(dealer_card1)

    player_card2 = deal_card(dealing_deck, spent_deck, counter)
    counter += 1
    player_hand.append(player_card2)

    dealer_card2 = deal_card(dealing_deck, spent_deck, counter)
    counter += 1
    dealer_hand.append(dealer_card2)

    player_hand_value = calculate_hand_value(player_card1, player_card2)
    dealer_hand_value = calculate_hand_value(dealer_card1, dealer_card2)

    print(f"Player Hand:",player_hand, "Value:",player_hand_value)
    print(f"Dealer Hand:",dealer_hand, "Value:",dealer_hand_value)

    print(f"Spent cards:", len(spent_deck))
    print(f"Remaining cards:", len(dealing_deck))
    return

#Main Program
deck = [{"AceSpades": 1}, {"AceClubs": 1}, {"AceHearts": 1}, {"AceDiamonds": 1},
        {"TwoSpades": 2}, {"TwoClubs": 2}, {"TwoHearts": 2}, {"TwoDiamonds": 2},
        {"ThreeSpades": 3}, {"ThreeClubs": 3}, {"ThreeHearts": 3}, {"ThreeDiamonds": 3},
        {"FourSpades": 4}, {"FourClubs": 4}, {"FourHearts": 4}, {"FourDiamonds": 4},
        {"FiveSpades": 5}, {"FiveClubs": 5}, {"FiveHearts": 5}, {"FiveDiamonds": 5},
        {"SixSpades": 6}, {"SixClubs": 6}, {"SixHearts": 6}, {"SixDiamonds": 6},
        {"SevenSpades": 7}, {"SevenClubs": 7}, {"SevenHearts": 7}, {"SevenDiamonds": 7},
        {"EightSpades": 8}, {"EightClubs": 8}, {"EightHearts": 8}, {"EightDiamonds": 8},
        {"NineSpades": 9}, {"NineClubs": 9}, {"NineHearts": 9}, {"NineDiamonds": 9},
        {"TenSpades": 1010}, {"TenClubs": 10}, {"TenHearts": 10}, {"TenDiamonds": 10},
        {"JackSpades": 10}, {"JackClubs": 10}, {"JackHearts": 10}, {"JackDiamonds": 10},
        {"QueenSpades": 10}, {"QueenClubs": 10}, {"QueenHearts": 10}, {"QueenDiamonds": 10},
        {"KingSpades": 10}, {"KingClubs": 10}, {"KingHearts": 10}, {"KingDiamonds": 10},
        ]

shuffled_decks = shuffle_decks(generate_multiple_decks(8))

print("Deck Size:", len(shuffled_decks))
print(game(shuffled_decks))
