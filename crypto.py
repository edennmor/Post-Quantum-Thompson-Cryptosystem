# --- Unicode helpers for subscripts/superscripts ---
_SUP_MAP = str.maketrans("0123456789-", "⁰¹²³⁴⁵⁶⁷⁸⁹⁻")
_SUB_MAP = str.maketrans("0123456789", "₀₁₂₃₄₅₆₇₈₉")

def int_to_superscript(n: int) -> str:
    return str(n).translate(_SUP_MAP)

def int_to_subscript(n: int) -> str:
    if n < 0:
        return "-" + str(abs(n)).translate(_SUB_MAP)
    return str(n).translate(_SUB_MAP)

def xi(n: int, exponent: int = None) -> str:
    """Return x_n with optional exponent in unicode style."""
    base = f"x{int_to_subscript(n)}"
    if exponent is None or exponent == 1:
        return base
    return f"{base}{int_to_superscript(exponent)}"


def f_transform(i: int, a_list: list[int], k_list: list[int]) -> str:
    total = sum(a_list)
    zeros, twos = [], []

    for j in range(1, len(a_list)):
        s = sum(a_list[m-1] - k_list[m-1] for m in range(1, j+1))
        pos2 = 1 + s
        pos0 = pos2 + a_list[j]

        

        # shift rule
        shift = pos0 - pos2
        zeros = [z + shift if z > pos2 else z for z in zeros]
        twos = [t + shift if t > pos2 else t for t in twos]
-09
        # add new indices
        twos.append(pos2)
        zeros.append(pos0)
        # print(twos, zeros, shift, pos0, pos2)
   
    print("two positions: ", sorted(twos), " zero positions: ", sorted(zeros))
    # build result
    parts = []
    parts.append(f"x{int_to_subscript(0)}{int_to_superscript(i)}" if i else f"x{int_to_subscript(0)}")

    for pos in range(1, total+1):
        if pos in twos:
            parts.append(xi(pos, 2))
        elif pos in zeros:
            parts.append(xi(pos, 0))
        else:
            parts.append(xi(pos, 1))

    trailing = -i - total
    parts.append(f"x{int_to_subscript(0)}{int_to_superscript(trailing)}")

    return " ".join(parts)



# --- Example usage ---
if __name__ == "__main__":
    # print(f_transform(2, [4], []))           # single factor
    # print(f_transform(1, [6, 3], [2]))      # two factors
    # print(f_transform(3, [10, 20, 13], [5, 8])) # three factors
    print(f_transform(1, [8, 5, 3, 2], [2, 3, 8])) # three factors
    # print(f_transform(1, [8, 5, 3, 2], [2, 3, 4])) # three factors
