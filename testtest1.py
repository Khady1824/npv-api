from npv_engine import verify_npv, npv_explained

# Test principal
result = verify_npv("0.05", ["-1000", "300", "400", "500"])
print("VAN =", result)

# Test détaillé
total, details = npv_explained("0.05", ["-1000", "300", "400", "500"])

print("\nDétails :")
for d in details:
    print(d)
