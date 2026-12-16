# Project #1: AI-assisted learning portfolio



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
## Live Streamlit URL
https://cis211-project1-fiaixat2smw78s2bafxnd4.streamlit.app/coursework
## How to Run the App
Install the required packages using:
python -m pip install -r requirements.txt
Run the app using:
python -m streamlit run app.py
## Credits and AI Assistance
The starter files and project instructions were provided by Professor Jairam. I used ChatGPT to help me understand coding concepts, trouble shooting errors,and organzizing my project. I tested the app to make sure it worked correctly.
## Known Limitations
All events prices are fictional. The app does not book events, accept payments,or save customer records. AI was used as assistance during development, but does not required an AI subscription or API key to run.