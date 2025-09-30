from gtts import gTTS


blog_text = """
Artificial Intelligence is transforming industries by automating tasks, 
improving decision-making, and creating innovative user experiences. 
With AI-powered tools, businesses can achieve higher productivity and efficiency.
"""

tts = gTTS(text=blog_text, lang="en", slow=False)

tts.save("blog_audio.mp3")
print("Blog converted to speech! Saved as blog_audio.mp3")


