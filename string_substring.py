string = "hello my baby, hello my honey, hello my ragtime gal"
substring = "hello"

def count_substring(string, substring):
    string_index = 0
    found = ""
    while True:
        try:
            for i in range(0, len(substring)):
                if i == 0 and substring[i] == string[string_index] and substring[i+1] == string[string_index+1]:
                    # print(substring[i], string[string_index])
                    found = found + substring[i]
                    string_index += 1
                elif substring[i] == string[string_index] and substring[i-1] == string[string_index-1]:
                    # print(substring[i], string[string_index])
                    found = found + substring[i]
                    string_index += 1
            string_index += 1
        except:
            break
    substring_count = int(len(found)/len(substring))
    return substring_count

print(count_substring(string, substring))

# When it gets to the end of the substring, I need it to increment found_count by 1 and clear "found", then start again.

# count = 0
# x = ""

# i = 0
# while True:
#     if x != "hello":
#         x = x + string[i]
#         i += 1
#     else:
#         count += 1
#         break

# print(x, count)