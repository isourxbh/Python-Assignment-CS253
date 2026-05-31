# global variables
b_w = 50
i_w = 46

# center aligns the text
def c_align(text):
    if len(text) > i_w: # crops the text if it exceeds the width
        text = text[:i_w - 3] + "..."
    return f"* {text.center(i_w)} *"

# blank line
def b_line():
    return c_align("")

# function to generate invite
def generate_invites(guest_list, event_details):
    t_b = "*" * b_w
    invites = {}

    for guest in guest_list:
        card_lines = [
            t_b,
            c_align("Saraswati Puja Invitation"),
            c_align("Utkal Parishad, IIT Kanpur"),
            b_line(),
            c_align(f"Dear {guest['Name']},"),
            c_align(guest['Affiliation']),
            b_line(),
            c_align(f"Date: {event_details['Date']}"),
            c_align(f"Venue: {event_details['Venue']}"),
            c_align(f"Schedule: {event_details['Schedule']}"),
            t_b
        ]
        invites[guest['Email']] = "\n".join(card_lines)

    return invites

if __name__ == "__main__":
    guests = [
        {'Name': 'Aman', 'Affiliation': 'CSE Dept', 'Email': 'aman@iitk.ac.in'},
        {'Name': 'Dr. Very Long Name That Definitely Exceeds The Character Limit', 'Affiliation': 'Physics Dept', 'Email': 'dr.long@iitk.ac.in'}
    ]
    details = {'Date': 'Feb 14, 2026', 'Venue': 'Community Hall', 'Schedule': '10:00 AM'}

    for email, card in generate_invites(guests, details).items():
        print(f"Invite for {email}:\n{card}\n")
