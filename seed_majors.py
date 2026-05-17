from schools.models import School


data = {
    2: {
        "address": "Gimnazijska 2, Zrenjanin",
        "contact": "+381 23 566 022"
    },
    3: {
        "address": "Narodnog fronta 1, Zrenjanin",
        "contact": "+381 23 511 376"
    },
    4: {
        "address": "Stevice Jovanovića 50, Zrenjanin",
        "contact": "+381 23 561 277"
    },
    5: {
        "address": "Skerlićeva bb, Zrenjanin",
        "contact": "+381 23 561 584"
    },
    6: {
        "address": "Novosadska 2, Zrenjanin",
        "contact": "+381 23 533 270"
    },
    7: {
        "address": "Stevice Jovanovića 46, Zrenjanin",
        "contact": "+381 23 561 567"
    },
    8: {
        "address": "Petra Drapšina 1, Zrenjanin",
        "contact": "+381 23 560 123"
    },
    9: {
        "address": "Žarka Zrenjanina 1, Zrenjanin",
        "contact": "+381 23 561 890"
    },
}

for school_id, info in data.items():
    school = School.objects.get(id=school_id)
    school.address = info["address"]
    school.contact = info["contact"]
    school.save()

print("Done!")
