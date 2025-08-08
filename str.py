import streamlit as st
import requests
st.title("🗑🚮 Waste Management ♻")
cam=st.camera_input("Capture an img")
img_byte = None
if cam:
    img_byte=cam.getvalue()
    st.image(img_byte,caption="bottle")
if img_byte:
    dic={"file":img_byte}
    res=requests.post("http://127.0.0.1:8000/predict",files=dic)
    response=res.json()
    st.write(response["predicted_type"])