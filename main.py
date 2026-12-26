import os

# Create /output directory if it doesn't exist
os.makedirs('/output', exist_ok=True)  # sandbox root

# Write the exact text into /output/entry.txt
with open('/output/entry.txt', 'w', encoding='utf-8') as f:
    f.write('Five more minutes. I will pay you back in adrenaline at 9:41. You have my word, which is worth exactly what it was worth yesterday.')