import streamlit as st
import requests
import pandas as pd

API_URL = "http://127.0.0.1:8000"

st.set_page_config(page_title="Library Management System", layout="wide")
st.title("📚 Library Management System")
st.markdown("Manage books, issue and return books easily.")

# Sidebar - Add Book
st.sidebar.header("Add New Book")
title = st.sidebar.text_input("Book Title")
author = st.sidebar.text_input("Author Name")
category = st.sidebar.selectbox("Category", ["Story", "Study", "Novel", "General", "Other"])

if st.sidebar.button("Add Book"):
    if title and author:
        requests.post(f"{API_URL}/add-book", params={"title": title, "author": author, "category": category})
        st.sidebar.success("Book Added Successfully!")
    else:
        st.sidebar.error("Please enter Title and Author")

# Search
search = st.text_input("🔍 Search Book by Title")

# Fetch books from FastAPI Backend
try:
    response = requests.get(f"{API_URL}/books").json()
    df = pd.DataFrame(response)
except:
    st.error("Backend is not running! Please run FastAPI first.")
    st.stop()

if not df.empty:
    if search:
        df = df[df["title"].str.contains(search, case=False, na=False)]

    total = len(df)
    available = len(df[df["status"] == "Available"])
    issued = len(df[df["status"] == "Issued"])

    col1, col2, col3 = st.columns(3)
    col1.metric("Total Books", total)
    col2.metric("Available Books", available)
    col3.metric("Issued Books", issued)

    st.subheader("All Books")
    st.dataframe(df, use_container_width=True)

    st.subheader("Manage Books")
    for _, row in df.iterrows():
        c1, c2, c3, c4 = st.columns([3, 2, 2, 1])
        c1.write(f"**{row['title']}** - {row['author']} ({row['status']})")
        if row["status"] == "Available":
            student = c2.text_input("Student Name", key=f"student_{row['id']}")
            if c3.button("Issue Book", key=f"issue_{row['id']}"):
                requests.post(f"{API_URL}/issue-book/{row['id']}", params={"student": student})
                st.rerun()
        else:
            c2.write(f"Issued to: {row['issued_to']}")
            if c3.button("Return Book", key=f"return_{row['id']}"):
                requests.post(f"{API_URL}/return-book/{row['id']}")
                st.rerun()
        if c4.button("🗑️", key=f"delete_{row['id']}"):
            requests.delete(f"{API_URL}/delete-book/{row['id']}")
            st.rerun()
else:
    st.info("No books found. Please add a new book.")