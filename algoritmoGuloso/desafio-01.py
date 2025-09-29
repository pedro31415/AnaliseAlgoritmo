
def smallChange(setCoin, change):
    setCoin.sort(reverse = True)
    result = []
    count = 0 
    for coin in setCoin:
        while change >= coin:
            change -= coin
            result.append(coin)

    return result

if __name__ == "__main__": 
    setCoin = [1,5,10,25,50,100]
    change = 7

    result = smallChange(setCoin, change)
    print(len(result))
