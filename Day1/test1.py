





def get_frequency(file_path: str=None) -> list[int]:
    counts = {} # Stored as {id : frequency}
    length = 0
    # with open("Day1/testInput.txt", "r", encoding="utf-8") as file:
    # with open("Day1/Input.txt", "r", encoding="utf-8") as file:
    with open(file_path, "r", encoding="utf-8") as file:

        for line in file:
            id = int(line.strip())
            if id in counts:
                counts[id] += 1
            else:
                counts[id] = 1
            length += 1


        buckets = []
        for i in range(length + 1):
            buckets.append([])

        for num in counts:
            buckets[counts[num]].append(num)
        file.close()
        return buckets
        # print(buckets)
        # frequent = []
        # for i in range(len(buckets) - 1, -1, -1):
        #     if buckets[i]:
        #         for j in range(len(buckets[i])):
        #             frequent.append(buckets[i][j])
        #             if len(frequent) == 3:
        #                 break
        #     if len(frequent) == 3:
        #         break
        # print(frequent)
        # ans = 1
        # for num in frequent:
        #     ans *= num
        # print(ans)




def main():
    # bucket_test = get_frequency("Day1/testInput.txt")

    bucket_actual = get_frequency("Day1/Input.txt") # USED IN PART 1 AND 2
    frequent = []
    for i in range(len(bucket_actual) - 1, -1, -1):
        if bucket_actual[i]:
            for j in range(len(bucket_actual[i])):
                frequent.append(bucket_actual[i][j])
                if len(frequent) == 3:
                    break
        if len(frequent) == 3:
            break
    print(frequent)
    ans = 1
    for num in frequent:
        ans *= num
    print(f"combining 3 most frequent for part 1: {ans}")


    frequent = []
    for i in range(len(bucket_actual)):
        if bucket_actual[i]:
            for j in range(len(bucket_actual[i])):
                frequent.append(bucket_actual[i][j])
                if len(frequent) == 3:
                    break
        if len(frequent) == 3:
            break

    # print(frequent)
    ans = 1
    for num in frequent:
        ans *= num
    print(f"combining 3 least frequent for part 2: {ans}")


    # counts = {} # Stored as {id : frequency}
    # length = 0
    # # with open("Day1/testInput.txt", "r", encoding="utf-8") as file:
    # with open("Day1/Input.txt", "r", encoding="utf-8") as file:

    #     for line in file:
    #         id = int(line.strip())
    #         if id in counts:
    #             counts[id] += 1
    #         else:
    #             counts[id] = 1
    #         length += 1


    #     buckets = []
    #     for i in range(length + 1):
    #         buckets.append([])

    #     for num in counts:
    #         buckets[counts[num]].append(num)

    #     # print(buckets)
    #     frequent = []
    #     for i in range(len(buckets) - 1, -1, -1):
    #         if buckets[i]:
    #             for j in range(len(buckets[i])):
    #                 frequent.append(buckets[i][j])
    #                 if len(frequent) == 3:
    #                     break
    #         if len(frequent) == 3:
    #             break
    #     print(frequent)
    #     ans = 1
    #     for num in frequent:
    #         ans *= num
    #     print(ans)



        



        
        # file.close()
    # print(counts)

if __name__ == "__main__":
    main()