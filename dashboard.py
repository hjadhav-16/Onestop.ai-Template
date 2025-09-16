import streamlit as st
from utils.load import load_base64_image
from utils.load import load_config

# Demo Dashboard for Virtual Try-On
def demo_dashboard(_gettext):
    if 'generated' not in st.session_state:
        st.session_state['generated'] = []

    if 'past' not in st.session_state:
        st.session_state['past'] = []

    # Load config (kept for style compatibility)
    config_data = load_config("config.toml")

    # Define your image sets (replace filenames with your own images in ui_assets/images/)
    image_sets = [
        {
            "name": _gettext("Set 1"),
            "model_img": "ui_assets/images/model1.png",
            "accessory_imgs": [
                "ui_assets/images/acc1.png",
                "ui_assets/images/acc2.png"
            ],
            "result_img": "ui_assets/images/tryon1.png"
        },
        {
            "name": _gettext("Set 2"),
            "model_img": "ui_assets/images/model2.jpg",
            "accessory_imgs": [
                "ui_assets/images/acc3.jpg",
                "ui_assets/images/acc4.jpg"
            ],
            "result_img": "ui_assets/images/tryon2.jpg"
        },
        {
            "name": _gettext("Set 3"),
            "model_img": "ui_assets/images/model3.png",
            "accessory_imgs": [
                "ui_assets/images/acc5.png",
                "ui_assets/images/acc6.png",
                "ui_assets/images/acc7.png",
                "ui_assets/images/acc8.png"
            ],
            "result_img": "ui_assets/images/tryon3.png"
        },
        {
            "name": _gettext("Set 4"),
            "model_img": "ui_assets/images/model4.jpg",
            "accessory_imgs": [
                "ui_assets/images/acc9.jpg",
                "ui_assets/images/acc10.jpg",
                "ui_assets/images/acc11.jpg"
            ],
            "result_img": "ui_assets/images/tryon4.png"
        }
    ]

    with st.container():
        # Layout: result on left, selection + preview on right
        selection_column, result_column = st.columns((1, 1))

        with selection_column:
            title = _gettext('Select a Look')
            st.markdown(
                f"<div style='background-color: #E0FFFF; color: black; "
                f"padding: 10px; border-radius: 10px; text-align: center; "
                f"box-shadow: 2px 2px 5px #888888;'><b>{title}</b></div>",
                unsafe_allow_html=True
            )
            st.write("")

            selected_set = st.selectbox(
                _gettext("Choose a style to try on:"),
                [s["name"] for s in image_sets],
                key="tryon_select"
            )

            # Always show preview for selected set
            set_info = next((s for s in image_sets if s["name"] == selected_set), None)
            if set_info:
                st.markdown("### Preview")
                st.image(set_info["model_img"], caption="Model", width=200)
                if set_info["accessory_imgs"]:
                    cols = st.columns(len(set_info["accessory_imgs"]))
                    for idx, acc_img in enumerate(set_info["accessory_imgs"]):
                        with cols[idx]:
                            st.image(acc_img, caption=f"Accessory {idx+1}", width=200)

            # Center and enlarge the Generate button
            st.markdown("""
                <style>
                div.stButton > button {
                    width: 100%;
                    height: 50px;
                    font-size: 22px;
                    border-radius: 25px;
                    background-color: #0a4e8d;
                    color: white;
                    border: none;
                    margin-top: 20px;
                }
                div.stButton > button:hover {
                    background-color: #00008b;
                }
                </style>
            """, unsafe_allow_html=True)
            btn_col1, btn_col2, btn_col3 = st.columns([1,2,1])
            with btn_col2:
                if st.button(_gettext("Generate Try-On"), key="tryon_generate"):
                    st.session_state.text_value = selected_set

        with result_column:
            intro = _gettext('Welcome to the Virtual Try-On Demo!')
            st.markdown(
                f"<div style='background-color: #E0FFFF; color: black; "
                f"padding: 10px; border-radius: 10px; text-align: center; "
                f"box-shadow: 2px 2px 5px #888888;'><b>{intro}</b></div>",
                unsafe_allow_html=True
            )
            st.write("")
            

            # Show the selected try-on result
            if "text_value" in st.session_state and st.session_state["text_value"]:
                selected = st.session_state["text_value"]
                set_info = next((s for s in image_sets if s["name"] == selected), None)
                if set_info:
                    st.markdown("### Result")
                    st.image(set_info["result_img"], caption=_gettext(f"Result: {selected}"), width=500)

def use_sample_question(selected_question):
    st.session_state.text_value = selected_question