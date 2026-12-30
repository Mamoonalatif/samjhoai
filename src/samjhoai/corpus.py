"""SYNTHETIC customer messages written by the author. No real customer data.

Each intent has many phrasings; the evaluation trains on half of them and tests on the other half.
"{id}" is replaced by an order number.
"""
INTENTS = ("order_status", "cancel_order", "refund", "complaint", "policy", "handover")
NEEDS_ORDER = ("order_status", "cancel_order", "refund")

TEMPLATES = {
    "order_status": [
        "mera order {id} kahan hai", "order {id} kab tak aye ga", "{id} ka status bata dein",
        "where is my order {id}", "order {id} abhi tak nahi mila", "please track order {id}",
        "parcel {id} kab pohanchega", "is order {id} shipped yet", "bhai {id} wala order kidhar hai",
        "mujhe order {id} ki update chahiye", "when will {id} arrive", "{id} dispatch hua ya nahi",
    ],
    "cancel_order": [
        "order {id} cancel kar dein", "mujhe {id} nahi chahiye cancel karo", "please cancel order {id}",
        "{id} wala order band kar do", "i want to cancel {id}", "order {id} rok dein please",
        "galti se order ho gaya {id} cancel krdo", "cancel my order {id} now", "{id} mat bhejna",
        "mera order {id} khatam kar dein", "do not ship {id}, cancel it",
        "order {id} wapas le lo abhi ship na ho",
    ],
    "refund": [
        "mujhe order {id} ke paise wapas chahiye", "refund for order {id} please", "{id} ka refund kar dein",
        "i want my money back for {id}", "order {id} ki raqam lautao", "please refund {id}",
        "paise wapis karo order {id}", "{id} ke pesay kab wapas milenge mujhe chahiye",
        "return my payment for order {id}", "order {id} refund karwana hai", "money back chahiye {id} ka",
        "{id} kharab nikla paise wapas do",
    ],
    "complaint": [
        "parcel toota hua mila", "aap ki service bohat kharab hai", "i received the wrong item",
        "cheez kharab nikli hai shikayat darj karein", "rider ne badtameezi ki", "the box was damaged",
        "galat size bhej diya aap ne", "i want to file a complaint", "quality bilkul bekar hai",
        "item missing tha parcel mein", "very bad experience with your shop", "mujhe shikayat karni hai",
    ],
    "policy": [
        "return policy kya hai", "delivery kitne din mein hoti hai", "do you accept cash on delivery",
        "warranty kitni hai", "what are the delivery charges", "wapsi ka tareeqa kya hai",
        "can i pay by card", "refund kitne din mein milta hai", "sale wali cheez return hoti hai",
        "is delivery free", "payment kaise kar sakte hain", "electronics par warranty milti hai",
    ],
    "handover": [
        "manager se baat karwao", "i want to talk to a human", "mera account hack ho gaya hai",
        "kya aap ke paas job hai", "aaj mausam kaisa hai", "order {id} cancel mat karna",
        "refund nahi chahiye bas exchange kar dein {id}", "change the address for order {id}",
        "kal shaadi hai kuch karo", "i will take legal action", "mera password bhool gaya",
        "do not cancel {id}, just checking something else",
    ],
}
