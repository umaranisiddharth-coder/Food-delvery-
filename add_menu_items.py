import os
import django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'food_delivery.settings')
django.setup()

from core.models import Category, Item, Restaurant

# ── Ensure all categories exist ──────────────────────────────
cat_data = [
    ('Biryani',       '🍚', 2),
    ('Desserts',      '🍮', 1),
    ('Non-Veg',       '🍗', 3),
    ('Chinese',       '🥡', 4),
    ('Continental',   '🍝', 5),
    ('Street Food',   '🌮', 6),
    ('Burger',        '🍔', 8),
    ('Pizza',         '🍕', None),
    ('South Indian',  '🥞', None),
    ('Maharashtrian', '🍛', None),
    ('Sweets',        '🍬', None),
    ('Beverages',     '🥤', None),
    ('Seafood',       '🦐', None),
    ('Rolls & Wraps', '🌯', None),
    ('Momos',         '🥟', None),
    ('Salads',        '🥗', None),
    ('Soups',         '🍜', None),
    ('Starters',      '🍢', None),
    ('Thali',         '🍱', None),
    ('Vegan',         '🌿', None),
]

cats = {}
for name, icon, existing_id in cat_data:
    if existing_id:
        obj = Category.objects.filter(id=existing_id).first()
        if obj:
            obj.icon = icon
            obj.save()
            cats[name] = obj
            continue
    obj, _ = Category.objects.get_or_create(name=name, defaults={'icon': icon})
    cats[name] = obj

print(f"✅ Categories ready: {len(cats)}")

# ── Helper to get restaurant by partial name ─────────────────
def rest(name_part):
    return Restaurant.objects.filter(name__icontains=name_part, is_active=True).first()

# ── Menu items ───────────────────────────────────────────────
# (name, description, price, original_price, category_key, restaurant_name_part, food_type, is_bestseller)
items_data = [

    # ── BIRYANI ──────────────────────────────────────────────
    ("Chicken Dum Biryani",       "Slow-cooked Hyderabadi dum biryani with tender chicken, saffron and caramelised onions.", 220, 280, "Biryani", "Prem", "non_veg", True),
    ("Mutton Biryani",            "Juicy mutton pieces cooked with aged basmati rice and whole spices.", 280, 350, "Biryani", "Prem", "non_veg", True),
    ("Veg Dum Biryani",           "Fragrant basmati rice layered with seasonal vegetables and saffron.", 180, 220, "Biryani", "Prem", "veg", False),
    ("Egg Biryani",               "Fluffy eggs cooked with spiced basmati rice and fried onions.", 160, 200, "Biryani", "Prem", "non_veg", False),
    ("Prawn Biryani",             "Juicy prawns marinated in coastal spices layered with basmati rice.", 320, 400, "Biryani", "Zamu", "non_veg", True),
    ("Paneer Biryani",            "Soft paneer cubes with aromatic basmati rice and whole spices.", 200, 250, "Biryani", "Prem", "veg", False),
    ("Chicken Tikka Biryani",     "Smoky tikka chicken pieces layered in saffron-infused basmati rice.", 250, 300, "Biryani", "Shalimar", "non_veg", True),
    ("Keema Biryani",             "Spiced minced mutton cooked with long-grain basmati rice.", 240, 290, "Biryani", "Shalimar", "non_veg", False),

    # ── STARTERS ─────────────────────────────────────────────
    ("Chicken Tikka",             "Tender chicken marinated in yogurt and spices, grilled in tandoor.", 220, 280, "Starters", "Spice Kitchen", "non_veg", True),
    ("Paneer Tikka",              "Soft paneer cubes marinated in spiced yogurt and grilled to perfection.", 200, 250, "Starters", "Spice Kitchen", "veg", True),
    ("Seekh Kebab",               "Minced mutton mixed with herbs and spices, skewered and grilled.", 240, 300, "Starters", "Shalimar", "non_veg", True),
    ("Hara Bhara Kebab",          "Crispy spinach and pea patties with mint chutney.", 160, 200, "Starters", "Rajdhani", "veg", False),
    ("Fish Tikka",                "Fresh fish marinated in ajwain and lemon, grilled in tandoor.", 260, 320, "Starters", "Zamu", "non_veg", False),
    ("Chicken 65",                "Spicy deep-fried chicken with curry leaves and green chillies.", 200, 250, "Starters", "Savya", "non_veg", True),
    ("Veg Spring Roll",           "Crispy rolls stuffed with stir-fried vegetables and noodles.", 140, 180, "Starters", "Mainland", "veg", False),
    ("Chicken Lollipop",          "Crispy chicken wings shaped into lollipops with spicy sauce.", 220, 280, "Starters", "Spice Kitchen", "non_veg", True),
    ("Dahi Ke Kebab",             "Creamy hung curd kebabs with cashews and raisins.", 180, 220, "Starters", "Rajdhani", "veg", False),
    ("Prawn Koliwada",            "Crispy fried prawns in Maharashtrian Koli-style spices.", 280, 350, "Starters", "Zamu", "non_veg", True),

    # ── NON-VEG MAINS ────────────────────────────────────────
    ("Butter Chicken",            "Creamy tomato-based curry with tender chicken pieces. A classic favourite.", 240, 300, "Non-Veg", "Spice Kitchen", "non_veg", True),
    ("Chicken Chettinad",         "Fiery South Indian chicken curry with freshly ground Chettinad spices.", 260, 320, "Non-Veg", "Savya", "non_veg", True),
    ("Mutton Rogan Josh",         "Slow-cooked Kashmiri mutton curry with whole spices and yogurt.", 300, 380, "Non-Veg", "Shalimar", "non_veg", True),
    ("Fish Curry",                "Coastal Goan fish curry with coconut milk and kokum.", 280, 350, "Non-Veg", "Zamu", "non_veg", False),
    ("Chicken Kolhapuri",         "Spicy Kolhapuri-style chicken curry with dry coconut masala.", 250, 310, "Non-Veg", "Peshwai", "non_veg", True),
    ("Egg Curry",                 "Boiled eggs in a tangy onion-tomato masala gravy.", 160, 200, "Non-Veg", "Dhaba", "non_veg", False),
    ("Chicken Saoji",             "Nagpur-style fiery chicken curry with black masala.", 260, 320, "Non-Veg", "Peshwai", "non_veg", False),
    ("Prawn Masala",              "Juicy prawns cooked in a spicy coastal masala.", 300, 380, "Non-Veg", "Zamu", "non_veg", True),
    ("Chicken Handi",             "Slow-cooked chicken in a clay pot with aromatic spices.", 250, 300, "Non-Veg", "Dhaba", "non_veg", False),
    ("Mutton Sukka",              "Dry-style mutton with freshly ground spices and curry leaves.", 320, 400, "Non-Veg", "Savya", "non_veg", False),

    # ── MAHARASHTRIAN ────────────────────────────────────────
    ("Misal Pav",                 "Spicy sprouted moth bean curry topped with farsan, served with pav.", 80, 100, "Maharashtrian", "Vaishali", "veg", True),
    ("Vada Pav",                  "Mumbai's favourite street food — spiced potato fritter in a soft bun.", 30, 40, "Maharashtrian", "Vaishali", "veg", True),
    ("Pav Bhaji",                 "Spiced mashed vegetable curry served with buttered pav.", 100, 130, "Maharashtrian", "Vaishali", "veg", True),
    ("Puran Poli",                "Sweet flatbread stuffed with jaggery and chana dal, served with ghee.", 60, 80, "Maharashtrian", "Durvankur", "veg", False),
    ("Sabudana Khichdi",          "Tapioca pearls stir-fried with peanuts, green chilli and cumin.", 80, 100, "Maharashtrian", "Durvankur", "veg", False),
    ("Thalipeeth",                "Multi-grain Maharashtrian flatbread served with butter and chutney.", 90, 120, "Maharashtrian", "Durvankur", "veg", False),
    ("Bharli Vangi",              "Stuffed brinjal cooked in a rich peanut and coconut masala.", 140, 180, "Maharashtrian", "Peshwai", "veg", False),
    ("Kolhapuri Mutton",          "Fiery Kolhapuri-style mutton with freshly ground black masala.", 300, 380, "Maharashtrian", "Peshwai", "non_veg", True),
    ("Usal Pav",                  "Spicy sprouted lentil curry served with soft pav.", 70, 90, "Maharashtrian", "Cafe Durga", "veg", False),
    ("Zunka Bhakar",              "Traditional Maharashtrian gram flour curry with jowar bhakri.", 100, 130, "Maharashtrian", "Durvankur", "veg", False),

    # ── SOUTH INDIAN ─────────────────────────────────────────
    ("Masala Dosa",               "Crispy rice crepe filled with spiced potato masala, served with chutneys.", 100, 130, "South Indian", "Vaishali", "veg", True),
    ("Idli Sambar",               "Soft steamed rice cakes served with piping hot sambar and chutneys.", 80, 100, "South Indian", "Vaishali", "veg", True),
    ("Medu Vada",                 "Crispy lentil doughnuts served with coconut chutney and sambar.", 80, 100, "South Indian", "Wadeshwar", "veg", False),
    ("Uttapam",                   "Thick rice pancake topped with onions, tomatoes and green chillies.", 100, 130, "South Indian", "Wadeshwar", "veg", False),
    ("Rava Dosa",                 "Crispy semolina crepe with onions and green chillies.", 110, 140, "South Indian", "Wadeshwar", "veg", False),
    ("Chettinad Chicken Curry",   "Aromatic South Indian chicken curry with freshly ground spices.", 260, 320, "South Indian", "Savya", "non_veg", True),
    ("Kerala Fish Curry",         "Traditional Kerala-style fish curry with coconut milk and raw mango.", 280, 350, "South Indian", "Savya", "non_veg", False),
    ("Appam with Stew",           "Lacy rice hoppers served with creamy vegetable or chicken stew.", 140, 180, "South Indian", "Savya", "veg", False),
    ("Pesarattu",                 "Green moong dal crepe served with ginger chutney.", 90, 120, "South Indian", "Wadeshwar", "veg", False),

    # ── CHINESE ──────────────────────────────────────────────
    ("Veg Hakka Noodles",         "Stir-fried noodles with vegetables in Indo-Chinese sauces.", 140, 180, "Chinese", "Mainland", "veg", True),
    ("Chicken Fried Rice",        "Wok-tossed rice with chicken, eggs and vegetables.", 160, 200, "Chinese", "Mainland", "non_veg", True),
    ("Manchurian Gravy",          "Crispy vegetable balls in a tangy Manchurian sauce.", 160, 200, "Chinese", "Mainland", "veg", True),
    ("Chicken Manchurian",        "Crispy chicken in a spicy Manchurian sauce with spring onions.", 200, 250, "Chinese", "Mainland", "non_veg", True),
    ("Schezwan Fried Rice",       "Spicy Schezwan-style fried rice with vegetables.", 150, 190, "Chinese", "Tao", "veg", False),
    ("Dim Sum Basket",            "Steamed dumplings with various fillings served with dipping sauce.", 200, 250, "Chinese", "Tao", "veg", False),
    ("Hot and Sour Soup",         "Classic Chinese soup with vegetables, tofu and vinegar.", 120, 150, "Chinese", "Mainland", "veg", False),
    ("Kung Pao Chicken",          "Spicy stir-fried chicken with peanuts and dried chillies.", 240, 300, "Chinese", "Tao", "non_veg", True),
    ("Prawn in Black Bean Sauce", "Juicy prawns stir-fried in a rich black bean sauce.", 280, 350, "Chinese", "Tao", "non_veg", False),

    # ── PIZZA ────────────────────────────────────────────────
    ("Margherita Pizza",          "Classic pizza with tomato sauce, fresh mozzarella and basil.", 220, 280, "Pizza", "Dario", "veg", True),
    ("Pepperoni Pizza",           "Loaded with spicy pepperoni slices and mozzarella cheese.", 280, 350, "Pizza", "Dario", "non_veg", True),
    ("Paneer Tikka Pizza",        "Indian fusion pizza with paneer tikka, capsicum and onions.", 260, 320, "Pizza", "Dario", "veg", True),
    ("BBQ Chicken Pizza",         "Smoky BBQ chicken with caramelised onions and mozzarella.", 300, 380, "Pizza", "Dario", "non_veg", False),
    ("Farmhouse Pizza",           "Loaded veggie pizza with mushrooms, capsicum, onions and olives.", 250, 310, "Pizza", "Dario", "veg", False),
    ("Four Cheese Pizza",         "Indulgent pizza with mozzarella, cheddar, parmesan and gouda.", 320, 400, "Pizza", "Dario", "veg", False),

    # ── BURGERS ──────────────────────────────────────────────
    ("Classic Chicken Burger",    "Juicy grilled chicken patty with lettuce, tomato and mayo.", 160, 200, "Burger", "Burger Barn", "non_veg", True),
    ("Veg Aloo Tikki Burger",     "Crispy potato tikki with mint chutney and fresh veggies.", 120, 150, "Burger", "Burger Barn", "veg", True),
    ("Double Patty Smash Burger", "Two smashed beef-style patties with cheese and special sauce.", 220, 280, "Burger", "Burger Barn", "non_veg", True),
    ("Paneer Burger",             "Grilled paneer patty with coleslaw and chipotle sauce.", 160, 200, "Burger", "Burger Singh", "veg", False),
    ("Chicken Zinger Burger",     "Crispy fried chicken fillet with spicy sauce and pickles.", 180, 220, "Burger", "Burger Singh", "non_veg", True),
    ("Mushroom Swiss Burger",     "Sautéed mushrooms with Swiss cheese on a brioche bun.", 200, 250, "Burger", "Burger Barn", "veg", False),

    # ── CONTINENTAL ──────────────────────────────────────────
    ("Pasta Arrabiata",           "Penne pasta in a spicy tomato and garlic sauce.", 200, 250, "Continental", "Dario", "veg", False),
    ("Chicken Alfredo",           "Creamy white sauce pasta with grilled chicken and parmesan.", 260, 320, "Continental", "Cafe Indigo", "non_veg", True),
    ("Grilled Fish with Veggies", "Pan-grilled fish fillet with seasonal vegetables and lemon butter.", 320, 400, "Continental", "Cafe Indigo", "non_veg", False),
    ("Mushroom Risotto",          "Creamy Italian risotto with wild mushrooms and truffle oil.", 280, 350, "Continental", "Dario", "veg", True),
    ("Caesar Salad",              "Romaine lettuce with Caesar dressing, croutons and parmesan.", 180, 220, "Continental", "Cafe Indigo", "veg", False),
    ("Club Sandwich",             "Triple-decker sandwich with chicken, egg, lettuce and tomato.", 200, 250, "Continental", "Cafe Peter", "non_veg", True),
    ("Chicken Steak",             "Grilled chicken breast with mushroom sauce and mashed potato.", 350, 450, "Continental", "Cafe Indigo", "non_veg", False),
    ("Veg Lasagne",               "Layered pasta with vegetables, béchamel and tomato sauce.", 260, 320, "Continental", "Dario", "veg", False),

    # ── STREET FOOD ──────────────────────────────────────────
    ("Pani Puri",                 "Crispy hollow puris filled with spiced water, potato and chickpeas.", 50, 70, "Street Food", "Cafe Durga", "veg", True),
    ("Bhel Puri",                 "Puffed rice mixed with vegetables, chutneys and sev.", 60, 80, "Street Food", "Cafe Durga", "veg", True),
    ("Sev Puri",                  "Crispy puris topped with potato, chutneys and sev.", 60, 80, "Street Food", "Cafe Durga", "veg", False),
    ("Dahi Puri",                 "Crispy puris filled with yogurt, chutneys and sev.", 70, 90, "Street Food", "Cafe Durga", "veg", False),
    ("Kanda Bhaji",               "Crispy onion fritters — Pune's favourite monsoon snack.", 60, 80, "Street Food", "Vaishali", "veg", True),
    ("Dabeli",                    "Spiced potato filling in a bun with pomegranate and peanuts.", 40, 60, "Street Food", "Cafe Durga", "veg", False),
    ("Ragda Pattice",             "Crispy potato patties topped with white pea curry and chutneys.", 80, 100, "Street Food", "Cafe Durga", "veg", True),
    ("Chicken Roll",              "Spiced chicken wrapped in a flaky paratha with onions and chutney.", 120, 150, "Street Food", "Bombay", "non_veg", True),

    # ── MOMOS ────────────────────────────────────────────────
    ("Steamed Veg Momos",         "Soft steamed dumplings stuffed with spiced vegetables.", 100, 130, "Momos", "Momo Station", "veg", True),
    ("Chicken Momos",             "Juicy chicken-filled steamed dumplings with spicy red chutney.", 120, 150, "Momos", "Momo Station", "non_veg", True),
    ("Fried Momos",               "Crispy fried dumplings with a crunchy exterior and soft filling.", 130, 160, "Momos", "Momo Station", "veg", False),
    ("Paneer Momos",              "Soft dumplings stuffed with spiced paneer and herbs.", 120, 150, "Momos", "Momo Station", "veg", False),
    ("Tandoori Momos",            "Momos marinated in spices and grilled in a tandoor.", 150, 190, "Momos", "Momo Station", "veg", True),
    ("Jhol Momos",                "Steamed momos served in a spicy Nepali broth.", 140, 180, "Momos", "Momo Station", "non_veg", False),

    # ── DESSERTS ─────────────────────────────────────────────
    ("Gulab Jamun",               "Soft milk-solid dumplings soaked in rose-flavoured sugar syrup.", 80, 100, "Desserts", "Chitale", "veg", True),
    ("Rasgulla",                  "Spongy cottage cheese balls in light sugar syrup.", 80, 100, "Desserts", "Chitale", "veg", False),
    ("Gajar Halwa",               "Slow-cooked carrot pudding with ghee, milk and dry fruits.", 100, 130, "Desserts", "Rajdhani", "veg", True),
    ("Shrikhand",                 "Creamy strained yogurt dessert with saffron and cardamom.", 90, 120, "Desserts", "Durvankur", "veg", True),
    ("Mastani",                   "Pune's iconic thick milkshake topped with ice cream and dry fruits.", 120, 150, "Desserts", "Sujata", "veg", True),
    ("Kulfi Falooda",             "Traditional Indian ice cream with falooda noodles and rose syrup.", 110, 140, "Desserts", "Sujata", "veg", True),
    ("Chocolate Lava Cake",       "Warm chocolate cake with a gooey molten centre, served with ice cream.", 160, 200, "Desserts", "Cafe Indigo", "veg", True),
    ("Basundi",                   "Rich thickened milk dessert with saffron, cardamom and dry fruits.", 100, 130, "Desserts", "Durvankur", "veg", False),
    ("Modak",                     "Sweet steamed dumplings stuffed with coconut and jaggery.", 80, 100, "Desserts", "Chitale", "veg", False),
    ("Jalebi",                    "Crispy spiral sweets soaked in saffron sugar syrup.", 60, 80, "Desserts", "Chitale", "veg", True),
    ("Shrewsbury Biscuits",       "Pune's famous buttery biscuits from Kayani Bakery.", 80, 100, "Desserts", "Kayani", "veg", True),
    ("Mawa Cake",                 "Soft and moist cake made with khoya, a Pune specialty.", 60, 80, "Desserts", "Kayani", "veg", True),

    # ── BEVERAGES ────────────────────────────────────────────
    ("Filter Coffee",             "Strong South Indian filter coffee with frothy milk.", 50, 70, "Beverages", "Poona Coffee", "veg", True),
    ("Masala Chai",               "Spiced Indian tea with ginger, cardamom and milk.", 30, 50, "Beverages", "Irani Cafe", "veg", True),
    ("Mango Lassi",               "Thick yogurt-based mango drink — refreshing and creamy.", 80, 100, "Beverages", "Dhaba", "veg", True),
    ("Fresh Lime Soda",           "Chilled lime juice with soda, salt or sugar.", 50, 70, "Beverages", "Vaishali", "veg", False),
    ("Sugarcane Juice",           "Fresh cold-pressed sugarcane juice with ginger and lemon.", 40, 60, "Beverages", "Cafe Durga", "veg", False),
    ("Cold Coffee",               "Chilled blended coffee with milk and ice cream.", 90, 120, "Beverages", "Cafe Mocha", "veg", True),
    ("Watermelon Juice",          "Fresh cold-pressed watermelon juice with mint.", 60, 80, "Beverages", "Vaishali", "veg", False),
    ("Badam Milk",                "Warm or cold almond milk with saffron and cardamom.", 80, 100, "Beverages", "Chitale", "veg", False),

    # ── THALI ────────────────────────────────────────────────
    ("Maharashtrian Thali",       "Complete Maharashtrian meal with dal, sabzi, bhakri, rice and dessert.", 200, 250, "Thali", "Durvankur", "veg", True),
    ("Rajasthani Thali",          "Unlimited Rajasthani thali with dal baati churma, gatte and more.", 280, 350, "Thali", "Rajdhani", "veg", True),
    ("Gujarati Thali",            "Unlimited Gujarati thali with rotli, dal, kadhi, sabzi and farsan.", 260, 320, "Thali", "Rajdhani", "veg", True),
    ("Non-Veg Thali",             "Complete non-veg meal with chicken curry, mutton, rice and bread.", 320, 400, "Thali", "Shalimar", "non_veg", False),
    ("South Indian Thali",        "Banana leaf meal with rice, sambar, rasam, curries and payasam.", 220, 280, "Thali", "Savya", "veg", True),

    # ── SEAFOOD ──────────────────────────────────────────────
    ("Bombil Fry",                "Crispy fried Bombay duck marinated in Maharashtrian spices.", 200, 260, "Seafood", "Zamu", "non_veg", True),
    ("Surmai Fry",                "Pan-fried kingfish with coastal spices and lemon.", 280, 350, "Seafood", "Zamu", "non_veg", True),
    ("Crab Masala",               "Fresh crab cooked in a spicy Goan masala.", 380, 480, "Seafood", "Zamu", "non_veg", False),
    ("Prawn Koliwada",            "Crispy fried prawns in Maharashtrian Koli-style spices.", 280, 350, "Seafood", "Zamu", "non_veg", True),
    ("Clam Sukka",                "Dry-style clams with freshly ground coastal spices.", 240, 300, "Seafood", "Zamu", "non_veg", False),

    # ── SOUPS ────────────────────────────────────────────────
    ("Tomato Soup",               "Classic creamy tomato soup with croutons and cream.", 90, 120, "Soups", "Cafe Peter", "veg", False),
    ("Chicken Sweet Corn Soup",   "Thick chicken and sweet corn soup with egg drops.", 110, 140, "Soups", "Mainland", "non_veg", True),
    ("Manchow Soup",              "Spicy Indo-Chinese soup with vegetables and crispy noodles.", 100, 130, "Soups", "Mainland", "veg", False),
    ("Mulligatawny Soup",         "Anglo-Indian lentil soup with coconut milk and spices.", 110, 140, "Soups", "Cafe Peter", "veg", False),
    ("Shorba",                    "Aromatic Mughlai-style lamb broth with whole spices.", 130, 160, "Soups", "Shalimar", "non_veg", False),

    # ── SWEETS ───────────────────────────────────────────────
    ("Kaju Katli",                "Diamond-shaped cashew fudge — a festive favourite.", 60, 80, "Sweets", "Chitale", "veg", True),
    ("Ladoo",                     "Round sweet balls made with besan, ghee and sugar.", 40, 60, "Sweets", "Chitale", "veg", True),
    ("Barfi",                     "Milk-based fudge with various flavours — plain, chocolate or pista.", 50, 70, "Sweets", "Chitale", "veg", False),
    ("Pedha",                     "Soft milk-solid sweets flavoured with cardamom and saffron.", 40, 60, "Sweets", "Chitale", "veg", True),
    ("Chakli",                    "Crispy spiral savoury snack made from rice flour.", 30, 50, "Sweets", "Chitale", "veg", False),
    ("Chivda",                    "Spiced flattened rice mix with peanuts and curry leaves.", 40, 60, "Sweets", "Chitale", "veg", False),
]

added = 0
skipped = 0

for row in items_data:
    name, desc, price, orig_price, cat_key, rest_part, food_type, is_bestseller = row

    category = cats.get(cat_key)
    if not category:
        print(f"  ⚠ Category not found: {cat_key}")
        continue

    restaurant = rest(rest_part)

    if Item.objects.filter(name=name).exists():
        skipped += 1
        continue

    Item.objects.create(
        name=name,
        description=desc,
        price=price,
        original_price=orig_price,
        category=category,
        restaurant=restaurant,
        food_type=food_type,
        is_bestseller=is_bestseller,
        is_available=True,
    )
    added += 1

print(f"\n✅ Items added  : {added}")
print(f"⏭  Skipped      : {skipped}")
print(f"📊 Total items  : {Item.objects.count()}")
print(f"📂 Categories   : {Category.objects.count()}")





ghsgdasfwes gsshwe 
hagwyub 
address hds 
