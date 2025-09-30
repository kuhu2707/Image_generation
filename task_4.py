import subprocess
from diffusers import StableDiffusionPipeline
import torch

def query_ollama(prompt, model="llama3"):
    result = subprocess.run(
        ["ollama", "run", model],
        input=prompt.encode("utf-8"),
        capture_output=True
    )
    return result.stdout.decode("utf-8").strip()

model_id = "stabilityai/sd-turbo"   

if torch.cuda.is_available():
    pipe = StableDiffusionPipeline.from_pretrained(
        model_id, dtype=torch.float16
    ).to("cuda")
else:
    pipe = StableDiffusionPipeline.from_pretrained(
        model_id, dtype=torch.float32
    ).to("cpu")


user_prompt = input("Enter your image description: ")

refined_prompt = query_ollama(f"Refine this prompt for image generation: {user_prompt}")
print("\n🔹 Refined Prompt from Ollama:\n", refined_prompt)

image = pipe(refined_prompt, height=256, width=256).images[0]


output_file = "generated_image_2.png"
image.save(output_file)
print(f"\n Image saved as {output_file}")
