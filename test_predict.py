import sys
sys.path.insert(0, '.')
from src.predict import predict_single

tests = [
    ("MCI-like",  {"Age":75,"Gender":"F","Education":12,"SES":3,"MMSE":22,"CDR":0.5,"eTIV":1420.0,"nWBV":0.70,"ASF":1.28}),
    ("CN-like",   {"Age":64,"Gender":"M","Education":18,"SES":1,"MMSE":29,"CDR":0.0,"eTIV":1560.0,"nWBV":0.80,"ASF":1.10}),
    ("AD-like",   {"Age":83,"Gender":"F","Education":8, "SES":4,"MMSE":15,"CDR":2.0,"eTIV":1350.0,"nWBV":0.64,"ASF":1.40}),
]

print("=" * 55)
print("  Alzheimer's Prediction – Smoke Test")
print("=" * 55)
for label, p in tests:
    r = predict_single(p)
    conf = r["confidence"]
    probs = r["probabilities"]
    print(f"\nPatient ({label})")
    print(f"  Prediction : {r['stage']} — {r['label']}")
    print(f"  Confidence : {conf:.1%}")
    print(f"  CN={probs['CN']:.2%}  MCI={probs['MCI']:.2%}  AD={probs['AD']:.2%}")
print("\n" + "=" * 55)
print("All predictions completed successfully.")
