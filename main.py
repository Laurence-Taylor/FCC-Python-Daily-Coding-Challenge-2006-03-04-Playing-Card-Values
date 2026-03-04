def card_values(cards):
    # declare a dictionary of key values pair
    card_dictionary = {'A':1, '2':2, '3':3, '4':4, '5':5, '6':6, '7':7, '8':8, '9':9, '10':10, 'J':10, 'Q':10, 'K':10}
    # return the respective array
    return [card_dictionary[item[:len(item)-1]] for item in cards ]

if __name__ == '__main__':
    print(card_values(["3H", "4D", "5S"]))
    print('-------')
    print(card_values(["AS", "10S", "10H", "6D", "7D"]))
    print('-------')
    print(card_values(["8D", "QS", "2H", "JC", "9C"]))
    print('-------')
    print(card_values(["AS", "KS"]))
    print('-------')
    print(card_values(["10H", "JH", "QH", "KH", "AH"]))