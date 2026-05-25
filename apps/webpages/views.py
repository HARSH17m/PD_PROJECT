from django.shortcuts import render

# Create your views here.
TOOLS = [
    {
        "name": "Bill Generator",
        "desc": "Create and download professional invoices in seconds.",
        "icon": "receipt",           # maps to CSS icon class
        "category": "Finance",
        "url_name": "bill_generator",  # Django URL name for this tool
        "is_new": True,
    },
    {
        "name": "Expense Tracker",
        "desc": "Log, categorize and summarize your daily expenses.",
        "icon": "wallet",
        "category": "Finance",
        "url_name": "expense_tracker",
        "is_new": False,
    },
    {
        "name": "Task Timer",
        "desc": "Pomodoro-style timer to track time on any task.",
        "icon": "clock",
        "category": "Productivity",
        "url_name": "task_timer",
        "is_new": False,
    },
    # Add more tools here — the template handles the rest automatically
]

CATEGORIES = ["All"] + sorted(set(t["category"] for t in TOOLS))
# ──────────────────────────────────────────────────────────────

def home(request):
    category = request.GET.get("category", "All")
    query = request.GET.get("q", "").lower()

    filtered = [
        t for t in TOOLS
        if (category == "All" or t["category"] == category)
        and (query in t["name"].lower() or query in t["desc"].lower())
    ]

    return render(request, "webpages/home.html", {
        "tools": filtered,
        "categories": CATEGORIES,
        "active_category": category,
        "query": query,
        "total_tools": len(TOOLS),
    })

def expense_tracker(request):
    return render(request,"webpages/home.html")
def bill_generator(request):
    return render(request,"webpages/home.html")
def task_timer(request):
    return render(request,"webpages/home.html")

