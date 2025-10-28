def bidding():
    bids = {}

    bidding_active = True
    while bidding_active:
        name = input("Enter your name: ")
        bids[name] = int(input("Enter your bid price: "))

        choice = input("Do you want to add another bid? Type 'yes' or 'no': ").lower()
        if choice == "no":
            bidding_active = False
        print("\n" * 20)

    
    highest_bidder = max(bids, key=bids.get)
    print(f"The winner is {highest_bidder} with a bid of ${bids[highest_bidder]}")
    
bidding()