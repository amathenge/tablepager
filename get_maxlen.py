import os

max_d = 0
max_d_name = ""
max_f = 0
max_f_name = ""

max_path = 0
max_path_name = ""

for r, d, f in os.walk("/home/andrew"):
    if "/." not in r:
        if len(r) > max_d:
            max_d = len(r)
            max_d_name = r
        for filename in f:
            if "/." not in filename:
                if len(filename) > max_f:
                    max_f = len(filename)
                    max_f_name = filename
                if len(r) + len(filename) > max_path:
                    max_path = len(r) + len(filename)
                    max_path_name = f"{r}/{filename}"
                print(f"{r}/{filename}")

print(f"longest folder name = {max_d}, folder = {max_d_name}")
print(f"longest filename = {max_f}, filename = {max_f_name}")
print(f"longest path = {max_path}")
print(f"longest path name = {max_path_name}")