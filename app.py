import streamlit as st
import requests
import random
from io import BytesIO

# Task 4: List of creative prompts for "Surprise Me!"
SURPRISE_PROMPTS = [
    "An astronaut riding a horse on Mars, photorealistic, synthwave style",
    "A cyberpunk street food vendor in Tokyo, glowing neon lights, futuristic",
    "A majestic dragon made of stained glass flying through a storm",
    "An ancient library inside a massive glowing mushroom, fantasy art",
    "A cute red panda wearing a tiny detective outfit, pixel art style"
]

st.set_page_config(page_title="AI Image Studio", page_icon="🎨", layout="centered")
st.title("🎨 MirAI Upgraded Image Studio")
st.write("Welcome to your enhanced AI generation dashboard.")

# --- SIDEBAR CONFIGURATION ---
st.sidebar.header("⚙️ Image Settings")

# Sliders for dimensions
width = st.sidebar.slider("Width", min_value=256, max_value=1024, value=512, step=64)
height = st.sidebar.slider("Height", min_value=256, max_value=1024, value=512, step=64)

# Art Style Selector
art_style = st.sidebar.selectbox("Choose Art Style", ["Photorealistic", "Anime", "Cyberpunk", "Oil Painting", "3D Render"])

# Task 3: Magic Enhance Toggle
magic_enhance = st.sidebar.checkbox("✨ Enable Magic Enhance")

# --- MAIN INTERACTION ---
user_prompt = st.text_input("Enter your creative prompt here:", placeholder="A cozy cabin in the snowy mountains...")

col1, col2 = st.columns(2)
generate_clicked = col1.button("🚀 Generate Image", use_container_width=True)
surprise_clicked = col2.button("🎲 Surprise Me!", use_container_width=True)

# Determine the final prompt string
final_prompt = ""
if generate_clicked and user_prompt:
    final_prompt = f"{user_prompt}, {art_style} style"
elif surprise_clicked:
    # Task 4: Use random choice to pick a prompt
    final_prompt = random.choice(SURPRISE_PROMPTS)
    st.info(f"Selected Prompt: {final_prompt}")

# --- IMAGE GENERATION LOGIC ---
if final_prompt:
    # Task 3: Secretly append boost words if box is checked
    if magic_enhance:
        final_prompt += ", masterpiece, 8k resolution, highly detailed, trending on artstation, unreal engine 5 render"

    with st.spinner("🧠 AI is painting your masterpiece... Please wait."):
        try:
            # Task 1: Append width and height parameter queries to the API web address
            api_url = f"https://image.pollinations.ai/prompt/{final_prompt}?width={width}&height={height}"
            
            response = requests.get(api_url)
            
            if response.status_code == 200:
                # Display the image on screen
                st.image(response.content, caption="Your Generated AI Artwork", use_column_width=True)
                
                # Task 2: Dynamic file name based on art style with proper .png extension
                download_filename = f"{art_style.lower().replace(' ', '_')}_image.png"
                
                # Setup download button using in-memory bytes
                image_bytes = BytesIO(response.content)
                st.download_button(
                    label="💾 Download AI Image",
                    data=image_bytes,
                    file_name=download_filename,
                    mime="image/png",
                    use_container_width=True
                )
            else:
                st.error("Failed to fetch image from Pollinations AI. Please try again.")
        except Exception as e:
            st.error(f"An error occurred: {e}")
