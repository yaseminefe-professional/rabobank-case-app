# Rabobank Risk & Finance Case Simulator

Interactive companion to my selection day pitch.

## Run it on a Mac

1. Unzip the file, then in Terminal type `cd ` and drag the `rabobank_case_app` folder into the window, press Enter.
2. Install the packages (one time): `pip3 install -r requirements.txt`
3. Start the app: `streamlit run app.py` (or `python3 -m streamlit run app.py`)
4. It opens in your browser at http://localhost:8501

Keep the `.streamlit` folder next to `app.py`, because it holds the Rabobank colour theme.
Tip: collapse the sidebar (the « arrow) before presenting.

## Q2 flow

1. Step 1, risk map: walk through the strategic, financial and non financial risks (names from the case slides).
2. Step 2, the CFO view: three buttons, three lenses.
   * **① Base case:** all three lenses green. RAROC 11.3%, CET1 about 20%, IRRBB within limit, 90% verified.
   * **② Underpriced growth:** all three red. RAROC 5.8%, unhedged long tenors breach the IRRBB limit, 40% of the green book unverified. Capital still looks fine, which is the trap.
   * **③ Managed growth:** all three green again thanks to targeted discounts, risk sharing, hedging and strict verification.
