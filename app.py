# import streamlit as st
# from scraper import download_causelists_for
# from datetime import date
#
# st.set_page_config(page_title="eCourts Cause List Downloader", layout="centered")
# st.title("eCourts Cause List Downloader")
#
# st.markdown("""
# Enter the **exact** State / District / Court Complex names as displayed on:
# `https://services.ecourts.gov.in/ecourtindia_v6/?p=cause_list/`
#
# If you want all judges under a complex, leave Court Name empty or put `ALL`.
# """)
#
# state = st.text_input("State (exact visible text)")
# district = st.text_input("District (exact visible text)")
# complex_name = st.text_input("Court Complex (exact visible text)")
# court_name = st.text_input("Court Name (optional, exact visible text or leave blank for all)")
# dt = st.date_input("Cause list date", value=date.today())
#
# col1, col2 = st.columns(2)
# with col1:
#     headless = st.checkbox("Run browser headless (no UI)", value=False)
# with col2:
#     download_all = st.checkbox("Download all judges in complex (if court not provided)", value=True)
#
# if st.button("Download cause list(s)"):
#     if not state or not district or not complex_name:
#         st.error("Please provide State, District, and Court Complex (exact text).")
#     else:
#         st.info("Starting scraper — this will open a browser (unless headless checked). Please wait...")
#
#         try:
#             results = download_causelists_for(
#                 state_text=state.strip(),
#                 district_text=district.strip(),
#                 complex_text=complex_name.strip(),
#                 court_name=court_name.strip(),
#                 dt=dt.strftime("%d-%m-%Y"),
#                 headless=headless,
#                 download_all=download_all
#             )
#
#             st.success(f"Downloaded {len(results)} file(s) successfully!")
#             for fname in results:
#                 st.write(f"- {fname}")
#             st.info("Files are saved in the `downloads/` folder in the project directory.")
#
#         except Exception as e:
#             st.error(f"Error: {str(e)}")



import streamlit as st
from scraper import download_causelists_for
from datetime import date

st.set_page_config(page_title="eCourts Cause List Downloader", layout="centered")
st.title("eCourts Cause List Downloader")

st.markdown("""
Enter the **exact** State / District / Court Complex names as displayed on:
`https://services.ecourts.gov.in/ecourtindia_v6/?p=cause_list/`

If you want all judges under a complex, leave Court Name empty or put `ALL`.
""")

state = st.text_input("State (exact visible text)")
district = st.text_input("District (exact visible text)")
complex_name = st.text_input("Court Complex (exact visible text)")
court_name = st.text_input("Court Name (optional, exact visible text or leave blank for all)")
dt = st.date_input("Cause list date", value=date.today())

col1, col2 = st.columns(2)
with col1:
    headless = st.checkbox("Run browser headless (no UI)", value=False)
with col2:
    download_all = st.checkbox("Download all judges in complex (if court not provided)", value=True)

if st.button("Download cause list(s)"):
    if not state or not district or not complex_name:
        st.error("Please provide State, District, and Court Complex (exact text).")
    else:
        st.info("Starting scraper — this will open a browser (unless headless checked). Please wait...")
        try:
            results = download_causelists_for(
                state=state.strip(),
                district=district.strip(),
                complex_name=complex_name.strip(),
                court_name=court_name.strip(),
                date_str=dt.strftime("%d-%m-%Y"),
                headless=headless
            )
            if not results:
                st.warning("No files downloaded (maybe no cause list for that date).")
            else:
                st.success(f"Downloaded {len(results)} file(s).")
                for path in results:
                    st.write(path)
                st.info("Files saved in the `downloads/` folder.")
        except Exception as e:
            st.error(f"Error: {str(e)}")
