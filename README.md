# Project #1: AI-assisted learning portfolio

This is the **incomplete student starter**, not a finished project.
Complete the TODO sections using the Project #1 guide and PROJECT_SPEC.md.

## Files
- app.py: supplied three-page navigation and incomplete page bodies.
- planner.py: fixed sample rates and two incomplete calculation functions.
- requirements.txt: Streamlit dependency declaration.
- test_planner.py: supplied checks; failures are expected before the functions are completed.
- PROJECT_SPEC.md: assignment rules; keep unchanged.

## Run in a Python-enabled Codespace
```sh
python -m pip install -r requirements.txt
python -m streamlit run app.py --server.address 0.0.0.0 --server.port 8501
```
Use the forwarded port 8501 to preview. The preview URL is not the final public deployment.
Run the calculation checks in another terminal:
```sh
python -m unittest -v test_planner.py
```

## App Purpose and Audience
This learning portfolio was created to showcase the skills I developed throughout my CIS211 course. The app is designed for students, instructors, and anyone iterested in learning about Python and Streamlit.
## App Pages
-Home: Introduces me and shows my skills, intrests, and goals.
-Coursework: Showcases two previous labs and explains what i learned from each assignment.
-Event Planner: Allows users to estimate the cost of a campus event, calculate discounts, and determine whether they are within their budget.
##Live Streamlit URL