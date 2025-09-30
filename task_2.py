import torch
from PIL import Image
from transformers import pipeline
import os



import utils.transport
import utils.session
def describe_image(image_path):
    """
    Uses a multimodal model to generate a text description of an image.
    """
    if not os.path.exists(image_path):
        return f"Error: The file '{image_path}' was not found."
    
    try:
       
        captioner = pipeline("image-to-text", model="Salesforce/blip-image-captioning-large")
        description = captioner(image_path)[0]['generated_text']
        return description
    except Exception as e:
        return f"An error occurred while processing the image: {e}"



def create_social_posts(description):
    """
    Uses an LLM to generate social media posts based on a text description.
    """
   
    generator = pipeline("text-generation", model="gpt2")

    prompt = f"""
    Act as an expert social media manager.
    Based on the following image description, create three distinct social media posts:
    1. An engaging and friendly post for Instagram.
    2. A short, witty, and concise post for Twitter (X).
    3. A slightly more professional and descriptive post for Facebook or LinkedIn.

    Image Description: "{description}"

    Generate the posts now.
    """

    try:
        outputs = generator(
            prompt,
            max_new_tokens=256,
            do_sample=True,
            temperature=0.7,
            top_k=50,
        )
       
        return outputs[0]['generated_text'].split('Image Description:')[1].strip()
    except Exception as e:
        return f"An error occurred during text generation: {e}"

if __name__ == "__main__":
    
    image_path = "D:\PRACTISE\OCR\parrot.jpg" 
    
    print("🤖 Step 1: Analyzing the image and generating a description...")
    image_description = describe_image(image_path)
    
    if "Error" in image_description or "An error occurred" in image_description:
        print(f"\n {image_description}")
    else:
        print(f"\n Image Description: {image_description}\n")
        
        print(" Step 2: Generating social media posts...")
        social_posts = create_social_posts(image_description)
        print("\n--- Generated Social Media Posts ---")
        print(social_posts)
        print("------------------------------------")