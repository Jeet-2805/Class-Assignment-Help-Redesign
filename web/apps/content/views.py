from django.shortcuts import render

# Sample content.
SERVICES = [
    {"icon": "bi-journal-text", "title": "Assignment Guidance",
     "text": "Step-by-step help to understand your topic and structure your answer.", "price": 499},
    {"icon": "bi-spellcheck", "title": "Proofreading & Editing",
     "text": "Grammar, clarity and formatting checks for your drafts.", "price": 299},
    {"icon": "bi-easel", "title": "Presentation Design",
     "text": "Clean, well-organised slides for your class presentation.", "price": 599},
]

BENEFITS = [
    {"icon": "bi-clock-history", "title": "On-time delivery",
     "text": "We plan around your deadline so you are never rushed."},
    {"icon": "bi-shield-check", "title": "Private and secure",
     "text": "Your details and files are kept confidential."},
    {"icon": "bi-patch-check", "title": "Quality checked",
     "text": "Every piece of work is reviewed before it reaches you."},
    {"icon": "bi-headset", "title": "Friendly support",
     "text": "Questions about your order? Our team is here to help."},
]

STEPS = [
    {"icon": "bi-list-check", "title": "Choose a service",
     "text": "Browse the services and check the pricing."},
    {"icon": "bi-cloud-arrow-up", "title": "Upload requirements",
     "text": "Describe your assignment and attach your files."},
    {"icon": "bi-credit-card", "title": "Pay online",
     "text": "Confirm your order with a secure online payment."},
    {"icon": "bi-graph-up", "title": "Track progress",
     "text": "Follow the status of your request at any time."},
]

FAQS = [
    {"question": "How do I place an order?",
     "answer": "Create an account, choose a service, describe your assignment, attach your files and submit the order."},
    {"question": "How can I track my request?",
     "answer": "After you log in, your orders and their current status appear in your account."},
    {"question": "Can I pay online?",
     "answer": "Yes. Once your order is confirmed you can pay online through our payment page."},
]


def home(request):
    context = {
        "services": SERVICES,
        "benefits": BENEFITS,
        "steps": STEPS,
        "faqs": FAQS,
    }
    return render(request, "content/home.html", context)