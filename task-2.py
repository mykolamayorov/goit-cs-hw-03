from pymongo import MongoClient
from pymongo.errors import PyMongoError

# Connect to MongoDB
client = MongoClient("mongodb://localhost:27017/")
db = client["cat_database"]        # Database
collection = db["cats"]            # Collection

# --------------------------
# CREATE
# --------------------------
def add_cat(name, age, features):
    """Add a new cat document to the collection."""
    try:
        doc = {"name": name, "age": age, "features": features}
        result = collection.insert_one(doc)
        print(f"Cat added with _id: {result.inserted_id}")
    except PyMongoError as e:
        print(f"Error adding cat: {e}")

# --------------------------
# READ
# --------------------------
def get_all_cats():
    """Print all cat documents."""
    try:
        cats = list(collection.find())
        for cat in cats:
            print(cat)
    except PyMongoError as e:
        print(f"Error reading cats: {e}")

def get_cat_by_name(name):
    """Find a cat by its name."""
    try:
        cat = collection.find_one({"name": name})
        if cat:
            print(cat)
        else:
            print("Cat not found.")
    except PyMongoError as e:
        print(f"Error reading cat: {e}")

# --------------------------
# UPDATE
# --------------------------
def update_cat_age(name, new_age):
    """Update the age of a cat by name."""
    try:
        result = collection.update_one({"name": name}, {"$set": {"age": new_age}})
        if result.modified_count:
            print(f"Updated age for cat {name}")
        else:
            print("No cat updated. Check if the name exists.")
    except PyMongoError as e:
        print(f"Error updating cat: {e}")

def add_cat_feature(name, feature):
    """Add a new feature to a cat's features list."""
    try:
        result = collection.update_one({"name": name}, {"$addToSet": {"features": feature}})
        if result.modified_count:
            print(f"Feature added to cat {name}")
        else:
            print("No cat updated. Check if the name exists or feature already exists.")
    except PyMongoError as e:
        print(f"Error updating features: {e}")

# --------------------------
# DELETE
# --------------------------
def delete_cat(name):
    """Delete a cat by name."""
    try:
        result = collection.delete_one({"name": name})
        if result.deleted_count:
            print(f"Cat {name} deleted.")
        else:
            print("No cat found with this name.")
    except PyMongoError as e:
        print(f"Error deleting cat: {e}")

def delete_all_cats():
    """Delete all cats in the collection."""
    try:
        result = collection.delete_many({})
        print(f"Deleted {result.deleted_count} cats.")
    except PyMongoError as e:
        print(f"Error deleting cats: {e}")

# --------------------------
# Example Usage
# --------------------------
if __name__ == "__main__":
    # Add sample cats
    add_cat("Barsik", 3, ["ходить в капці", "дає себе гладити", "рудий"])
    add_cat("Murzik", 5, ["сонливий", "полює на мишей"])

    print("\nAll cats:")
    get_all_cats()

    print("\nFind cat by name 'Barsik':")
    get_cat_by_name("Barsik")

    print("\nUpdate Barsik's age to 4:")
    update_cat_age("Barsik", 4)

    print("\nAdd new feature to Murzik:")
    add_cat_feature("Murzik", "грає з клубком")

    print("\nAll cats after updates:")
    get_all_cats()

    print("\nDelete cat 'Barsik':")
    delete_cat("Barsik")

    print("\nDelete all cats:")
    delete_all_cats()