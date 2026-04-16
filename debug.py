def clean_database(record_ids):
# Requirement: Remove all odd numbers from the list
    # for record_id in record_ids:
    #     if record_id % 2 != 0:
    #         record_ids.remove(record_id)
    # return record_ids #creating a new list 
    #method 1
    cleaned = [record_id for record_id in record_ids if record_id %2 == 0]
    return cleaned 
# Test Case
data = [1, 3, 4, 6, 7, 9, 10]
cleaned = clean_database(data)
print(f"Final List: {cleaned}")
# EXPECTED: [4, 6, 10]
# ACTUAL: [3, 4, 6, 9, 10]
 
 
# method 2
def clean_database_reverse(record_ids):
    for i in range(len(record_ids)- 1, -1, -1):
        if record_ids[i] % 2 != 0:
            record_ids.pop(i)
    return record_ids        



    data = [1, 3, 4, 6, 7, 9, 10]
cleaned = clean_database(data)
print(f"Final List: {cleaned}")

