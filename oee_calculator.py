import pandas as pd

# بيانات إنتاج افتراضية لخط إنتاج (Production Data)
data = {
    'Shift': ['Morning', 'Evening', 'Night'],
    'Planned_Time_Min': [480, 480, 480],
    'Downtime_Min': [30, 45, 120],
    'Target_Units': [1000, 1000, 1000],
    'Actual_Units': [950, 920, 750],
    'Good_Units': [930, 900, 700]
}

df = pd.DataFrame(data)

# حساب التوافر (Availability), الأداء (Performance), والجودة (Quality)
df['Availability'] = (df['Planned_Time_Min'] - df['Downtime_Min']) / df['Planned_Time_Min']
df['Performance'] = df['Actual_Units'] / df['Target_Units']
df['Quality'] = df['Good_Units'] / df['Actual_Units']

# حساب الـ OEE الإجمالي
df['OEE'] = df['Availability'] * df['Performance'] * df['Quality']

print("--- Production Efficiency Report (OEE) ---")
print(df[['Shift', 'OEE']].to_string(index=False))
