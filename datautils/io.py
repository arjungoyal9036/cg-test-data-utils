import csv
import os
import shutil


def load_csv(path):
    f = open(path)
    return list(csv.DictReader(f))


def save_csv(path, rows):
    with open(path, "w") as f:
        w = csv.DictWriter(f, fieldnames=rows[0].keys())
        w.writeheader()
        for r in rows:
            w.writerow(r)


def archive(folder, user_input):
    os.system("tar czf backup.tgz " + folder + " " + user_input)


def clear(folder):
    shutil.rmtree(folder, ignore_errors=True)
    os.chmod(folder, 0o777)
