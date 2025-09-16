# Importing required libraries

import streamlit as st
import streamlit.components.v1 as components
from streamlit_option_menu import option_menu


# import torch
import base64

# import logging
# import os
# import pickle
# import utils
from homepage_content import homepage_content, homepage_vf, contact_us, custom_footer
from dashboard import demo_dashboard


if "lang" not in st.session_state:
    st.session_state.lang = "en"

# TRANSLATE
# =============================================================================================================
import gettext

_gettext = gettext.gettext

try:
    localizator = gettext.translation(
        "base", localedir="locales", languages=[st.session_state.lang]
    )
    localizator.install()
    _gettext = localizator.gettext
except Exception as e:
    print("inside exception")
    print(e)
# =============================================================================================================

st.set_page_config(
    page_title="Virtual Try-On", layout="wide", page_icon="ui_assets/images/algo-logo.png"
)

with open("css/style.css") as f:
    st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)

def on_click_js(url):
    st.write("Redirecting")
    return f"""
        <script>
            var win = window.open('{url}', '_blank');
            win.focus();
        </script>
    """

def navbar():
    with open("ui_assets/images/algo-logo.png", "rb") as img_file:
        brand_image = base64.b64encode(img_file.read()).decode()

    app_name1 = _gettext("Applications Powered By Large Language Models")
    navbar1, navbar_lang = st.columns([0.92, 0.08])
    with navbar1:
        navbar_style = """
        <style>
        .navbar {
            display: flex;
            flex-direction: column;
            justify-content: space-between;
            align-items: center;
            padding: 1rem 2rem;
            background-color: #E1EDFA;
            border-radius: 5px;
        }
        @media (min-width: 768px) {
            .navbar {
            flex-direction: row;
            }
        }

        .navbar-item {
            display: flex;
            align-items: center;
        }
        .navbar-links-buttons {
            display: flex;
            gap: 1rem;
            align-items: center;
        }
        .navbar-links-buttons a {
            color: #263557;
            text-decoration: none;
        }
        .navbar-buttons a {
            text-decoration: none;
            color:white;
        }
        .navbar-title-logo {
            display: flex;
            align-items: center;
        }   
        .app-name {
            font-size: 1.5rem;
            font-weight: bold;
            margin-left: 1rem;
            padding: 0.5rem 0;
        }
        .navbar-tabs {
            display: flex;
            gap: 1rem;
        }
        .tab-item {
            font-size: 1rem;
            font-weight: bold;
            color: #263557;
            text-decoration: none;
        }
        .navbar-buttons {
            display: flex;
            gap: 1rem;
        }
        .button {
            color: white;
            background-color: #799BE6;
            border: none;
            border-radius: 4px;
            padding: 5px 10px;
            text-align: center;
            text-decoration: none;
            display: inline-block;
            font-size: 16px;
            margin: 4px 2px;
            cursor: pointer;
        }
        .lang-selector {
            padding: 5px;
            font-size: 1rem;
        }
        </style>
        """

        navbar_html = f"""
        <div class="navbar">
                <div class="navbar-title-logo">
                    <img src="data:image/png;base64,{brand_image}" width="70">
                    <h3 class="app-name">{app_name1}</h3>
                </div>
                <div class="navbar-links-buttons">
                    <div class = "navbar-buttons">
                        <button class="button">
                            <a href="https://apps.onestop.ai/llm-dashboard/" target="_blank">LLM Dashboard</a>
                        </button>
                    </div>
                </div>
        </div>
        """

        st.markdown(navbar_html + navbar_style, unsafe_allow_html=True)

    with navbar_lang:
        option = st.selectbox(
            label="Language Selector",
            options=("en", "ja"),
            label_visibility="collapsed",
            key="lang",
        )

    navbarJs = f"""
        <script>
        // Select first as navbar will be at top
        var navbar = window.parent.document.querySelector('div[data-testid="stHorizontalBlock"]');
        
        // Modify navbar column base style
        navbar.style.backgroundColor = '#E1EDFA';
        navbar.style.gap = 0;
        
        // Modify selectbox style
        var selectbox = navbar.children[1]
        
        // Second child is the selectbox
        selectbox.style.padding = '1.5rem 0.5rem';
        </script>
        """
    components.html(navbarJs, height=0, width=0)

navbar()

## FAQ Section
def FAQSection():
    faq_list = [
        {
            "question": "How does the virtual try-on work?",
            "answer": "Our virtual try-on uses AI-powered image processing to overlay accessories onto your uploaded photo.<br/>- Simply upload your picture and choose the accessory you want to try.<br/>- The system automatically adjusts size, angle, and position for a natural fit.<br/>- The final preview gives you a realistic look without any distortion.<br/>- This helps you decide before buying and saves time in physical trials.",
        },
        {
            "question": "Can I try multiple accessories at the same time?",
            "answer": "Yes, you can try multiple accessories together.<br/>- The system allows you to layer items like sunglasses, hats, and jewelry in one preview.<br/>- Accessories adjust individually for accurate placement.<br/>- You can remove or swap items anytime without re-uploading the photo.<br/>- This lets you experiment with different combinations to find your perfect style.",
        },
        {
            "question": "Is the virtual try-on preview realistic?",
            "answer": "Yes, our try-on provides a highly realistic preview.<br/>- The AI engine ensures accessories scale naturally with your photo.<br/>- It applies smart alignment so the items match your face or body position.<br/>- The system uses advanced fitting so accessories don’t look flat or distorted.<br/>- While it may not be 100% exact like a physical try-on, it gives a very close and reliable preview for decision-making.",
        },
    ]

    faq_styles = """
    <link rel="preconnect" href="https://fonts.googleapis.com">
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
    <link href="https://fonts.googleapis.com/css2?family=DM+Sans:ital,opsz,wght@0,9..40,100..1000;1,9..40,100..1000&display=swap" rel="stylesheet">
    <style>
    .faq-section {
        padding: 1rem 5vw;
    }
    .faq-section-title-div {
        display: flex;
        justify-content: center;
        align-items: center;
    }
    .faq-section-title {
        padding: 0.5rem 1rem;
        border-radius: 0.5rem;
        text-align: center;
        font-family: 'Poppins', sans-serif;
        font-size: 1.5rem;
        font-weight: 400;
        background-color: #799BE6;
        color: white;
    }
    .faq-section-questions-list {
        width: 75%;
        padding: 1rem 0;
        margin: 0 auto;
    }
    .faq-section-question-split {
        display: flex;
        align-items: start;
        padding: 1rem 0;
        border-bottom: 1px solid #789BE6;
    }
    .faq-section-question-answer {
        font-family: 'DM Sans', 'Poppins', sans-serif;
        flex-grow: 1;
    }
    .faq-section-question {
        margin: 0.5rem 0;
        font-size: 1.5rem;
        font-weight: 500;
        color: #789BE6;
    }
    .faq-section-answer {
        margin: 0.5rem 0;
        font-size: 1.25rem;
        color: #6F6C90;
        overflow: hidden;
        overflow-y: scroll;
    }
    .faq-section-question-dropdown {
        background-color: transparent;
        border: none;
        outline: none;
        cursor: pointer;
        padding: 0.5rem;
    }
    .faq-section-question-dropdown:hover {
        border: none;
        outline: none;
    }
    .faq-section-question-dropdown-img {
        width: 2rem;
    }
    </style>"""
    # Map over the FAQ list to generate the HTML
    faq_questions_html = ""
    for i in range(len(faq_list)):
        faq = faq_list[i]
        faq_questions_html += f"""<div class="faq-section-question-split">
            <div class="faq-section-question-answer">
                <div class="faq-section-question">
                {faq['question']}
                </div>
                <div id="faq-section-answer-{i}" class="faq-section-answer" style="max-height:0px;">
                {faq['answer']}
                </div>
            </div>
            <button id="faq-section-question-dropdown-{i}" class="faq-section-question-dropdown">
                <img
                class="faq-section-question-dropdown-img"
                alt="close"
                src="data:image/svg+xml;base64,PHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHdpZHRoPSIxZW0iIGhlaWdodD0iMWVtIiB2aWV3Qm94PSIwIDAgMjQgMjQiPjxwYXRoIGZpbGw9ImN1cnJlbnRDb2xvCiIgZD0iTTE4IDEyLjk5OGgtNXY1YTEgMSAwIDAgMS0yIDB2LTVINmExIDEgMCAwIDEgMC0yaDV2LTVhMSAxIDAgMCAxIDIgMHY1aDVhMSAxIDAgMCAxIDAgMiIvPjwvc3ZnPg=="
                />
            </button>
        </div>"""

    faq_html = f"""
    <div class="faq-section">
        <div class="faq-section-title-div">
            <div class="faq-section-title">Frequently Asked Questions</div>
        </div>
        <div class="faq-section-questions-list">
        {faq_questions_html}
        </div>
    </div>
    """

    faq_js = """
    <script>
    console.log('FAQ Section JS')
    const faqDropdownButtons = window.parent.document.querySelectorAll('.faq-section-question-dropdown');
    const faqAnswers = window.parent.document.querySelectorAll('.faq-section-answer');
    console.log(faqDropdownButtons);
    faqDropdownButtons.forEach((button, index) => {
        button.addEventListener('click', () => {
            console.log('clicked dropdown button {index}');
            const answer = faqAnswers[index];
            // Toggle the display of the answer
            console.log(answer.style.maxHeight, answer.style.maxHeight === '0px');
            if (answer.style.maxHeight === '0px') {
                answer.style.maxHeight = 'fit-content';
                button.children[0].src = 'data:image/svg+xml;base64,PHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHdpZHRoPSIxZW0iIGhlaWdodD0iMWVtIiB2aWV3Qm94PSIwIDAgMjQgMjQiPjxwYXRoIGZpbGw9ImN1cnJlbnRDb2xvciIgZD0iTTE4IDEyLjk5OEg2YTEgMSAwIDAgMSAwLTJoMTJhMSAxIDAgMCAxIDAgMiIvPjwvc3ZnPg==';
            } else {
                answer.style.maxHeight = '0px';
                button.children[0].src = 'data:image/svg+xml;base64,PHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHdpZHRoPSIxZW0iIGhlaWdodD0iMWVtIiB2aWV3Qm94PSIwIDAgMjQgMjQiPjxwYXRoIGZpbGw9ImN1cnJlbnRDb2xvCiIgZD0iTTE4IDEyLjk5OGgtNXY1YTEgMSAwIDAgMS0yIDB2LTVINmExIDEgMCAwIDEgMC0yaDV2LTVhMSAxIDAgMCAxIDIgMHY1aDVhMSAxIDAgMCAxIDAgMiIvPjwvc3ZnPg==';
            }
        });
    });
    </script>
    """

    st.markdown(
        faq_styles + faq_html,
        unsafe_allow_html=True,
    )
    components.html(faq_js, height=0, width=0)

# Initialize selected_tab in session state if not present
if "selected_tab" not in st.session_state:
    st.session_state.selected_tab = _gettext("Overview")

# Map tab names to indices
tab_names = [_gettext("Overview"), _gettext("Demo")]
tab_indices = {name: idx for idx, name in enumerate(tab_names)}

# Create the option_menu and respect selected_tab
selected_tab = option_menu(
    None,
    tab_names,
    icons=["house-fill", "arrow-up-circle-fill"],
    key="option_menu",
    menu_icon="cast",
    default_index=tab_indices.get(st.session_state.selected_tab, 0),  # Use selected_tab
    orientation="horizontal",
    styles={
        "container": {
            "padding": "0.01",
            "background-color": "#E1EDFA00",
        },
        "nav-link": {
            "font-size": "15px",
            "color": "grey",
            "text-align": "center",
            "margin": "0px",
            "--hover-color": "#E1EDFA",
            "--background-color": "grey",
            "background-color": "rgb(33 61 120 / 21%)",
        },
        "nav-link-selected": {"background-color": "#789BE600", "color": "#789BE6"},
    },
)

# Update session state with the current selection
st.session_state.selected_tab = selected_tab

# Modify the tab logic to use selected_tab
if st.session_state.selected_tab in [_gettext("Overview"), _gettext("概要")]:
    homepage_vf(_gettext)
    custom_footer(_gettext)

elif st.session_state.selected_tab in [_gettext("Demo"), _gettext("デモ")]:
    # Readjusting the styling for demo dashboard containers to get displayed as expected
    st.markdown(
        """
    <style>
        div[data-testid="column"]:nth-of-type(1)
        {
            align-items: center
        } 
        div[data-testid="column"]:nth-of-type(2)
        {
            text-align: start;
        } 
        div[data-testid="column"]:nth-of-type(3)
        {
            text-align: center;
        } 
    </style>
    """,
        unsafe_allow_html=True,
    )

    # Text content variables
    app_title_name = "Virtual Try-On"
    app_title_tagline = "A Virtual Try-On Assistant for all your fashion and styling needs!"
    readme_text = """
    Welcome to the Virtual Try-On App
    <br/>
    <br/>
    Discover how accessories look on you instantly with the power of AI. Upload your photo, select your favorite accessories, and preview your style in seconds.
    <br/>
    <br/>
    Here's how to get started:
    <br/>
    <br/>
    1. Select a style/look from the dropdown.
    <br/>
    2. Preview will be shown instantly.
    <br/>
    3. Click "Generate Try-On" to view the pre-generated result.
    <br/>
    4. This is a demo version. No real image generation is performed.
    <br/>
    <br/>
    Enjoy a personalized and fun styling experience without stepping into a store!
    """

    # App Title
    app_title_styles = """
    <link rel="preconnect" href="https://fonts.googleapis.com">
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
    <link href="https://fonts.googleapis.com/css2?family=Poppins:ital,wght@0,100;0,200;0,300;0,400;0,500;0,600;0,700;0,800;0,900;1,100;1,200;1,300;1,400;1,500;1,600;1,700;1,800;1,900&display=swap" rel="stylesheet">
     <style>
        .app-title-div {
            padding: 0;
            padding-bottom: 2vh;
            text-align: center;
            position: relative;
        }
        .app-title-button-link {
            text-decoration: none;
        }
        .app-title-button {
            position: absolute;
            background-color: white;
            display: grid;
            grid-auto-flow: column;
            align-items: center;
            border-radius: 0.375rem;
            padding-left: 0.5rem;
            padding-right: 0.5rem;
            padding-top: 0.25rem;
            padding-bottom: 0.25rem;
            border: 2px solid black;
        }
        .app-title-button:hover {
            background-color: #799BE6;
            color: white;
            border-color: #799BE6;
        }
        .app-title-button img {
            height: 1.5rem;
            margin: 0 0.25rem;
            padding: 0.25rem;
        }
        .app-title-button-back {
            top: 0;
            left: 0;
        }
        .app-title-button-readme {
            top: 0;
            right: 0;
        }
        .app-title-text {
            margin: 0.5rem 0;
            color: #1F2937;
            font-size: 1.875rem;
            font-weight: 700;
        }
        @media (min-width: 768px) {
            .app-title-text {
                padding: 0;
                font-size: 2.25rem;
            }
        }
        .app-title-subtext {
            margin: 0.5rem 0;
            color: #4B5563;
            font-size: 1rem;
        }
        @media (min-width: 768px) {
            .app-title-subtext {
                font-size: 1.125rem;
            }
        }
        .readme-dialog {
            z-index: -10;
            width: 70%;
            max-height: 60vh;
            margin-top: 20vh;
            overflow-y: auto;
            padding: 1rem;
            border: 2px solid #789BE6;
            transform: translate(0,-100%);
            transition: transform 1s;
            display: block;
            # flex-direction: column;
            # align-items: center;
            # justify-content: center;
        }
        .readme-dialog[open] {
            z-index: 10;
            transform: translate(0,0);
            pointer-events: inherit;
        }
        .readme-dialog::backdrop {
            background-color: rgba(0, 0, 0, 0.5);
        }
        .readme-dialog-text {
            padding: 1rem 2rem;
        }
        .readme-dialog-text * {
            font-family: 'Poppins', sans-serif;
            font-size: 1.1rem !important;
            font-weight: 400;
            line-height: 1.5rem;
        }
    </style>
    """
    app_title_html = f"""
    <div class="app-title-div">
        <a target="_self" href="/" class="app-title-button-link">
            <button class="app-title-button app-title-button-back">
                <img alt="" src="data:image/svg+xml;base64,PHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHdpZHRoPSIxZW0iIGhlaWdodD0iMWVtIiB2aWV3Qm94PSIwIDAgMTAyNCAxMDI0Ij48cGF0aCBmaWxsPSJjdXJyZW50Q29sb3IiIGQ9Ik0yMjQgNDgwWEgzMjMgMzIzIDAgMSAxIDAgNjQwSDIyNGEzMiAzMiAwIDAgMSAwLTY0Ii8+PHBhdGggZmlsbD0iY3VycmVudENvbG9yIiBkPSJtMjM3LjI0OCA1MTJsMjY1LjQwOCAyNjUuMzQ0YTMyIDMyIDAgMCAxLTQ1LjMxMiA0NS4zMTJsLTI4OC0yODhhMzIgMzIgMCAwIDEgMC00NS4zMTJsMjg4LTI4OGEzMiAzMiAwIDEgMSA0NS4zMTIgNDUuMzEyIl0+PC9zdmc+"/>
                <div>Back</div>
            </button>
        </a>
        <div class="app-title-text-div">
            <div class="app-title-text">{app_title_name}</div>
            <div class="app-title-subtext">{app_title_tagline}</div>
        </div>
        <button id="open-readme-dialog" class="app-title-button app-title-button-readme">
                <div>Readme</div>
                <img alt="" src="data:image/svg+xml;base64,PHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHdpZHRoPSIxZW0iIGhlaWdodD0iMWVtIiB2aWV3Qm94PSIwIDAgMjYgMjYiPjxwYXRoIGZpbGw9ImN1cnJlbnRDb2xvciIgZD0iTTQgMEMxLjc5NSAwIDAgMS43OTUgMCA0djE4YzAgMi4yMDUgMS43OTUgNCA0IDRoMTNjMS4wNjMgMCAyLjUzOS0xLjUzNSA0LjI1LTMuMjgxYy4yNC0uMjQ0LjQ3LS40NzMuNzE5LS43MTljLjI0Ni0uMjQ4LjUwNi0uNTEuNzUtLjc1QzI0LjQ2NiAxOS41MzggMjYgMTguMDYzIDI2IDE3VjRjMC0yLjIwNS0xLjc5NS00LTQtNHptMCAyaDE4YTIgMiAwIDAgMSAyIDJ2MTNjMCAuOTk1LTEuMDAyIDEtMiAxaC0zYy0uNTUxIDAtMSAuNDQ5LTEgMXYzLjA2M2MwIC44ODcuMDAyIDEuNzUzLS43MTkgMS45MzdINGEyIDIgMCAwIDEtMi0yVjRhMiAyIDAgMCAxIDItMm0yLjgxMyA2QTEuMDAxIDEuMDAxIDAgMCAwIDcgMTBoMTJhMSAxIDAgMSAwIDAtMkg3YTEgMSAwIDAgMC0uMDk0IDBhMS4wMDEgMS4wMDEgMCAwIDAtLjA5MyAwbTAgNUExLjAwMSAxLjAwMSAwIDAgMCA3IDE1aDEwYTEgMSAwIDEgMCAwLTJIN2ExIDEgMCAwIDAtLjA5NCAwYTEuMDAxIDEuMDAxIDAgMCAwLS4wOTMgMCIvPjwvc3ZnPg==" />
        </button>
    </div>
    """

    app_title_readme_html = f"""
    <dialog id="readme-dialog" class="readme-dialog">
    <div class="readme-dialog-text">
    {readme_text}
    </div>
    </dialog>
    """

    app_title_readme_js = """
        <script>
        const dialog = window.parent.document.getElementById('readme-dialog');
        
        dialog.addEventListener('click', function(event) {
            const rect = dialog.getBoundingClientRect();
            const isInDialog = (rect.top <= event.clientY && event.clientY <= rect.top + rect.height &&
            rect.left <= event.clientX && event.clientX <= rect.left + rect.width);
            if (!isInDialog) {
            dialog.close();
            }
        });

        const readmeButton = window.parent.document.getElementById('open-readme-dialog');
        readmeButton?.addEventListener('click', (event) => {
            dialog.showModal();
        });
        </script>
    """

    st.markdown(
        app_title_styles + app_title_html + app_title_readme_html,
        unsafe_allow_html=True,
    )
    components.html(app_title_readme_js, height=0, width=0)
    
    demo_dashboard(_gettext)
    st.write()
    FAQSection()
    custom_footer(_gettext)
    

    
elif st.session_state.selected_tab in [_gettext("Contact us"), _gettext("お問い合わせ")]:
    contact_us(_gettext)
    st.markdown("<br><br><br><br><br><br><br><br><br>", unsafe_allow_html=True)
    custom_footer(_gettext)