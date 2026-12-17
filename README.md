# RAMA & CBHI Hub on Streamlit Community Cloud (free)

1. Create a free account at https://share.streamlit.io (sign in with GitHub).
2. Create a GitHub repository and upload these 3 files: app.py, hub.html, requirements.txt
3. On share.streamlit.io click "Create app" > "Deploy a public app from GitHub".
   - Repository: your repo | Branch: main | Main file path: app.py
   - Open "Advanced settings"... or "App URL" and type: rama-cbhi-hub
4. Deploy. Your link will be https://rama-cbhi-hub.streamlit.app
   (If the name is taken, try rama-cbhi-hub-rw. "&" and spaces are not allowed in the address.)

Run on your computer first:  pip install streamlit  then  streamlit run app.py

Note: data is stored in each person's own browser. Different people do not see each other's files
unless a shared database is added.
