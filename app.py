import streamlit as st
import datetime
from hashlib import sha256

# ---------------- Blockchain Classes ----------------
class Block:
    def __init__(self, index, timestamp, data, previous_hash):
        self.index = index
        self.timestamp = timestamp
        self.data = data
        self.previous_hash = previous_hash
        self.hash = self.calculate_hash()

    def calculate_hash(self):
        value = str(self.index) + self.timestamp + str(self.data) + self.previous_hash
        return sha256(value.encode()).hexdigest()


class Blockchain:
    def __init__(self):
        self.chain = [self.create_genesis_block()]

    def create_genesis_block(self):
        return Block(0, str(datetime.datetime.now()), {"message": "Genesis Block"}, "0")

    def add_block(self, data):
        latest = self.chain[-1]
        new_block = Block(len(self.chain), str(datetime.datetime.now()), data, latest.hash)
        self.chain.append(new_block)

    def get_user_chain(self):
        return self.chain[1:]  # Skip Genesis Block


# ---------------- Initialize Blockchain in Session State ----------------
if "blood_chain" not in st.session_state:
    st.session_state.blood_chain = Blockchain()

blood_chain = st.session_state.blood_chain

# ---------------- Streamlit UI ----------------
st.set_page_config(page_title="Blood Donation Blockchain", page_icon="🩸", layout="centered")

st.title("🩸 Blood Donation Blockchain 🩸")
st.write("All donor details are securely stored. Use sidebar to add new records or view blockchain.")

menu = st.sidebar.radio("Navigation", ["Home", "Add Donor Record", "View Blockchain"])

# ---------------- Home ----------------
if menu == "Home":
    st.subheader("Welcome!")
    st.write("This app securely stores blood donor details using blockchain.")

# ---------------- Add Donor ----------------
elif menu == "Add Donor Record":
    st.subheader("Add Donor Information")
    with st.form("donor_form"):
        name = st.text_input("Donor Name")
        blood = st.text_input("Blood Group (e.g., A+, O-, B+)")
        city = st.text_input("City")
        submitted = st.form_submit_button("Add Record")

    if submitted:
        if name and blood and city:
            blood_chain.add_block({"name": name, "blood": blood, "city": city})
            st.success("✅ Donor Record Added Successfully!")
        else:
            st.warning("⚠ Please fill all fields.")

# ---------------- View Blockchain ----------------
elif menu == "View Blockchain":
    st.subheader("Donor Records")
    chain = blood_chain.get_user_chain()

    if not chain:
        st.info("No donor records added yet.")
    else:
        for block in chain:
            st.markdown(f"*Name:* {block.data['name']}")
            st.markdown(f"*Blood Group:* {block.data['blood']}")
            st.markdown(f"*City:* {block.data['city']}")
            st.markdown("---")