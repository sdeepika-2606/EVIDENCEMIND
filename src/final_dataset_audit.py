import csv, glob, math, collections

files = sorted(glob.glob('dataset/real/network/MachineLearningCVE/*.csv'))
total = 0
labels = collections.Counter()
invalid = collections.Counter()
negative = collections.Counter()
empty_labels = 0

for path in files:
    rows = 0
    with open(path, newline='', encoding='utf-8-sig') as f:
        for row in csv.DictReader(f):
            rows += 1
            total += 1
            label = (row.get(' Label') or '').strip()
            if label:
                labels[label] += 1
            else:
                empty_labels += 1

            for col, value in row.items():
                if col == ' Label' or not value.strip():
                    continue
                try:
                    number = float(value)
                    if not math.isfinite(number):
                        invalid[col] += 1
                    elif number < 0:
                        negative[col] += 1
                except ValueError:
                    invalid[col] += 1

    print(f'{path.split("/")[-1]}: {rows:,} rows')

print('\\n===== FINAL AUDIT =====')
print('Files:', len(files))
print('Total records:', f'{total:,}')
print('Label categories:', len(labels))
print('Empty labels:', empty_labels)
print('Non-finite / non-numeric values:', dict(invalid))
print('Negative values:', dict(negative))
print('Label distribution:', dict(labels))
