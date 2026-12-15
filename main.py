import os

ENTRY = "Lock the identity first, then change everything else: [same face, same hairstyle, same outfit signature, same age] + [new scene] + [new action] + [lighting/mood]. Repeat the identity block word-for-word in every prompt, change only the scene block — consistency comes from what you refuse to rewrite."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY + "\n")
print(ENTRY)
