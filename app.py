import streamlit as st
import requests
import pandas as pd

# --- Set Page ---
st.set_page_config(page_title="Job Search Assistant")

# --- Background Styling ---
def set_bg():
    st.markdown(
        """
        <style>
        .stApp {
            background-image: url("https://images.unsplash.com/photo-1504384308090-c894fdcc538d");
            background-size: cover;
            background-position: center;
            background-repeat: no-repeat;
            color: white;
        }
        div[data-testid="stSidebar"], .stTextInput, .stButton, .stCheckbox {
            background-color: rgba(255, 255, 255, 0.85) !important;
            border-radius: 10px;
            padding: 0.75rem;
        }
        .stMarkdown, .stSubheader, .stWarning, .stError {
            background-color: rgba(0, 0, 0, 0.5);
            padding: 1rem;
            border-radius: 10px;
        }
        .stTitle {
            text-align: center;
            color: white;
        }
        </style>
        """,
        unsafe_allow_html=True
    )

set_bg()

# --- Title ---
st.title("🔍 Job Search Assistant")

# --- Inputs ---
job = st.text_input("Enter Job Title", "Software Engineer")
location = st.text_input("Enter Location", "New York")
remote_only = st.checkbox("Remote jobs only")

# --- CSV download ---
job_results = []

# --- Button Click ---
if st.button("Search Jobs"):
    if job and location:
        url = "https://jsearch.p.rapidapi.com/search"
        query = {
            "query": f"{job} in {location}",
            "page": "1",
            "num_pages": "1"
        }
        if remote_only:
            query["remote_jobs_only"] = "true"

        headers = {
            "X-RapidAPI-Key": "126b95b449msheb3f822c8c7b2eap1723a5jsnd308dc7e267a",
            "X-RapidAPI-Host": "jsearch.p.rapidapi.com"
        }

        response = requests.get(url, headers=headers, params=query)

        if response.status_code == 200:
            jobs = response.json().get("data", [])
            if jobs:
                for job in jobs[:10]:
                    st.subheader(f"{job['job_title']} at {job['employer_name']}")
                    st.write(f"📍 {job.get('job_city', '')}, {job.get('job_country', '')}")
                    st.write(f"📝 {job.get('job_description', '')[:200]}...")
                    st.markdown(f"[👉 Apply Here]({job['job_apply_link']})", unsafe_allow_html=True)
                    st.write("---")
                    job_results.append({
                        "Job Title": job["job_title"],
                        "Company": job["employer_name"],
                        "Location": f"{job.get('job_city', '')}, {job.get('job_country', '')}",
                        "Apply Link": job["job_apply_link"]
                    })
            else:
                st.warning("No jobs found for this search.")
        else:
            st.error(f"Failed to fetch job data. Code: {response.status_code}")
            st.text(response.text)
    else:
        st.warning("Please fill in both fields.")

# --- Download Button ---
if job_results:
    df = pd.DataFrame(job_results)
    csv = df.to_csv(index=False).encode("utf-8")
    st.download_button("📥 Download Jobs as CSV", data=csv, file_name="job_results.csv", mime="text/csv")
