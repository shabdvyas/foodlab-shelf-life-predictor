import math
# food: shelf life days at reference temp, ref temp C, Q10
FOODS = [("Fresh milk", 7, 4, 3.0), ("Cooked rice", 3, 4, 2.8),
         ("Raw chicken", 2, 4, 3.2), ("Hard cheese", 60, 4, 2.0),
         ("Leafy greens", 5, 4, 2.6), ("Frozen peas", 240, -18, 2.2),
         ("Bread loaf", 5, 22, 2.0), ("Opened jam", 45, 4, 1.8)]
QUALITY_LIMIT = 0.5  # fraction of initial quality deemed acceptable

def life_days(base_days, ref_c, q10, temp_c):
    return base_days / (q10 ** ((temp_c - ref_c) / 10))

def quality_after(base_days, ref_c, q10, segments):
    # segments: [(hours, temp_c)]; decay constant set so quality=limit at base life
    k_ref = -math.log(QUALITY_LIMIT) / (base_days * 24)
    exponent = sum(k_ref * q10 ** ((t - ref_c) / 10) * h for h, t in segments)
    return math.exp(-exponent)

def main():
    temps = [-18, 4, 22, 32]
    print("Predicted acceptable life (days):")
    print(f"{'Food':<16}" + "".join(f"{t:>8}C" for t in temps))
    for name, base, ref, q10 in FOODS:
        cells = "".join(f"{life_days(base, ref, q10, t):8.1f}" for t in temps)
        print(f"{name:<16}{cells}")
    print("\nTemperature-abuse check: fresh milk, 3h at 32C in transit, then fridge")
    q = quality_after(7, 4, 3.0, [(3, 32), (96, 4)])
    print(f"  Quality after 3h@32C + 4 days@4C: {q*100:.0f}% of fresh "
          f"({'still OK' if q > QUALITY_LIMIT else 'past acceptability'})")
    q2 = quality_after(7, 4, 3.0, [(120, 4)])
    print(f"  Same 5 days fully refrigerated: {q2*100:.0f}% - the hot trip cost "
          f"about {(q2-q)*100:.0f} points of quality.")
    print("\nRule of thumb: every +10C roughly doubles-to-triples spoilage speed.")

if __name__ == "__main__":
    main()
