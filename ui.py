import streamlit as st
from PIL import Image

st.title("🖼️ Image Upload & Hide Uploader")

# Initialize session state variable
if "file_uploaded" not in st.session_state:
    st.session_state.file_uploaded = False

# Show uploader only if file is not uploaded
if not st.session_state.file_uploaded:
    uploaded_file = st.file_uploader(
        "Drag and drop file here\nLimit 200MB per file • PNG, JPEG, JPG",
        type=["png", "jpeg", "jpg"],
        label_visibility="visible"
    )

    # When file is uploaded, update session state
    if uploaded_file is not None:
        st.session_state.file_uploaded = True
        st.session_state.uploaded_file = uploaded_file
        st.rerun()
 # Immediately re-render without uploader

# After file is uploaded, show image and hide uploader
if st.session_state.file_uploaded:
    image = Image.open(st.session_state.uploaded_file)
    st.image(image, caption="✅ Uploaded Image", use_column_width=True)

    # Option to reset upload
     
