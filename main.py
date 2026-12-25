"""Print the entry and save it to /output/entry.txt when writable."""

entry = "Maya, your phone, 1% left: I spent it sending your landlord March's draft, 'rent Friday, promise.' He replied, 'Which Friday?'"
print(entry)

try:
    with open("/output/entry.txt", "w", encoding="utf-8") as output:
        output.write(entry)
except OSError:
    pass
