import sys
import time
from math import log10

# ==============================================================================
# CONFIGURATION
# ==============================================================================
# WARNING: 1 billion may take days/weeks on a single CPU core in Python.
LIMIT = 1_000_000_000
PROGRESS_STEP = 100_000  # Print status every N numbers

# Attractors defined in Theorem 3.1
ATTRACTOR_Z = {0}
ATTRACTOR_C = {8, 24, 64}
TARGET_SET = ATTRACTOR_Z.union(ATTRACTOR_C)

# Safety break to prevent infinite loops if a counterexample exists
MAX_ITERATIONS = 1000 

# ==============================================================================
# CORE FUNCTIONS
# ==============================================================================

def digit_product(n: int) -> int:
    """
    Computes the product of decimal digits of n.
    Using string conversion is often faster in Python than arithmetic loops 
    for large integers due to C-optimization.
    """
    if n == 0:
        return 0
    product = 1
    for digit in str(n):
        d = int(digit)
        if d == 0:
            return 0  # Optimization: if any digit is 0, product is 0
        product *= d
    return product

def get_destiny(n: int) -> str:
    """
    Implements the Hybrid Digit-Product Operation (Definition 2.3).
    Returns 'Z' (Zero), 'C' (Cycle), or 'UNKNOWN' (if max iterations reached).
    """
    # Exclude {-1, 0, 1} as per Theorem 3.1
    if n in {-1, 0, 1}:
        return "EXCLUDED"

    # Step 1: Mandatory first square (n_1 = n_0^2)
    # Lemma 4.1: Negativity elimination (n^2 is same for -n)
    current = n * n
    
    iterations = 0
    while current not in TARGET_SET:
        if iterations > MAX_ITERATIONS:
            return "UNKNOWN"  # Potential counterexample
        
        # Step k+1 logic
        if current <= 9:
            current = current * current
        else:
            current = digit_product(current)
        
        iterations += 1

    if current in ATTRACTOR_Z:
        return "Z"
    elif current in ATTRACTOR_C:
        return "C"
    else:
        return "UNKNOWN"

# ==============================================================================
# MAIN VERIFICATION LOOP
# ==============================================================================

def main():
    print(f"Starting Hybrid Digit-Product Verification...")
    print(f"Range: 2 to {LIMIT:,}")
    print(f"Target Sets: Z={ATTRACTOR_Z}, C={ATTRACTOR_C}")
    print("-" * 60)

    start_time = time.time()
    
    count_z = 0
    count_c = 0
    count_unknown = 0
    counterexamples = []

    # We test positive integers. Lemma 4.1 proves negatives behave identically after step 1.
    for n in range(2, LIMIT + 1):
        destiny = get_destiny(n)
        
        if destiny == "Z":
            count_z += 1
        elif destiny == "C":
            count_c += 1
        else:
            count_unknown += 1
            counterexamples.append(n)
        
        # Progress Reporting
        if n % PROGRESS_STEP == 0:
            elapsed = time.time() - start_time
            rate = n / elapsed if elapsed > 0 else 0
            print(f"Checked {n:,} | Z: {count_z:,} | C: {count_c:,} | Unknown: {count_unknown:,} | Rate: {rate:,.0f} n/s")

    end_time = time.time()
    total_time = end_time - start_time

    print("-" * 60)
    print("VERIFICATION COMPLETE")
    print(f"Total Time: {total_time:.2f} seconds ({total_time/3600:.2f} hours)")
    print(f"Total Checked: {LIMIT:,}")
    print(f"Destiny Z (Zero): {count_z:,} ({count_z/LIMIT*100:.2f}%)")
    print(f"Destiny C (Cycle): {count_c:,} ({count_c/LIMIT*100:.2f}%)")
    print(f"Unknown/Errors: {count_unknown:,}")
    
    if counterexamples:
        print(f"\n!!! COUNTEREXAMPLES FOUND: {counterexamples[:10]} ...")
    else:
        print("\n✓ No counterexamples found. Conjecture holds for this range.")

if __name__ == "__main__":
    # Allow command line argument for limit, e.g., python verify.py 1000000
    if len(sys.argv) > 1:
        LIMIT = int(sys.argv[1])
    
    try:
        main()
    except KeyboardInterrupt:
        print("\nVerification interrupted by user.")
