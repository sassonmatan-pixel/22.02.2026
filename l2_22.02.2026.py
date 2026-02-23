# function intruder
# print if there were intruder to the party (people not invited)
# i.e.
invited = {
    "Alice Thompson",
    "Marcus Chen",
    "Elena Rodriguez",
    "Julian Vance",
    "Sarah Jenkins",
    "Kofi Mensah",
    "Priya Sharma",
    "Oliver Sterling",
    "Naomi Wattson",
    "Liam O'Connor"
}
paritcipants = {
    "Silas Vance",
    "Julian Vance",
    "Sarah Jenkins",
    "Maeve O'Sullivan",
    "Kofi Mensah",
    "Cassian Thorne"
}


def intruders(invited, participant):
    no_invited_participants = participant - invited
    print(no_invited_participants)

intruders(invited, paritcipants)