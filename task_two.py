"""Second task, topic working with files and dictionary"""

def get_cats_info(path):
    """Get cats info from a file"""
    cats_info = []
    try:
        with open(path, encoding="utf-8") as file:
            for line in file:
                cat_id, cat_name, cat_age = line.strip().split(",")

                cats_info.append({
                    "id": cat_id,
                    "name": cat_name,
                    "age": cat_age
                })
        return cats_info

    except FileNotFoundError:
        print("File not found")
        return []
    except ValueError:
        print("Invalid format")
        return []


cats_info = get_cats_info("cats_file.txt")
print(cats_info)