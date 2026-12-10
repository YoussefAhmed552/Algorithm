import heapq


def merge_grade_sheets(sizes):
    heap = list(sizes)
    heapq.heapify(heap)
    total_cost = 0
    steps = []

    while len(heap) > 1:
        first = heapq.heappop(heap)
        second = heapq.heappop(heap)
        merged_size = first + second
        total_cost += merged_size
        heapq.heappush(heap, merged_size)
        steps.append((first, second, merged_size, total_cost))

    return total_cost, steps


if __name__ == "__main__":
    sheet_sizes = [4, 6, 9, 2, 3]
    cost, merge_steps = merge_grade_sheets(sheet_sizes)

    for idx, (a, b, merged, current_cost) in enumerate(merge_steps, start=1):
        print(f"Step {idx}: {a} + {b} = {merged} | Running cost = {current_cost}")

    print(f"Minimum total copying cost: {cost}")
