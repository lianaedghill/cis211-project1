"""CIS 211 Project #1: AI-assisted portfolio. Supplied navigation starter.
Run with: python -m streamlit run app.py
Keep the three navigation entries and the two function interfaces in planner.py.
"""
import streamlit as st
from planner import REFRESHMENT_PRICES, ROOM_FEES, calculate_event_cost, budget_balance

st.set_page_config(page_title="Learning Portfolio", layout="centered")


def home_page():
    st.title("Learning Portfolio")
    st.caption("Student demonstration. Use a fictional persona or a public alias.")
    # TODO 3: Add your introduction, a list of at least four skills displayed
    # with a loop, and a profile dictionary with three labeled key-value pairs.
    st.write("""Hi my name is Lee, and welcome to my learning portfolio! Throughout this course, I have learned different ways to use Python and create interactive apps. Coding was a little challenging at first, but it became easier as I continued to practice. I enjoyed seeing how the code I wrote came together to create something useful. This portfolio shows some of the work I completed and the skills I developed throughout the course. I hope to continue learning and becoming more confident with coding.""")

    st.subheader("My Skills")
    skills = ["Python", "Streamlit", "Problem Solving", "Data Organization"]
    for skill in skills:
        st.write("-" + skill)
    st.subheader("My Profile")
    profile = {
        "Name": "Lee",
        "Intrests": "Being the creator and owner of multiple businesses",
        "Goal": "Improve my coding skills"
    }
    for key, value in profile.items():
        st.write(f"{key}: {value}")

def coursework_page():
    st.title("Coursework Showcase")
    # TODO 4: Describe two earlier CIS 211 labs. Explain the purpose, relevant
    # Python/Streamlit concepts, and what YOU learned. Do not expose grades.
    st.subheader("Lab 4: Bakery Website.")
    st.write(""" In lab 4, I created a bakery website using Python and Streamlit. I used lists, dictionaries, and loops to display information about my backery and it's menu. This lab helped me understand how changing information in my code can update what appears on the website. I also learned how to organize information in a way that it is easy to read.""")

    st.subheader("Lab 5: Bakery Order Calculator")
    st.write(""" In lab 5, I worked on creating an interactive bakery order calculator. I used functions, dictionaries, and conditional statements to calculate prices, discounts, and delivery fees. I learned how to use Streamlit controls to allow customers to make different selections. This lab also helped me understand the importance of testing my code to make sure the calculations were correct.""")


def planner_page():
    st.title("Campus Event Budget Planner")
    st.caption("Fictional estimate only. No bookings, payments, or records are saved by this app.")
    # TODO 5: Add attendees, package, room, budget, and show-chart controls.
    # TODO 6: Call calculate_event_cost and budget_balance with current inputs.
    # TODO 7: Show the four cost amounts, remaining budget, and clear status.
    # TODO 8: Use a table and an optional chart of the two actual cost components.
    attendees = st.number_input("Number of attendees", min_value=1, max_value=200, value=1)
    package = st.selectbox("Refreshments package", list(REFRESHMENT_PRICES.keys()))
    room = st.selectbox("Room selection", list(ROOM_FEES.keys()))
    budget = st.number_input("Event budget ($)", min_value=0.0, max_value=2000.0, step=0.01)
    show_chart = st.checkbox("show cost chart")
    costs = calculate_event_cost(attendees, package, room)
    remaining = budget_balance(budget, costs["total"])

    st.subheader("Event Cost Summary")

    st.write(f"Subtotal: ${costs['subtotal']:.2f}")
    st.write(f"Discount: ${costs['discount']:.2f}")
    st.write(f"Room fee: ${costs['room_fee']:.2f}")
    st.write(f"Total cost: ${costs['total']:.2f}")
    st.write(f"Remaining budget: ${remaining:.2f}")

    if remaining >= 0:
        st.success("Your event is within budget!")
    else:
        st.error("Your event is over budget!")
    st.subheader("Cost Breakdown")

    cost_breakdown = {
        "Component": ["Refreshments after discount", "Room fee"],
        "Cost ($)": [costs["subtotal"] - costs["discount"], costs["room_fee"]]
    }

    st.table(cost_breakdown)

    if show_chart:
        st.bar_chart(cost_breakdown, x="Component", y="Cost ($)")
# Supplied navigation: these three callbacks are the app's three pages.
# You may change page content, but do not replace this with another framework.
nav = st.navigation([
    st.Page(home_page, title="Home", default=True),
    st.Page(coursework_page, title="Coursework", url_path="coursework"),
    st.Page(planner_page, title="Event Planner", url_path="planner"),
])
nav.run()
