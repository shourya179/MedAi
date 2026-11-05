import os

base = 'data/chest_xray'

for split in ['train', 'test', 'val']:
    for label in ['NORMAL', 'PNEUMONIA']:
        path = f'{base}/{split}/{label}'
        count = len(os.listdir(path))
        print(f"{split}/{label}: {count} images")