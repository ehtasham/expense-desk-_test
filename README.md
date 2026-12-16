# Expense Desk

A small Streamlit app: add an expense, filter by category, see a chart, share the link as a QR code.
All the data is made up. There is no AI and no key, so it is safe to put online.

## Run it on your laptop

```bash
pip install -r requirements.txt
streamlit run app.py
```

## Put it online

1. Push this folder to its own **public** GitHub repo (`app.py` at the top level).
2. Go to share.streamlit.io, click **Create app**, then **Yup, I have an app**.
3. Pick the repo, branch `main`, main file path `app.py`, and an App URL.
4. **Advanced settings**: Python 3.12. No Secrets needed. **Deploy**.

## Good to know

- Expenses you add live in `st.session_state`: only you see them, and a reload starts again.
- If the app can't find a package, add it to `requirements.txt` and push.
