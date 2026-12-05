examples = [
    "rgbrgbrgbr",
    "?rv",
    "o??v???y",
    "??bg?v??",
    "??b?????",
    "???"
]

with open("input.txt", "r") as fil:
    barcodes = [br.rstrip() for br in fil.readlines()]

# unique characters are always
# r,o,y,g,b,v,
# wildcard ?


# Santi notes:
# Given an array of elements that repeats
# in a loop.

# Length of the array: k
# Repeats time: N (if repeats once, n = 0)
# Position of any element in teh repeated string: pos
# Position of the element in the array: h

# Example ovr
# k = 3
# h(o) = 0 / h(v) = 1 / h(r) = 2

# Repeats twice for instance
# ovrovr

# position = n*k + h


# This means that if ovr repeats twice
# ovrovr
# the o appears at position 0 and 3

# Likewise, the hth element can be taken
# by reshuffling the formrula to
# h = pos - nk

# But importantly, h must be between 0 and k-1 always
# ANd also:
# position = nk + h
# Dividend = divisor * cocient + rest
# so H is mod k. MODULAR K!
# position = mod k
# so h = position % k. That is, the remaining (h) is the
# mod op. of position %k.


def get_minimum_k_for_color_barcode(barcode: str) -> int:
    
    barcode_length = len(barcode)
    barcode_known_positions = {}
        
    for color_position, color in enumerate(barcode):
        if color != "?":
            barcode_known_positions[color_position] = color
    
    
        # Minimum period length: 0 (1 character)
        # Maximum period length: the full thing, 0 reps

    for k in range(1, barcode_length + 1):
        barcode_pattern_for_k = {}
        is_valid_k = True
            
        for known_position, color in barcode_known_positions.items():
            new_position = known_position % k
    
            if not new_position in barcode_pattern_for_k.keys():
                barcode_pattern_for_k[new_position] = color
            else:
                if barcode_pattern_for_k[new_position] != color:
                    is_valid_k = False
                    break
    
        if not is_valid_k:
            continue
        else:
            return k
    


total_required_instructions = 0
for example in examples:

    example_k = get_minimum_k_for_color_barcode(example)
    total_required_instructions += example_k

    

print(f"Part 1 examples answer is {total_required_instructions}")


total_required_instructions = 0
for barcode in barcodes:
    this_barcode_k = get_minimum_k_for_color_barcode(barcode)
    total_required_instructions += this_barcode_k

print(f"Part 1 answer is {total_required_instructions}")

# giant barcode example
giant_barcode_example = "rro???g?g?????r???????g???yy?v?o???vb?g???y??v?or????r?o????????r??v?r"

print(get_minimum_k_for_color_barcode(giant_barcode_example))

# our very long barcode
giant_barcode = "".join(barcodes)

part_2_answer = get_minimum_k_for_color_barcode(giant_barcode)
print(part_2_answerfu)