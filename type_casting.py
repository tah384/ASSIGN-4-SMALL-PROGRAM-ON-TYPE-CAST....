#Made By T_Y😎
# ============================================
#        PYTHON TYPE CASTING PROGRAM
# ============================================

print("=" * 45)
print("       PYTHON TYPE CASTING EXAMPLES")
print("=" * 45)


# ─────────────────────────────────────────────
# 1. IMPLICIT TYPE CASTING (Python auto-karta)
# ─────────────────────────────────────────────
print("\n📌 1. IMPLICIT TYPE CASTING")
print("-" * 35)

num_int = 10          # int
num_float = 2.5       # float
result = num_int + num_float   # Python auto-converts int → float

print(f"   int value    : {num_int}  → type: {type(num_int)}")
print(f"   float value  : {num_float}  → type: {type(num_float)}")
print(f"   result (10 + 2.5) = {result}  → type: {type(result)}")
print(" ✅ Python automatically converted int to float!")


# ─────────────────────────────────────────────
# 2. EXPLICIT TYPE CASTING
# ─────────────────────────────────────────────
print("\n📌 2. EXPLICIT TYPE CASTING (Hum khud karte hain)")
print("-" * 35)

# int()
print("\n  🔷 int() — Convert to Integer")
x = int(9.99)        # float → int (decimal cut ho jata)
y = int("42")        # string → int
print(f"     int(9.99)  = {x}   (decimal cut)")
print(f"     int('42')  = {y}   (string se int)")

# float()
print("\n  🔷 float() — Convert to Float")
a = float(7)         # int → float
b = float("3.14")    # string → float
print(f"     float(7)      = {a}")
print(f"     float('3.14') = {b}")

# str()
print("\n  🔷 str() — Convert to String")
s1 = str(100)        # int → string
s2 = str(3.99)       # float → string
print(f"     str(100)   = '{s1}'   type: {type(s1)}")
print(f"     str(3.99)  = '{s2}'  type: {type(s2)}")

# bool()
print("\n  🔷 bool() — Convert to Boolean")
print(f"     bool(1)     = {bool(1)}")
print(f"     bool(0)     = {bool(0)}")
print(f"     bool('')    = {bool('')}   (empty string = False)")
print(f"     bool('hi')  = {bool('hi')}   (non-empty = True)")
print(f"     bool(None)  = {bool(None)}")

# list(), tuple(), set()
print("\n  🔷 list(), tuple(), set() — Collection Conversions")
original = (1, 2, 3, 2, 1)   # tuple with duplicates
print(f"     Original tuple  : {original}")
print(f"     list(tuple)     : {list(original)}")
print(f"     set(tuple)      : {set(original)}   (duplicates hataye)")

my_str = "hello"
print(f"\n     str 'hello' → list : {list(my_str)}")
print(f"     str 'hello' → tuple: {tuple(my_str)}")


# ─────────────────────────────────────────────
# 3. REAL-WORLD EXAMPLE
# ─────────────────────────────────────────────
print("\n📌 3. REAL-WORLD EXAMPLE")
print("-" * 35)

price_str = "199"      # user ne string di
quantity  = 3          # int

total = int(price_str) * quantity
print(f"   Price (string): '{price_str}'")
print(f"   Quantity (int): {quantity}")
print(f"   Total = int('{price_str}') × {quantity} = {total}")
print(f"   Bill ready: Rs. {float(total):.2f}")


# ─────────────────────────────────────────────
# 4. COMMON ERRORS (Warning!)
# ─────────────────────────────────────────────
print("\n📌 4. COMMON ERRORS — Avoid These!")
print("-" * 35)

try:
    wrong = int("hello")   # invalid conversion
except ValueError as e:
    print(f"   ❌ int('hello') → ValueError: {e}")

try:
    wrong2 = int(None)
except TypeError as e:
    print(f"   ❌ int(None)    → TypeError: {e}")

print("\n   ✅ Always make sure the value is convertible before casting!")


print("\n" + "=" * 45)
print("         PROGRAM COMPLETE ✅")
print("=" * 45)
