import streamlit as st
import pandas as pd
from sqlalchemy.orm import Session
from database import get_db_session, Lead, init_db
from google_places import search_places
from website_analyzer import analyze_website
from llm_scorer import score_lead

# Initialize DB
init_db()

st.set_page_config(page_title="AI Lead Generator", layout="wide")

st.title("🤖 AI-Powered Lead Generator")

# Sidebar
st.sidebar.header("Search Parameters")
niche_location = st.sidebar.text_input("Niche & Location", value="dentists in Austin TX")
search_button = st.sidebar.button("Search & Analyze")

# Filter Section
st.sidebar.markdown("---")
st.sidebar.header("Filter Leads")

session = get_db_session()

# Pre-fetch for filters
all_tags = [t[0] for t in session.query(Lead.service_tag).distinct() if t[0]]
all_statuses = [s[0] for s in session.query(Lead.status).distinct() if s[0]]

filter_tag = st.sidebar.multiselect("Service Tag", options=all_tags)
filter_status = st.sidebar.multiselect("Status", options=all_statuses)
filter_score = st.sidebar.slider("Minimum Score", 0, 100, 0)

# Main Execution
if search_button:
    if not niche_location:
        st.warning("Please enter a niche and location.")
    else:
        st.info(f"Searching for: {niche_location}")
        
        # 1. Fetch from Google Places
        with st.status("Querying Google Places API...", expanded=True) as status_box:
            st.write("Fetching local businesses...")
            places = search_places(niche_location)
            st.write(f"Found {len(places)} businesses.")
            
            for i, place in enumerate(places):
                # Check if already exists in DB
                existing_lead = session.query(Lead).filter(Lead.place_id == place["place_id"]).first()
                if existing_lead:
                    st.write(f"Skipping {place['name']} (already in DB)")
                    continue
                
                st.write(f"Analyzing {i+1}/{len(places)}: {place['name']}")
                
                # 2. Analyze Website
                website_url = place.get("website")
                analysis = analyze_website(website_url) if website_url else {"load_speed": None, "has_chat": False, "has_booking": False, "has_ecommerce": False}
                
                # Combine data for LLM
                lead_data = {**place, **analysis}
                
                # 3. LLM Scoring
                st.write(f"Scoring {place['name']} with AI...")
                scoring_result = score_lead(lead_data)
                
                # 4. Save to Database
                new_lead = Lead(
                    place_id=place["place_id"],
                    name=place["name"],
                    address=place["address"],
                    phone=place["phone"],
                    category=place["category"],
                    star_rating=place["star_rating"],
                    review_count=place["review_count"],
                    website=website_url,
                    maps_link=place["maps_link"],
                    mobile_friendly=True if analysis.get("load_speed") else False, # Simplified
                    load_speed=analysis.get("load_speed"),
                    has_chat=analysis.get("has_chat"),
                    has_booking=analysis.get("has_booking"),
                    has_ecommerce=analysis.get("has_ecommerce"),
                    service_tag=scoring_result["service_tag"],
                    score=scoring_result["score"],
                    pitch=scoring_result["pitch"],
                    status="Not Contacted"
                )
                session.add(new_lead)
                session.commit()
                
            status_box.update(label="Search & Analysis Complete!", state="complete", expanded=False)

st.markdown("### Lead Database")

# Query leads
query = session.query(Lead)
if filter_tag:
    query = query.filter(Lead.service_tag.in_(filter_tag))
if filter_status:
    query = query.filter(Lead.status.in_(filter_status))
if filter_score > 0:
    query = query.filter(Lead.score >= filter_score)

leads = query.all()

if not leads:
    st.info("No leads found. Run a search to populate the database.")
else:
    # Convert to dataframe for display
    df = pd.DataFrame([{
        "ID": lead.id,
        "Name": lead.name,
        "Score": lead.score,
        "Service": lead.service_tag,
        "Pitch": lead.pitch,
        "Status": lead.status,
        "Phone": lead.phone,
        "Website": lead.website,
        "Load Speed": lead.load_speed,
        "Chat": lead.has_chat,
        "Booking": lead.has_booking,
        "E-comm": lead.has_ecommerce,
        "Maps": lead.maps_link
    } for lead in leads])

    # Make only the Status column editable
    edited_df = st.data_editor(
        df,
        column_config={
            "Status": st.column_config.SelectboxColumn(
                "Status",
                help="Update outreach status",
                options=["Not Contacted", "Contacted", "Replied"],
                required=True,
            ),
            "Pitch": st.column_config.TextColumn(
                "Pitch",
                width="large",
            )
        },
        disabled=["ID", "Name", "Score", "Service", "Pitch", "Phone", "Website", "Load Speed", "Chat", "Booking", "E-comm", "Maps"],
        hide_index=True,
        use_container_width=True
    )
    
    # Sync edits back to DB
    # Find rows where status changed
    changes_made = False
    for i, row in edited_df.iterrows():
        lead_id = row["ID"]
        new_status = row["Status"]
        
        # Compare with original
        original_status = df.iloc[i]["Status"]
        if new_status != original_status:
            lead_to_update = session.query(Lead).filter(Lead.id == lead_id).first()
            if lead_to_update:
                lead_to_update.status = new_status
                changes_made = True
                
    if changes_made:
        session.commit()
        st.success("Database updated with new statuses!")

    # CSV Export
    csv = edited_df.to_csv(index=False).encode('utf-8')
    st.download_button(
        label="Download data as CSV",
        data=csv,
        file_name='leads_export.csv',
        mime='text/csv',
    )

session.close()
