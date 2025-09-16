import streamlit as st
import base64
from utils.load import load_base64_image
import streamlit.components.v1 as components

#from utils.load import load_lottiefile
from utils.design_utils import create_featurecard, create_specific_feature
from utils.load import load_base64_image

def homepage_content(_gettext):

    #-------App name-----------------------
    with st.container():
            
        base64_image= load_base64_image("ui_assets/images/hc_background.jpg")    
        background_image = f"data:image/jpeg;base64,{base64_image}"
        
        title = _gettext("Virtual Try-On")
        sub = _gettext("A Virtual Try-On Assistant for all your fashion and styling needs!")
        subhead = _gettext("Powered by Large Language Models (LLM)")

        col1,col2,col3 = st.columns((1,3,1))
        with col2:
            pass 
        st.markdown(
                f"""
                <div class="background1">
                <div class="title" style="font-size: 60px; font-weight: bold; color: #6495ED;text-shadow: 2px 2px 4px #000000;">{title} </div>
                <div class="title" style="font-size: 30px; font-weight: bold; color: #FFFFFF;text-shadow: 2px 2px 4px #000000;"> {sub} </div>
                <div class="subtitle" style="font-size: 20px; font-weight: bold; color: #FFFFFF;text-shadow: 2px 2px 6px #000000;">{subhead} </div>
                </div>
                <style>
                    .background1{{
                        background-image: url({background_image});
                        background-size: cover;  /* Ensure the image covers the entire container */
                        background-position: cover; /*background-position: cover; Center the image horizontally and vertically */
                        
                        
                        height: 50vh;
                        display: flex;
                        flex-direction: column;
                        justify-content: center;
                        align-items: center; 
                         
                     }} 
                <style>  
                """,unsafe_allow_html=True)
        
        

        st.write("---")


   #------------Explicit Feature Description----------------------

    #-----------contact us section-------------------------
    
        
        
    with st.container():
            contact = _gettext("For more information please contact us at")
            st.markdown(f"""
                        <div class='appDescriptioncontainer'>
                        <h4 style="text-align:center;
                                    color: #635F5F;
                                    font-size:20px;
                                    font-weight:normal;
                                    ">
                            {contact}
                            <a href="mailto:info@algoanalytics.com" style="color: #789be6;">info@algoanalytics.com</a>
                        </h4>
                        </div>
                        """, unsafe_allow_html=True)

def image_to_base64(image_path):
    with open(image_path, "rb") as img_file:
        return base64.b64encode(img_file.read()).decode()
    
def homepage_vf(_gettext):
    import streamlit as st
    import base64

    # --- Title Section ---
    st.markdown("""
    <style>
    .main-title {
        font-size: 70px;
        font-weight: 900;
        color: #4169E1;
        text-align: center;
        margin-top: 10px;
        margin-bottom: 0px;
        letter-spacing: 2px;
        text-shadow: 2px 2px 8px #00000055;
        font-family: 'Poppins', 'Arial', sans-serif;
    }
    .subtitle {
        font-size: 28px;
        font-weight: 600;
        color: #222;
        text-align: center;
        margin-bottom: 0px;
        margin-top: 0px;
        font-family: 'Poppins', 'Arial', sans-serif;
    }
    .poweredby {
        font-size: 18px;
        font-weight: 400;
        color: #4682B4;
        text-align: center;
        margin-bottom: 30px;
        font-family: 'Poppins', 'Arial', sans-serif;
    }
    </style>
    """, unsafe_allow_html=True)

    st.markdown(f"<div class='main-title'> Virtual Try-On</div>", unsafe_allow_html=True)
    st.markdown(f"<div class='subtitle'>A Virtual Try-On Assistant for all your fashion and styling needs!</div>", unsafe_allow_html=True)
    st.markdown(f"<div class='poweredby'>Powered by Large Language Models (LLM)</div>", unsafe_allow_html=True)
    st.write("---")

    # --- Try Demo Button (centered on screen) ---
    st.markdown("""
    <style>
    .center-btn-outer {
        width: 100vw;
        display: flex;
        justify-content: center;
        align-items: center;
        margin-bottom: 30px;
        margin-top: 10px;
    }
    div.stButton > button {
        width: 220px;
        height: 50px;
        font-size: 22px;
        border-radius: 25px;
        background-color: #0a4e8d;
        color: white;
        border: none;
        margin-top: 10px;
    }
    div.stButton > button:hover {
        background-color: #00008b;
    }
    </style>
    """, unsafe_allow_html=True)

    # Center with columns
    col1, col2, col3 = st.columns([2,1.7,1])
    with col2:
        if st.button(_gettext("Try Demo"), key="demo_button"):
            st.session_state.selected_tab = "Demo"
            st.experimental_rerun()


    # --- Flowchart Section ---
    icon_paths = [
        "ui_assets/images/icon1.png",
        "ui_assets/images/icon2.png",
        "ui_assets/images/icon3.jpeg",
        "ui_assets/images/icon4.png",
        "ui_assets/images/icon5.png"
    ]
    def image_to_base64(image_path):
        with open(image_path, "rb") as img_file:
            return base64.b64encode(img_file.read()).decode()
    icon_base64 = [image_to_base64(path) for path in icon_paths]

    # Highlighted text for each box
    steps = [
        {
            "icon": icon_base64[0],
            "text": " <b>Upload a clear photo</b> of yourself using the upload option on the right."
        },
        {
            "icon": icon_base64[1],
            "text": "Browse and <b>select the accessories</b> you’d like to try on (e.g., glasses, hats, jewelry)."
        },
        {
            "icon": icon_base64[2],
            "text": "<b>Click</b> on the <b>'Try On'</b> button to generate a realistic preview."
        },
        {
            "icon": icon_base64[3],
            "text": "<b>Experiment</b> with <b>different combinations</b> by adding or removing accessories as you like."
        },
        {
            "icon": icon_base64[4],
            "text": "<b>Save</b> or <b>share</b> your favorite looks directly from the app."
        }
    ]

    st.markdown("""
    <style>
    .flowchart-container {
        display: flex;
        flex-wrap: wrap;
        justify-content: center;
        align-items: center;
        gap: 0px;
        margin-bottom: 40px;
        margin-top: 30px;
    }
    .flow-step {
        background: linear-gradient(135deg, #e3f0ff 60%, #f4f8ff 100%);
        border-radius: 18px;
        box-shadow: 0 4px 16px rgba(100,149,237,0.10);
        padding: 22px 18px 22px 18px;
        min-width: 220px;
        max-width: 260px;
        font-size: 17px;
        color: #222;
        font-family: 'Poppins', sans-serif;
        border-left: 7px solid #4169E1;
        display: flex;
        flex-direction: column;
        align-items: center;
        margin-bottom: 0px;
        position: relative;
        transition: box-shadow 0.2s;
        margin-right: 0px;
    }
    .flow-step img {
        width: 100px;
        height: 100px;
        margin-bottom: 10px;
    }
    .flow-arrow {
        font-size: 40px;
        color: #4169E1;
        margin: 0 10px;
        vertical-align: middle;
        margin-bottom: 30px;
    }
    .highlight {
        background: #ffe066;
        color: #222;
        font-weight: bold;
        padding: 2px 6px;
        border-radius: 6px;
        box-shadow: 0 2px 8px #ffe06655;
    }
    @media (max-width: 900px) {
        .flowchart-container {
            flex-direction: column;
            gap: 0px;
        }
        .flow-arrow {
            transform: rotate(90deg);
            margin: 10px 0;
        }
    }
    </style>
    """, unsafe_allow_html=True)

    flow_html = '<div class="flowchart-container">'
    for i, step in enumerate(steps):
        flow_html += f"""
        <div class="flow-step">
            <img src="data:image/png;base64,{step['icon']}" alt="icon"/>
            <div>{step['text']}</div>
        </div>
        """
        if i < len(steps) - 1:
            flow_html += '<span class="flow-arrow">&#8594;</span>'  # Unicode right arrow
    flow_html += '</div>'

    st.markdown(flow_html, unsafe_allow_html=True)
def contact_us(_gettext):
    col1, col2, col3 = st.columns(3)

    #Address
    address_title = _gettext("Address")
    address = _gettext("""Alacrity India Innovation Centre, Ideas to Impacts Building.
                \nPallod Farm Lane 3, \n\n Near Vijay Sales, \n\n Baner Road, Pune - 411045""")
    col1.markdown(f"<h3>{address_title}</h3>", unsafe_allow_html=True)
    col1.info(address)

    # Email
    email_title = _gettext("Email")
    email_id = _gettext("info@algoanalytics.com")
    col2.markdown(f"<h3 style='text-align: left;'>{email_title}</h3>", unsafe_allow_html=True)
    col2.warning(email_id)

    # Load base64 images
    twitter_image = load_base64_image("ui_assets/images/twitter-x-logo-png.png")
    ig_image = load_base64_image("ui_assets/images/instagram-logo-transparent.png")
    linked_in_image = load_base64_image("ui_assets/images/linkedin-logo-transparent.png")
    fb_image = load_base64_image("ui_assets/images/facebook-logo-png.png")

    # Social Media Links with added space
    twitter_tag = f"<img src='data:image/png;base64,{twitter_image}' width='50' style='margin-right: 10px;'>"
    ig_tag = f"<img src='data:image/png;base64,{ig_image}' width='50' style='margin-right: 10px;'>"
    linked_in_tag = f"<img src='data:image/png;base64,{linked_in_image}' width='50' style='margin-right: 10px;'>"
    fb_tag = f"<img src='data:image/png;base64,{fb_image}' width='50' style='margin-right: 10px;'>"

    social_media_links = f"""
    <div style="text-align: left;">
        <a href="https://twitter.com/AlgoanalyticsIn" target="_blank" rel="noopener noreferrer">{twitter_tag}</a>
        <a href="https://www.linkedin.com/company/algoanalytics/" target="_blank" rel="noopener noreferrer">{linked_in_tag}</a>
        <a href="https://www.facebook.com/Algoanalytics-1861931557423786" target="_blank" rel="noopener noreferrer">{fb_tag}</a>
        <a href="https://instagram.com/algoanalyticsin?igshid=OGQ5ZDc2ODk2ZA==" target="_blank" rel="noopener noreferrer">{ig_tag}</a>
    </div>
    """

    # Social Presence
    sm_title = _gettext("Social Presence")
    col3.markdown(f"<h3 style='text-align: left;'>{sm_title}</h3>", unsafe_allow_html=True)
    col3.markdown(social_media_links, unsafe_allow_html=True)
    
    
    

def custom_footer(_gettext):

    # Load base64 images
    company_logo_base64 = load_base64_image("ui_assets/images/AlgoAnalytics_Logo.png")
    ig_image = load_base64_image("ui_assets/images/instagram-logo-transparent.png")
    linked_in_image = load_base64_image("ui_assets/images/linkedin-logo-transparent.png")
    fb_image = load_base64_image("ui_assets/images/facebook-logo-png.png")


    st.markdown("---")
    footer_html_styles = """
    <style>
    body {
         /* Ensure the body is relatively positioned */
        margin-bottom: 0px; /* Adjust this value to match the desired footer height */
    }
    .footer-container {
        position: absolute;
        bottom: 5000;
        width: 100%;
        margin-bottom: 10px; /* Adjust this value to move the footer up */
        background-color: #f9f9f9;
        color: #6c757d;
        font-family: 'Arial', sans-serif;
        display: flex;
        justify-content: space-between;
        align-items: center;
        font-size: 11px;
        border-bottom: 1px solid #d3d3d3;
    }

    .footer {
        width: 100%;
        background-color: #789be6;
        color: white;
        display: grid;
        grid-template-columns: repeat(1, 1fr);
        gap: 2rem;
        padding: 3rem 2rem;
      }

    .contact-section {
        display: flex;
        flex-direction: column;
        text-align: center;
        align-items: center;
      }

      .contact-text {
        font-size: 1.5rem;
        line-height: 1.5rem;
        margin-bottom: 1.5rem;
        max-width: 700px;
      }

      

      .contact-address {
        font-size: 0.875rem;
        line-height: 1.25rem;
      }

      .links-section {
        margin-top: 2rem;
        display: flex;
        flex-direction: column;
        align-items: center;
        gap: 2rem;
      }

      .social-button {
        background-color: white;
        border: none;
        border-radius: 0.3rem;
        padding: 0.5rem 1.25rem;
        color: black;
        display: inline-flex;
        align-items: center;
        font-size: 1rem;
        line-height: 1.5rem;
      }

      .social-button img {
        height: 1rem;
        width: 1rem;
        margin-left: 0.5rem;
      }

      .text-links {
        font-size: 0.875rem;
        line-height: 1.25rem;
        text-align: center;
      }

      .text-links a {
        display: block;
        margin-top: 0.5rem;
        color: inherit;
        text-decoration: inherit;
      }

      .social-links {
        display: flex;
        align-items: center;
        gap: 1rem;
        justify-content: center;
      }
      .social-links a {
        padding: 0.15rem;
        border-radius: 1rem;
        background-color: white;
      }
      .social-links a img {
        height: 2rem;
        width: 2rem;
        margin: 0.5rem;
      }

      .bottom-section {
        display: flex;
        flex-direction: column;
        align-items: center;
        border-top: 1px solid black;
        grid-column: 1 / -1;
        padding: 0.5rem;
      }

      .bottom-section a {
        text-decoration: none !important;
      }

      .logo-link {
        display: flex;
        align-items: center;
        gap: 1rem;
        text-decoration: none;
        color: inherit;
      }

      .logo {
        height: 4rem;
        width: 4rem;
      }

      .company-name {
        color: white;
        text-decoration: none;
        font-size: 1.125rem;
        line-height: 1.75rem;
      }

      .copyright-info {
        display: flex;
        align-items: center;
        gap: 2rem;
        margin-left: auto;
        font-size: 0.75rem;
        line-height: 1rem;
      }

      .copyright-info a {
        color: inherit;
        text-decoration: none;
      }

      @media (min-width: 768px) {
        .footer {
          grid-template-columns: repeat(2, 1fr);
          padding: 2rem 5rem;
        }
        .contact-section {
          text-align: left;
          align-items: flex-start;
        }
        .contact-text {
          font-size: 1.75rem;
          line-height: 2.5rem;
        }
        .contact-address {
          font-size: 1rem;
          line-height: 1.5rem;
        }
        .links-section {
          flex-direction: row;
          align-items: flex-end;
        }
        .text-links {
          text-align: left;
          font-size: 1rem;
          line-height: 1.5rem;
        }
        .text-links {
          text-align: left;
          font-size: 1rem;
          line-height: 1.5rem;
        }
        .bottom-section {
          flex-direction: row;
          justify-content: space-between;
          align-items: center;
        }
        .company-name {
          font-size: 1.25rem;
        }
        .copyright-info {
          font-size: 0.875rem;
          line-height: 1.25rem;
        }
      }
    </style>
    """
    footer_html_body = f"""
    <div style = "margin-bottom: 0; margin-top:0;"class="footer-container">
    <div class="footer">
        <div class="contact-section">
            <div class="contact-text">
                    Let's Connect!
                    <br />
                    We'd love to hear from you.
            </div>
            <div class="social-links">
            <a
              href="https://www.facebook.com/people/Algoanalytics/100069650841271/"
              target="_blank"
              aria-label="Facebook"
            >
             <img src='data:image/png;base64,{fb_image}'/>
            </a>
            <a
              href="https://www.instagram.com/algoanalyticsin/"
              target="_blank"
              aria-label="Instagram"
            >
             <img src='data:image/png;base64,{ig_image}'/>
            </a>
            <a
              href="https://www.linkedin.com/company/algoanalytics/"
              target="_blank"
              aria-label="LinkedIn"
            >
              <img src='data:image/png;base64,{linked_in_image}'/>
            </a>
            <a
              href="https://goo.gl/maps/gFbb2TYKHSGfJSi17"
              target="_blank"
              aria-label="Maps"
            >
              <img src='data:image/svg+xml;base64,PHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHdpZHRoPSIwLjdlbSIgaGVpZ2h0PSIxZW0iIHZpZXdCb3g9IjAgMCAyNTYgMzY3Ij48cGF0aCBmaWxsPSIjMzRhODUzIiBkPSJNNzAuNTg1IDI3MS44NjVhMzcwLjcxMiAzNzAuNzEyIDAgMCAxIDI4LjkxMSA0Mi42NDJjNy4zNzQgMTMuOTgyIDEwLjQ0OCAyMy40NjMgMTUuODM3IDQwLjMxYzMuMzA1IDkuMzA4IDYuMjkyIDEyLjA4NiAxMi43MTQgMTIuMDg2YzYuOTk4IDAgMTAuMTczLTQuNzI2IDEyLjYyNi0xMi4wMzVjNS4wOTQtMTUuOTEgOS4wOTEtMjguMDUyIDE1LjM5Ny0zOS41MjVjMTIuMzc0LTIyLjE1IDI3Ljc1LTQxLjgzMyA0Mi44NTgtNjAuNzVjNC4wOS01LjM1NCAzMC41MzQtMzYuNTQ1IDQyLjQzOS02MS4xNTZjMCAwIDE0LjYzMi0yNy4wMzUgMTQuNjMyLTY0Ljc5MmMwLTM1LjMxOC0xNC40My01OS44MTMtMTQuNDMtNTkuODEzbC00MS41NDUgMTEuMTI2bC0yNS4yMyA2Ni40NTFsLTYuMjQyIDkuMTYzbC0xLjI0OCAxLjY2bC0xLjY2IDIuMDc4bC0yLjkxNCAzLjMxOWwtNC4xNjQgNC4xNjNsLTIyLjQ2NyAxOC4zMDRsLTU2LjE3IDMyLjQzMnoiLz48cGF0aCBmaWxsPSIjZmJiYzA0IiBkPSJNMTIuNjEyIDE4OC44OTJjMTMuNzA5IDMxLjMxMyA0MC4xNDUgNTguODM5IDU4LjAzMSA4Mi45OTVsOTUuMDAxLTExMi41MzRzLTEzLjM4NCAxNy41MDQtMzcuNjYyIDE3LjUwNGMtMjcuMDQzIDAtNDguODktMjEuNTk1LTQ4Ljg9LTQ4LjgyNWMwLTE4LjY3MyAxMS4yMzQtMzEuNTAxIDExLjIzNC0zMS41MDFsLTY0LjQ4OSAxNy4yOHoiLz48cGF0aCBmaWxsPSIjNDI4NWY0IiBkPSJNMTY2LjcwNSA1Ljc4N2MzMS41NTIgMTAuMTczIDU4LjU1OCAzMS41MyA3NC44OTMgNjMuMDIzbC03NS45MjUgOTAuNDc4czExLjIzNC0xMy4wNiAxMS4yMzQtMzEuNjE3YzAtMjcuODY0LTIzLjQ2My00OC42OC00OC44MS00OC42OGMtMjMuOTY5IDAtMzcuNzM1IDE3LjQ3NS0zNy43MzUgMTcuNDc1di01N3oiLz48cGF0aCBmaWxsPSIjMWE3M2U4IiBkPSJNMzAuMDE1IDQ1Ljc2NUM0OC44NiAyMy4yMTggODIuMDIgMCAxMjcuNzM2IDBjMjIuMTggMCAzOC44OSA1LjgyMyAzOC44OSA1LjgyM0w5MC4yOSA5Ni41MTZIMzYuMjA1eiIvPjxwYXRoIGZpbGw9IiNlYTQzMzUiIGQ9Ik0xMi42MTIgMTg4Ljg5MlMwIDE2NC4xOTQgMCAxMjguNDE0YzAtMzMuODE3IDEzLjE0Ni02My4zNzcgMzAuMDE1LTgyLjY0OWw2MC4zMTggNTAuNzU5eiIvPjwvc3ZnPg=='/>
            </a>
          </div>
        </div>
        <div class="">
           <div class="contact-address">
                4th Floor, Algoanalytics Pvt. Ltd., Alacrity India Innovation
                Centre, Ideas to Impacts Building. Pallod Farm Lane 3, Near Vijay
                Sales, Baner Road, Pune - 411045
            </div>
            <div class="links-section">
              <a href="mailto:info@algoanalytics.com">
                  <button class="social-button">
                  Mail Us
                  <img src='data:image/svg+xml;base64,PHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHdpZHRoPSIxLjc4ZW0iIGhlaWdodD0iMWVtIiB2aWV3Qm94PSIwIDAgMTYgOSI+PHBhdGggZmlsbD0iY3VycmVudENvbG9yIiBkPSJNMTIuNSA1aC05Yy0uMjggMC0uNS0uMjItLjUtLjVzLjIyLS41LjUtLjVoOWMuMjggMCAuNS4yMi41LjVzLS4yMi41LS41LjUiLz48cGF0aCBmaWxsPSJjdXJyZW50Q29sb3IiIGQ9Ik0xMCA4LjVhLjQ3LjQ3IDAgMCAxLS4zNS0uMTVjLS4yLS4yLS4yLS41MSAwLS43MWwzLjE1LTMuMTVsLTMuMTUtMy4xNWMtLjItLjItLjItLjUxIDAtLjcxcy41MS0uMi43MSAwbDMuNSAzLjVjLjIuMi4yLjUxIDAgLjcxbC0zLjUgMy41Yy0uMS4xLS4yMy4xNS0uMzUuMTVaIi8+PC9zdmc+' alt='right-arrow'/>
                  </button>
              </a>
              <a href="https://onestop.ai/Privacy-Policy">
                  <button class="social-button">
                  Privacy Policy
                  <img src='data:image/svg+xml;base64,PHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHdpZHRoPSIxZW0iIGhlaWdodD0iMWVtIiB2aWV3Qm94PSIwIDAgMjggMjgiPjxnIGZpbGw9ImN1cnJlbnRDb2xvciI+PHBhdGggZD0iTTE0IDJ2OGEyIDIgMCAwIDAgMiAyaDcuOTk5bC4wMDEuMDc4VjIzLjZhMi40IDIuNCAwIDAgMS0yLjQgMi40SDYuNEEyLjQgMi40IDAgMCAxIDQgMjMuNlY0LjRBMi40IDIuNCAwIDAgMSA2LjQgMnoiLz48cGF0aCBkPSJNMTUuNSAyLjQ3NVYxMGEuNS41IDAgMCAwIC41LjVoNy41MDJhMyAzIDAgMCAwLS4zMDctLjM2NmwtNy40MzEtNy40MzFhMi40IDIuNCAwIDAgMC0uMjY0LS4yMjgiLz48L2c+PC9zdmc+' alt='right-arrow'/>
                  </button>
              </a>
            </div>
        </div>
        <div class="bottom-section">
          <a href="https://algoanalytics.com/" target="_blank">
            <div class="logo-link">
              <img
                class="logo"
                src='data:image/png;base64,{company_logo_base64}'
                alt="Company Logo"
              />
              <div class="company-name">AlgoAnalytics</div>
            </div>
          </a>
          <div class="copyright-info">
            <span class="font-thin">Onestop.ai© 2023 </span>
            <a href="mailto:info@algoanalytics.com">info@algoanalytics.com</a>
          </div>
        </div>
    </div>
    </div>
    """
    
    st.markdown(footer_html_styles + footer_html_body, unsafe_allow_html=True)