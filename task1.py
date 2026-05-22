COINS = [50, 25, 10, 5, 2, 1]


def find_coins_greedy(amount: int) -> dict[int, int]:
    """Жадібний алгоритм: на кожному кроці беремо найбільшу можливу монету."""
    result: dict[int, int] = {}
    remaining = amount

    for coin in COINS:
        if remaining == 0:
            break
        count = remaining // coin
        if count:
            result[coin] = count
            remaining -= coin * count

    return result


def find_min_coins(amount: int) -> dict[int, int]:
    """Динамічне програмування: мінімальна кількість монет для заданої суми."""
    if amount == 0:
        return {}

    dp = [amount + 1] * (amount + 1)
    dp[0] = 0
    last_coin = [0] * (amount + 1)

    for current in range(1, amount + 1):
        for coin in COINS:
            if coin <= current and dp[current - coin] + 1 < dp[current]:
                dp[current] = dp[current - coin] + 1
                last_coin[current] = coin

    result: dict[int, int] = {}
    remaining = amount
    while remaining > 0:
        coin = last_coin[remaining]
        result[coin] = result.get(coin, 0) + 1
        remaining -= coin

    return dict(sorted(result.items()))


if __name__ == "__main__":
    test_amount = 113
    print(f"Amount: {test_amount}")
    print(f"Greedy: {find_coins_greedy(test_amount)}")
    print(f"DP:     {find_min_coins(test_amount)}")
