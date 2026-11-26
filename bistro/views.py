

# Create your views here.
from django.shortcuts import render

MENU_ITEMS = [
    {
        "name": "Tomato Basil Soup",
        "category": "Starter",
        "description": "Slow-cooked tomatoes with basil and cream.",
        "price": "₹220",
        "image": "photo-1547592180-85f173990554",
    },
    {
        "name": "Garden Bruschetta",
        "category": "Starter",
        "description": "Toasted bread topped with tomato, basil, and olive oil.",
        "price": "₹240",
        "image": "photo-1572695157366-5e585ab2b69f",
    },
    {
        "name": "Crispy Corn Bites",
        "category": "Starter",
        "description": "Golden corn bites with our house seasoning.",
        "price": "₹260",
        "image": "photo-1604908176997-125f25cc6f3d",
    },
    {
        "name": "Lemon Herb Pasta",
        "category": "Main Course",
        "description": "Pasta tossed with lemon, herbs, and parmesan.",
        "price": "₹420",
        "image": "photo-1473093295043-cdd812d0e601",
    },
    {
        "name": "Roasted Vegetable Bowl",
        "category": "Main Course",
        "description": "Seasonal vegetables, grains, greens, and tahini dressing.",
        "price": "₹390",
        "image": "photo-1512621776951-a57141f2eefd",
    },
    {
        "name": "Margherita Pizza",
        "category": "Main Course",
        "description": "Tomato, mozzarella, and fresh basil on a crisp base.",
        "price": "₹450",
        "image": "photo-1579751626657-72bc17010498",
    },
    {
        "name": "Grilled Paneer Plate",
        "category": "Main Course",
        "description": "Spiced paneer with grilled vegetables and mint yogurt.",
        "price": "₹430",
        "image": "photo-1603894584373-5ac82b2ae398",
    },
    {
        "name": "Garden Club Sandwich",
        "category": "Main Course",
        "description": "Toasted bread layered with vegetables and house sauce.",
        "price": "₹340",
        "image": "photo-1528735602780-2552fd46c7af",
    },
    {
        "name": "Chocolate Brownie",
        "category": "Dessert",
        "description": "Warm chocolate brownie served with vanilla ice cream.",
        "price": "₹250",
        "image": "photo-1606313564200-e75d5e30476c",
    },
    {
        "name": "Lemon Tart",
        "category": "Dessert",
        "description": "Buttery pastry with a bright lemon filling.",
        "price": "₹230",
        "image": "photo-1519915028121-7d3463d20b13",
    },
    {
        "name": "Berry Cheesecake",
        "category": "Dessert",
        "description": "Creamy cheesecake topped with seasonal berries.",
        "price": "₹280",
        "image": "photo-1533134242443-d4fd215305ad",
    },
    {
        "name": "Lemon Mint Cooler",
        "category": "Drink",
        "description": "Fresh lemon, mint, and sparkling water.",
        "price": "₹180",
        "image": "photo-1513558161293-c17daa1f6c69",
    },
]

TEAM = [
    {
        "name": "Aarav Mehta",
        "role": "Restaurant Manager",
        "image": "photo-1560250097-0b93528c311a",
    },
    {
        "name": "Mira Shah",
        "role": "Head Chef",
        "image": "photo-1580489944761-15a19d654956",
    },
    {
        "name": "Kabir Nair",
        "role": "Sous Chef",
        "image": "photo-1500648767791-00dcc994a43e",
    },
    {
        "name": "Anaya Rao",
        "role": "Guest Relations Lead",
        "image": "photo-1544005313-94ddf0286df2",
    },
    {
        "name": "Ishaan Kapoor",
        "role": "Events Coordinator",
        "image": "photo-1506794778202-cad84cf45f1d",
    },
    {
        "name": "Diya Menon",
        "role": "Operations Supervisor",
        "image": "photo-1551836022-d5d88e9218df",
    },
]


def home(request):
    return render(request, "bistro/home.html")


def menu(request):
    return render(request, "bistro/menu.html", {"items": MENU_ITEMS})


def administration(request):
    return render(request, "bistro/administration.html", {"team": TEAM})


def contact(request):
    return render(request, "bistro/contact.html")