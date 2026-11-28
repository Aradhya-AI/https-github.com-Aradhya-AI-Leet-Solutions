class Solution:
    def maximumSaleItems(self, items: List[List[int]], budget: int) -> int:
        n = len(items)
        max_factor = max(f for f, p in items)

        freq = [0] * (max_factor + 1)

        for f, p in items:
            freq[f] += 1

        gain = [0] * (max_factor + 1)

        for f in range(1, max_factor + 1):
            total = 0
            for j in range(f, max_factor + 1, f):
                total += freq[j]
            gain[f] = total - 1

        min_price = min(p for f, p in items)
        items.sort(key=lambda x: x[1])

        ans = 0

        for f, price in items:
            if price >= 2 * min_price:
                break

            count = min(gain[f], budget // price)

            ans += 2 * count
            budget -= count * price

        ans += budget // min_price

        return ans