import streamlit as st
import json
import os
import re

# --- Configuration ---
CONTACTS_FILE = 'contacts.json'

# --- Data Handling Functions ---

@st.cache_resource # Use Streamlit caching for efficient data loading/saving
def load_contacts():
    """Load contacts from the JSON file."""
    if os.path.exists(CONTACTS_FILE):
        try:
            with open(CONTACTS_FILE, 'r') as file:
                return json.load(file)
        except json.JSONDecodeError:
            st.warning("Error reading contacts file. Starting with an empty contact list.")
            return {}
    return {}

def save_contacts(contacts):
    """Save contacts to the JSON file."""
    with open(CONTACTS_FILE, 'w') as file:
        json.dump(contacts, file, indent=4)

# --- Streamlit UI Functions ---

def add_contact_ui(contacts):
    """Streamlit interface to add a new contact."""
    st.header("Add a New Contact")
    with st.form(key='add_contact_form'):
        name = st.text_input("Enter contact name:").strip()
        number = st.text_input("Enter phone number (10 digits):").strip()
        email = st.text_input("Enter email address:").strip()
        submit_button = st.form_submit_button(label='Add Contact')

        if submit_button:
            # Validation
            if not name:
                st.error("Name cannot be empty.")
            elif not re.match(r'^\d{10}$', number):
                st.error("Error: Phone number must be exactly 10 digits.")
            else:
                contacts[name] = {'phone': number, 'email': email}
                save_contacts(contacts)
                st.success(f"Contact '{name}' added successfully!")
                st.cache_resource.clear() # Clear cache to force reload of contacts

def view_contacts_ui(contacts):
    """Streamlit interface to view all contacts."""
    st.header("View All Contacts")
    if not contacts:
        st.info("No contacts found.")
        return

    # Display contacts in a table format for better readability
    st.dataframe(contacts, use_container_width=True)


def delete_contact_ui(contacts):
    """Streamlit interface to delete a contact."""
    st.header("Delete a Contact")
    name_to_delete = st.text_input("Enter contact name to delete:").strip()
    
    if st.button("Delete Contact"):
        if name_to_delete in contacts:
            del contacts[name_to_delete]
            save_contacts(contacts)
            st.success(f"Contact '{name_to_delete}' deleted.")
            st.cache_resource.clear() # Clear cache to force reload
        else:
            st.error("Contact not found.")

def search_contact_ui(contacts):
    """Streamlit interface to search for a contact."""
    st.header("Search for a Contact")
    name_to_search = st.text_input("Enter contact name to search:").strip()
    
    if st.button("Search"):
        if name_to_search in contacts:
            info = contacts[name_to_search]
            st.success(f"Found Contact: **{name_to_search}**")
            st.json(info) # Display details nicely as JSON
        else:
            st.error("Contact not found.")

# --- Main Streamlit App Logic ---

def main():
    st.title("📞 Streamlit Contact Book App")

    # Load contacts globally
    contacts = load_contacts()

    # Use a sidebar for navigation
    st.sidebar.title("Menu")
    menu_choice = st.sidebar.radio("Go to", ["Add Contact", "View Contacts", "Search Contact", "Delete Contact"])

    if menu_choice == "Add Contact":
        add_contact_ui(contacts)
    elif menu_choice == "View Contacts":
        view_contacts_ui(contacts)
    elif menu_choice == "Delete Contact":
        delete_contact_ui(contacts)
    elif menu_choice == "Search Contact":
        search_contact_ui(contacts)

if __name__ == "__main__":
    main()
