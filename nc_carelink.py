import streamlit as st
import pandas as pd
import pydeck as pdk

# ---------- DATA ----------
data = [
    {"name":"Food Bank of Central & Eastern NC","category":"Food","address":"1924 Capital Blvd, Raleigh, NC 27604","phone":"9198750707","hours":"Mon–Fri 8am–5pm","description":"Provides free groceries for families in need.","lat":35.8053,"lng":-78.6214},
    {"name":"MANNA FoodBank","category":"Food","address":"627 Swannanoa River Rd, Asheville, NC 28805","phone":"8282993663","hours":"Mon–Fri 8am–4pm","description":"Emergency groceries and community support.","lat":35.5805,"lng":-82.5123},
    {"name":"Urban Ministries Durham","category":"Housing","address":"410 Liberty St, Durham, NC 27701","phone":"9196820538","hours":"24/7","description":"Emergency shelter and meals.","lat":35.9964,"lng":-78.8977},
    {"name":"Charlotte Men’s Shelter","category":"Housing","address":"3410 Statesville Ave, Charlotte, NC 28206","phone":"7043343187","hours":"24/7","description":"Homeless shelter and housing assistance.","lat":35.2630,"lng":-80.8463},
    {"name":"Raleigh Rescue Mission","category":"Housing","address":"314 E Hargett St, Raleigh, NC 27601","phone":"9198289014","hours":"24/7","description":"Emergency shelter and long-term support.","lat":35.7766,"lng":-78.6357},
    {"name":"Mental Health Crisis Line","category":"Mental Health","address":"Statewide","phone":"988","hours":"24/7","description":"Immediate crisis counseling and support.","lat":35.7796,"lng":-78.6382},
    {"name":"NC LME/MCO Crisis Services","category":"Mental Health","address":"Statewide","phone":"8005109132","hours":"24/7","description":"Connects people to local crisis teams.","lat":35.7796,"lng":-78.6382},
]

df = pd.DataFrame(data)

# ---------- APP ----------
st.set_page_config(page_title="NC CareLink", layout="wide")
st.title("🧠 NC CareLink – Find Local Help in North Carolina")

# ---------- AI-STYLE INPUT ----------
user_input = st.text_input("💬 Describe your need (e.g., 'I need food' or 'I lost my home'):")

# ---------- KEYWORD MAPPING ----------
def detect_category(text):
    text = text.lower()
    if any(word in text for word in ["food", "groceries", "meal", "hunger"]):
        return "Food"
    elif any(word in text for word in ["house", "shelter", "homeless", "rent", "eviction"]):
        return "Housing"
    elif any(word in text for word in ["mental", "health", "depression", "suicide", "crisis"]):
        return "Mental Health"
    else:
        return None  # if no keywords match

if user_input:
    category = detect_category(user_input)
    if category:
        filtered = df[df['category'] == category]
        st.info(f"Showing resources for **{category}** based on your input.")
    else:
        filtered = df.copy()
        st.warning("No specific category detected. Showing all resources.")
else:
    filtered = df.copy()
    st.info("Please type your need above to filter resources.")

# ---------- DISPLAY RESOURCE CARDS ----------
st.subheader("Available Resources")
for _, row in filtered.iterrows():
    st.markdown(f"### {row['name']}")
    st.write(f"📍 {row['address']}")
    st.write(f"⏰ {row['hours']}")
    st.write(f"☎️ {row['phone']}")
    st.write(row["description"])
    st.markdown("---")

# ---------- INTERACTIVE MAP ----------
st.subheader("Map of Resources")
mid = (filtered["lat"].mean(), filtered["lng"].mean())

layer = pdk.Layer(
    'ScatterplotLayer',
    data=filtered,
    get_position='[lng, lat]',
    get_color='[255, 0, 0, 160]',
    get_radius=200,
)

view = pdk.ViewState(
    longitude=mid[1],
    latitude=mid[0],
    zoom=7,
)

st.pydeck_chart(pdk.Deck(layers=[layer], initial_view_state=view))

# ---------- EMERGENCY CONTACTS ----------
st.markdown("### 🚨 Emergency Contacts")
st.write("📞 **Dial 211** for general help")
st.write("📞 **Dial 988** for mental health crises")
