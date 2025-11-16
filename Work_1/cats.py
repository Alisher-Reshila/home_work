def get_cats_info(path):
    cats = []
    try:
        with open(path, encoding='utf-8') as file:
            for line in file:
                line = line.strip()
                if not line:
                    continue 
                cat_id, name, age = line.split(',')

                cats.append({
                    "id": cat_id,
                    "name": name,
                    "age": age
                })
        
        return cats 
    except FileExistsError:
        return []

if __name__ == "__main__":
    info = get_cats_info('cats_file.txt')
    print(info)