import streamlit as st
from supabase_client import supabase  # make sure this initializes Supabase client

st.set_page_config(page_title="Todo Manager", page_icon="✅")

# ---- Session--------
if "user" not in st.session_state:
    st.session_state.user = None


# ---- Auth Functions -------

def login(email, password):
    """Login the user and store it in session state."""
    try:
        user = supabase.auth.sign_in_with_password({
            'email': email,
            'password': password
        })
        st.session_state.user = user.user
        st.success("✅ Login Successful")
    except Exception as e:
        print(e)
        st.error("❌ Invalid credentials")


def signup(email, password):
    """Sign up a new user."""
    try:
        supabase.auth.sign_up({
            'email': email,
            'password': password
        })
        st.success("✅ Account created successfully! Please login.")
    except Exception as e:
        print(e)
        st.error("❌ Email already exists or invalid.")


def logout():
    """Logout the user."""
    supabase.auth.sign_out()
    st.session_state.user = None
    st.success("👋 Logged out successfully!")


# ---- Main App -------
def main_app():
    user = st.session_state.user
    st.title(f"Welcome, {user.email} 👋")

    # Add task
    task = st.text_input("Enter a task", key="new_task")
    if st.button("Add Task"):
        if task:
            try:
                supabase.table('todos').insert({
                    "task": task,
                    "is_done": False,
                    "user_id": user.id
                }).execute()
                st.success("Task added successfully!")
                st.rerun()
            except Exception as e:
                st.error(f"Failed to add task: {e}")
        else:
            st.warning("Please enter a task.")

    # View tasks
    result = supabase.table('todos').select("*").eq("user_id", user.id).execute()
    if not result.data:
        st.info("No tasks yet. Add one above!")
    else:
        for i in result.data:
            col1, col2, col3 = st.columns([5, 1, 1])
            col1.write(f"{'✅' if i.get('is_done') else '❌'} {i.get('task')}")

        if col2.button("Done", key=f"done_{i['id']}"):
            supabase.table("todos").update({"is_done": True}).eq("id", i["id"]).execute()
            st.rerun()

        if col3.button("Delete", key=f"delete_{i['id']}"):
            supabase.table("todos").delete().eq("id", i["id"]).execute()
            st.rerun()

    st.button("Logout", on_click=logout)


# -------- Auth Screen --------
if not st.session_state.user:
    st.title("Todo Manager Login")
    tab1, tab2 = st.tabs(["Login", "Signup"])

    with tab1:
        email = st.text_input("Email", key="login_email")
        password = st.text_input("Password", type="password", key="login_password")
        if st.button("Login"):
            login(email, password)

    with tab2:
        email = st.text_input("Email", key="signup_email")
        password = st.text_input("Password", type="password", key="signup_password")
        if st.button("Signup"):
            signup(email, password)

else:
    main_app()
