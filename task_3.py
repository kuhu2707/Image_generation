from diffusers import StableDiffusionPipeline
import torch


model_id = "runwayml/stable-diffusion-v1-5"

if torch.cuda.is_available():
    pipe = StableDiffusionPipeline.from_pretrained(model_id, torch_dtype=torch.float16).to("cuda")
else:
    pipe = StableDiffusionPipeline.from_pretrained(model_id, torch_dtype=torch.float32).to("cpu")


user_prompt = input("Enter your image description: ")


image = pipe(user_prompt).images[0]

image.save("generated_image.png")
print("Image saved as 'generated_image.png'")
